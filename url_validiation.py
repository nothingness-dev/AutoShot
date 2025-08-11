import re
def url_checker(url):
    pattern = re.compile(
        r"^(?:https?:\/\/)?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}(?::\d{1,5})?(?:[\/?#][^\s]*)?$")
    return bool(re.fullmatch(pattern, url.strip()))