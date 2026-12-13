"""Check the local comparison and private hand-off at wide and narrow widths."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
import threading
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
screens = root / "browser-checks"
screens.mkdir(exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(root/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.getenv("WORD_CHROMIUM") or None)
    for width in (1280, 350):
        page=browser.new_page(viewport={"width":width,"height":920})
        page.set_default_timeout(45000)
        errors, requests = [], []
        page.on("pageerror",lambda err: errors.append(str(err)))
        def route(r):
            if r.request.url.startswith(base):
                return r.continue_()
            requests.append(r.request.url)
            return r.fulfill(status=200,content_type="text/html",body="<p>Official comparison</p>")
        page.route("**/*",route)
        page.goto(base)
        page.wait_for_selector('#graph polyline')
        assert "1902" in page.inner_text("#discovery")
        assert not requests
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        page.screenshot(path=str(screens/f"{width}.png"),full_page=True)
        page.locator('#examples button').last.click()
        assert "Montréal" in page.inner_text("#heading")
        page.click('#scale')
        page.focus('#scrubber')
        page.keyboard.press('End')
        assert page.inner_text("#year")=='2022'
        page.click('#share')
        page.reload()
        page.wait_for_selector('#graph polyline')
        assert page.inner_text('#year')=='2022'
        assert page.locator('#scale').get_attribute('aria-pressed')=='true'
        page.click('#annual summary')
        page.wait_for_selector('#tbody tr')
        assert page.locator('#tbody tr').count()==223
        with page.expect_download():
            page.click('#download')
        page.select_option('#lang','en')
        page.fill('#first','maple tree')
        page.fill('#second','apple tree')
        assert not requests
        page.click('#submit')
        page.wait_for_selector('iframe')
        page.frame_locator('iframe').get_by_text('Official comparison').wait_for()
        assert len(requests)==1 and requests[0].startswith('https://books.google.com/ngrams/interactive_chart?')
        assert "maple+tree%2Capple+tree" in requests[0]
        assert page.locator('#fallback').get_attribute('href').startswith("https://books.google.com/ngrams/graph?")
        page.click('#share')
        page.reload()
        page.wait_for_selector('#external-note')
        assert not page.locator('iframe').count() and len(requests)==1
        assert not errors,errors
        page.close()
    browser.close()
server.shutdown()
