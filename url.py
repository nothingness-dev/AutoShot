import url_validiation

def get_url():
    url = input("url(https://www.example.com): ").strip()
    while url_validiation.url_checker(url) == False:
        print("url invalid")
        url = input("url(https://www.example.com): ")
    return url