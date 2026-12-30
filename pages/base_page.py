class BasePage:
    
    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def click(self, locator):
        locator.click()

    def enter_text(self, locator, text):
        locator.fill(text)

    def get_text(self, locator):
        return locator.inner_text()

    def is_visible(self, locator):
        return locator.is_visible()

    def wait_for_element(self, locator):
        locator.wait_for(state="visible")

    def take_screenshot(self, name):
        self.page.screenshot(
            path=f"reports/{name}.png",
            full_page=True
        )