"""对本地站点截图，用于视觉检查。"""
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765"
PAGES = [
    ("index", "/index.html"),
    ("beginner", "/beginner-plan.html"),
    ("intermediate", "/intermediate-plan.html"),
    ("guide", "/training-guide.html"),
    ("requirements", "/requirements.html"),
]

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "site/screenshots"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900},
                                device_scale_factor=2)
        errors = []
        page.on("console", lambda m: errors.append(f"[{m.type}] {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"[pageerror] {e}"))

        for name, path in PAGES:
            page.goto(BASE + path, wait_until="networkidle")
            page.screenshot(path=f"{out_dir}/{name}.png", full_page=True)
            title = page.title()
            h1 = page.locator("h1").first.inner_text() if page.locator("h1").count() else "(no h1)"
            print(f"{name:14} title={title!r}")
            print(f"{'':14} h1={h1!r}")

        # 移动端视图
        mobile = browser.new_page(viewport={"width": 390, "height": 844},
                                  device_scale_factor=2)
        mobile.goto(BASE + "/index.html", wait_until="networkidle")
        mobile.screenshot(path=f"{out_dir}/mobile-index.png", full_page=True)
        print("mobile-index   captured")

        browser.close()
        print("CONSOLE ERRORS:", errors if errors else "none")

if __name__ == "__main__":
    main()
