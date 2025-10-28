import requests, re
from playwright.sync_api import sync_playwright

def main():
    """
    This function contains the main logic of the script.
    """
    print("Let's go!")
    # url = input("Enter website to turn into txt (chapter 1 website): ")
    # website example
    url = "https://www.69shuba.com/txt/90072/40527596"
    pattern = r"([0-9]+)$"
    match = re.search(pattern, url)
    validUrl = re.search(r"^(https?:\/\/)?(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$", url)
    if (not match or not match[0]):
        print("please go to chapter 1!")
    elif (not validUrl):
        print("please give a valid url")


    startIndex = match[0]
    try: 
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url)
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(5000)
            html = page.content()
            # print(html)
            # print first thousand chars 
            print(html[:1000]) 
            browser.close()
    except Exception as e:
        print(f"Failed to retrieve website content => {e}")

    # htmlContent = response.text

    # # clean up html 
    # print(htmlContent)
    





# def some_other_function():
#     print("This is another function.")

if __name__ == "__main__":
    main()
    # some_other_function()


