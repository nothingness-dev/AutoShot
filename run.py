import url
import automation
from time import sleep
link = url.get_url()

bot = automation.ScreenshotTaker()

print("Bot created")
sleep(5)

bot.open_browser(link)
print("Wait...")
sleep(5)


bot.screenshot()
print("Screenshot taken")
sleep(5)

bot.close_browser()

