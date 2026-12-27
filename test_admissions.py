"""Run after npm run build with Python Playwright and Chromium installed."""
import os
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import expect, sync_playwright


class PreviewTest(unittest.TestCase):
    def test_department_and_dismissal(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="dist"))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
            page = browser.new_page()
            page.set_default_timeout(6000)
            origin = "http://127.0.0.1:" + str(server.server_port)
            writes = []

            def local_only(route):
                if route.request.method != "GET":
                    writes.append(route.request.method)
                if route.request.url.startswith(origin + "/") and route.request.method == "GET":
                    route.continue_()
                else:
                    route.abort()

            page.route("**/*", local_only)
            page.goto(origin)
            def apply(name):
                heading = page.get_by_role("heading", name=name, exact=True).first
                heading.locator("xpath=ancestor::div[.//button][1]").locator("button").first.click()
                page.get_by_role("button", name="Apply for this Course").click()

            apply("Mechanical Engineering")
            form = page.locator("form").filter(has=page.locator('input[type="tel"]'))
            expect(form.locator("select")).to_have_value("Mechanical Engineering")
            phone = form.locator('input[type="tel"]')
            phone.fill("123")
            page.get_by_label("Close dialog").last.click()
            apply("Civil Engineering")
            expect(form.locator("select")).to_have_value("Civil Engineering")
            expect(phone).to_have_value("")
            form.locator('input[required][type="text"]').fill("Demo Student")
            submit = form.locator('[type="submit"]')
            phone.fill("123")
            submit.click()
            expect(form).to_be_visible()
            phone.fill("9000000000")
            form.locator('input[type="number"]').fill("34")
            submit.click()
            expect(form).to_be_visible()
            form.locator('input[type="number"]').fill("70")
            submit.click()
            expect(page.get_by_text("Preview complete", exact=True)).to_be_visible()
            self.assertEqual(writes, [])
            browser.close()
