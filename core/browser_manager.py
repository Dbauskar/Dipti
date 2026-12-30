
class BrowserManager:

    def __init__(self, playwright):
        self.playwright = playwright
        self.browser = None

    def launch_browser(self, browser_name, headless):

        browser_type = getattr(
            self.playwright,
            browser_name
        )

        self.browser = browser_type.launch(
            headless=headless
        )

        return self.browser

    def close_browser(self):

        if self.browser:
            self.browser.close()
