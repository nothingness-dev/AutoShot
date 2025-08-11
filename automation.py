from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class ScreenshotTaker:
    def __init__(self):
        options = webdriver.ChromeOptions()

        q = input("Do you want the program to run in thge background or not?(y or n): ").lower().strip()
        if q == "y":
            options.add_argument("--headless")

        options.add_experimental_option("detach", True)
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service ,  options=options)
    def open_browser(self, url):
        self.driver.get(url)
        self.driver.maximize_window()

    def screenshot(self):
        screenshot_name = input("choose a name for screenshot: ")
        self.driver.save_screenshot(f"images/{screenshot_name}.png")

    def close_browser(self):
        self.driver.quit()
    
