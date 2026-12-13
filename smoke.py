"""Run against the locally started app. CI keeps the screenshot as an artifact."""
import time
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

url = "http://127.0.0.1:8000/"
for attempt in range(60):
    try:
        with urlopen(url, timeout=2):
            break
    except OSError:
        time.sleep(1)
else:
    raise RuntimeError("Server did not start")

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 960})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    if "5100" in url:
        # Exercise the streaming UI without downloading model weights in CI.
        page.route("**/api", lambda route: route.fulfill(body="Test fixture"))
    else:
        page.wait_for_selector("article")
    page.screenshot(path="preview.png", full_page=True)
    for example in page.locator("nav button").all():
        example.click()
        page.wait_for_function("!document.getElementById('submit').disabled")
        page.wait_for_selector("article")
    if "5100" in url:
        assert "Test fixture" in page.locator("#results").inner_text()
    page.set_viewport_size({"width": 375, "height": 812})
    assert page.evaluate("document.documentElement.scrollWidth <= 375")
    assert not errors, errors
    browser.close()
