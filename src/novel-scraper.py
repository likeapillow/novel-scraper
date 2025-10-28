# novel_scraper_playwright.py
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

# tweak these
URL = "https://www.69shuba.com/txt/90072/40527596"
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
              "AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/128.0.0.0 Safari/537.36")
# optional: a selector that definitely exists on the real content page (improves reliability)
CONTENT_SELECTOR = "div#chapter-content, .entry-content, #content, .chapter-content"  # try several common selectors

# trying headful worked

def fetch_with_playwright(url, headless=True, timeout_ms=60000):
    """
    Try to fetch page HTML using Playwright.
    If headless=True, will run headless; caller can retry with headless=False.
    Returns (html_string, debug_info_dict)
    """
    debug = {"tried_headless": headless, "screenshot": None, "error": None}
    with sync_playwright() as p:
        # launch browser with a couple of args to appear less bot-like
        browser = p.chromium.launch(
            headless=headless,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-blink-features=AutomationControlled",
            ],
        )

        context = browser.new_context(
            user_agent=USER_AGENT,
            viewport={"width": 1280, "height": 800},
            java_script_enabled=True,
        )

        # hide webdriver property for pages created in this context
        context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")

        page = context.new_page()

        try:
            # go to page; wait until network seems idle
            page.goto(url, wait_until="networkidle", timeout=timeout_ms)

            # extra wait to allow anti-bot JS to finish (adjust if necessary)
            page.wait_for_timeout(5000)

            # if you know a selector that's present on the real content, wait for it
            if CONTENT_SELECTOR:
                try:
                    page.wait_for_selector(CONTENT_SELECTOR, timeout=10000)
                except PlaywrightTimeoutError:
                    # selector didn't appear — that's OK, continue; we'll inspect content
                    pass

            html = page.content()
            browser.close()
            return html, debug

        except PlaywrightTimeoutError as e:
            debug["error"] = f"Timeout or Playwright error: {e}"
            # save a screenshot to help debugging
            try:
                out = Path.cwd() / "playwright_debug.png"
                page.screenshot(path=str(out), full_page=True)
                debug["screenshot"] = str(out)
            except Exception as se:
                debug["screenshot_error"] = str(se)

            browser.close()
            raise

def main():
    print("Let's go!")
    # basic url/checks from your original code
    pattern = r"([0-9]+)$"
    match = re.search(pattern, URL)
    validUrl = re.match(r"^(https?:\/\/)?(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$", URL)
    if (not match or not match[0]):
        print("please go to chapter 1!")
        return
    if not validUrl:
        print("please give a valid url")
        return

    # Try headless first with bigger timeout
    try:
        html, debug = fetch_with_playwright(URL, headless=True, timeout_ms=60000)
        # quick check whether Cloudflare challenge page still present
        if "Just a moment" in html[:2000] or "Enable JavaScript and cookies to continue" in html[:2000]:
            print("Challenge page detected in headless fetch; will retry in headful mode.")
            raise PlaywrightTimeoutError("Challenge page detected")
        print("Success (headless). First 1000 chars:")
        print(html[:1000])
        return
    except PlaywrightTimeoutError:
        # retry in headful mode (shows browser window) with longer timeout
        print("Retrying in headful (non-headless) mode — you can watch the browser window.")
        try:
            html, debug = fetch_with_playwright(URL, headless=False, timeout_ms=120000)
            if "Just a moment" in html[:2000] or "Enable JavaScript and cookies to continue" in html[:2000]:
                print("Still seeing Cloudflare challenge after headful attempt.")
                print("A screenshot has been saved (if available) for debugging:", debug.get("screenshot"))
                # optionally save html to a file for inspection
                Path("debug_page.html").write_text(html, encoding="utf-8")
                print("Saved debug_page.html")
                return
            print("Success (headful). First 1000 chars:")
            print(html[:1000])
            return
        except PlaywrightTimeoutError as e:
            print("Headful attempt also failed. See debug info:")
            print(e)
            # playwright_debug.png and debug_page.html may exist now
            if Path("playwright_debug.png").exists():
                print("Screenshot saved at:", Path("playwright_debug.png").resolve())
            if Path("debug_page.html").exists():
                print("Saved page HTML at:", Path("debug_page.html").resolve())
            return

if __name__ == "__main__":
    main()
