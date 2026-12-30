"""对线上站点截图，用于验证部署结果。"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://rdhuht.github.io/Home-Dumbbell-Training-Plan"
PAGES = [
    ("live-index", "/"),
    ("live-beginner", "/beginner-plan.html"),
    ("live-intermediate", "/intermediate-plan.html"),
    ("live-guide", "/training-guide.html"),
]

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "site/screenshots"
    proxy = {"server": "http://127.0.0.1:7897"}
    with sync_playwright() as p:
        browser = p.chromium.launch(proxy=proxy)
        page = browser.new_page(viewport={"width": 1280, "height": 900},
                                device_scale_factor=2)
        errors = []
        page.on("console", lambda m: errors.append(f"[{m.type}] {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"[pageerror] {e}"))

        for name, path in PAGES:
            resp = page.goto(BASE + path, wait_until="networkidle", timeout=60000)
            page.screenshot(path=f"{out_dir}/{name}.png", full_page=True)
            h1 = page.locator("h1").first.inner_text() if page.locator("h1").count() else "(no h1)"
            print(f"{name:20} http={resp.status if resp else '?'}  h1={h1!r}")

        browser.close()
        print("CONSOLE ERRORS:", errors if errors else "none")

if __name__ == "__main__":
    main()
