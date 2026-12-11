import os
import re
import time
from urllib.parse import urljoin, urlparse, unquote
from collections import deque

import requests
from bs4 import BeautifulSoup


class SiteCloner:
    def __init__(self, start_url, output_dir="site_clone", max_pages=50,
                 delay=0.5, timeout=15, user_agent=None):
        self.start_url = start_url
        self.domain = urlparse(start_url).netloc
        self.output_dir = output_dir
        self.max_pages = max_pages
        self.delay = delay
        self.timeout = timeout
        self.visited = set()
        self.queue = deque([start_url])
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": user_agent or (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        })

    # ---------------- utilidades ----------------
    def is_same_domain(self, url):
        return urlparse(url).netloc == self.domain

    def url_to_path(self, url, is_page=False):
        """Converte URL em caminho local."""
        parsed = urlparse(url)
        path = unquote(parsed.path)

        if is_page or path.endswith("/") or path == "":
            # Página HTML -> .html
            if path == "" or path.endswith("/"):
                path = os.path.join(path, "index.html")
            elif not os.path.splitext(path)[1]:
                path += "/index.html"

        # Remove barra inicial para juntar com output_dir
        path = path.lstrip("/")
        full_path = os.path.join(self.output_dir, path)

        # Se tiver query string, adiciona hash para diferenciar
        if parsed.query:
            base, ext = os.path.splitext(full_path)
            if not ext:
                ext = ".html"
            full_path = f"{base}_{hash(parsed.query) & 0xffffff}{ext}"

        return full_path

    def ensure_dir(self, filepath):
        d = os.path.dirname(filepath)
        if d:
            os.makedirs(d, exist_ok=True)

    def download_asset(self, url):
        """Baixa um recurso (css, js, img, etc). Retorna caminho local ou None."""
        if not url.startswith(("http://", "https://")):
            return None
        if not self.is_same_domain(url):
            return None

        local_path = self.url_to_path(url)
        if os.path.exists(local_path):
            return local_path

        try:
            r = self.session.get(url, timeout=self.timeout)
            if r.status_code == 200:
                self.ensure_dir(local_path)
                with open(local_path, "wb") as f:
                    f.write(r.content)
                print(f"  [asset] {url}")
                time.sleep(self.delay * 0.3)
                return local_path
        except Exception as e:
            print(f"  [erro asset] {url} -> {e}")
        return None

    def relative_path(self, from_file, to_file):
        return os.path.relpath(to_file, os.path.dirname(from_file))

    # ---------------- processamento ----------------
    def process_css(self, css_url, css_local_path, from_html_path):
        """Reescreve url() e @import dentro de um CSS já baixado."""
        try:
            with open(css_local_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except Exception:
            return

        def repl_url(match):
            raw = match.group(1).strip().strip('"\'')
            if raw.startswith(("data:", "#", "http://", "https://")):
                full = urljoin(css_url, raw)
                if not full.startswith(("http://", "https://")):
                    return match.group(0)
                local = self.download_asset(full)
                if local:
                    return f"url({self.relative_path(css_local_path, local)})"
                return match.group(0)
            full = urljoin(css_url, raw)
            local = self.download_asset(full)
            if local:
                return f"url({self.relative_path(css_local_path, local)})"
            return match.group(0)

        new_content = re.sub(r"url\(([^)]+)\)", repl_url, content)
        with open(css_local_path, "w", encoding="utf-8") as f:
            f.write(new_content)

    def rewrite_html(self, soup, page_url, page_local_path):
        # <a href>
        for tag in soup.find_all("a", href=True):
            raw = tag["href"]
            if raw.startswith(("mailto:", "tel:", "javascript:", "#")):
                continue
            full = urljoin(page_url, raw)
            if self.is_same_domain(full):
                # deixa para a fila se for página
                parsed = urlparse(full)
                if not os.path.splitext(parsed.path)[1] or parsed.path.endswith(("/", ".html", ".htm")):
                    target = self.url_to_path(full, is_page=True)
                    tag["href"] = self.relative_path(page_local_path, target)
                    if full not in self.visited and len(self.visited) < self.max_pages:
                        self.queue.append(full)
                else:
                    local = self.download_asset(full)
                    if local:
                        tag["href"] = self.relative_path(page_local_path, local)

        # <link href> (css, ícones)
        for tag in soup.find_all("link", href=True):
            full = urljoin(page_url, tag["href"])
            local = self.download_asset(full)
            if local:
                tag["href"] = self.relative_path(page_local_path, local)
                if full.lower().endswith(".css"):
                    self.process_css(full, local, page_local_path)

        # <script src>
        for tag in soup.find_all("script", src=True):
            full = urljoin(page_url, tag["src"])
            local = self.download_asset(full)
            if local:
                tag["src"] = self.relative_path(page_local_path, local)

        # <img src>
        for tag in soup.find_all("img", src=True):
            full = urljoin(page_url, tag["src"])
            local = self.download_asset(full)
            if local:
                tag["src"] = self.relative_path(page_local_path, local)

        # srcset
        for tag in soup.find_all(srcset=True):
            parts = []
            for entry in tag["srcset"].split(","):
                entry = entry.strip()
                if not entry:
                    continue
                bits = entry.split()
                full = urljoin(page_url, bits[0])
                local = self.download_asset(full)
                if local:
                    bits[0] = self.relative_path(page_local_path, local)
                parts.append(" ".join(bits))
            tag["srcset"] = ", ".join(parts)

        # background inline style
        for tag in soup.find_all(style=True):
            def repl(m):
                raw = m.group(1).strip().strip('"\'')
                full = urljoin(page_url, raw)
                local = self.download_asset(full)
                if local:
                    return f"url({self.relative_path(page_local_path, local)})"
                return m.group(0)
            tag["style"] = re.sub(r"url\(([^)]+)\)", repl, tag["style"])

    def clone(self):
        os.makedirs(self.output_dir, exist_ok=True)
        print(f"Iniciando clone de: {self.start_url}")

        while self.queue and len(self.visited) < self.max_pages:
            url = self.queue.popleft()
            if url in self.visited:
                continue
            self.visited.add(url)
            print(f"[{len(self.visited)}/{self.max_pages}] {url}")

            try:
                r = self.session.get(url, timeout=self.timeout)
                if r.status_code != 200:
                    print(f"  [skip] status {r.status_code}")
                    continue
                if "text/html" not in r.headers.get("Content-Type", ""):
                    continue

                soup = BeautifulSoup(r.text, "html.parser")
                local_path = self.url_to_path(url, is_page=True)
                self.ensure_dir(local_path)

                self.rewrite_html(soup, url, local_path)

                with open(local_path, "w", encoding="utf-8") as f:
                    f.write(str(soup))
                print(f"  [página] {local_path}")

                time.sleep(self.delay)

            except Exception as e:
                print(f"  [erro] {url} -> {e}")

        print(f"\nPronto! {len(self.visited)} páginas salvas em: {self.output_dir}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Clona um site para uso offline.")
    parser.add_argument("url", help="URL inicial (ex: https://exemplo.com)")
    parser.add_argument("-o", "--output", default="site_clone", help="Pasta de saída")
    parser.add_argument("-m", "--max-pages", type=int, default=50, help="Máx. de páginas")
    parser.add_argument("-d", "--delay", type=float, default=0.5, help="Delay entre requests (s)")
    args = parser.parse_args()

    SiteCloner(
        start_url=args.url,
        output_dir=args.output,
        max_pages=args.max_pages,
        delay=args.delay,
    ).clone()
