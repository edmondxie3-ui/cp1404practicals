import wikipedia

query = input("Enter page title: ")
while query != "":
    page = wikipedia.page(query, auto_suggest=False)
    print(page.title)
    print(page.summary)
    print(page.url)
    query = input("Page Title/Search Phrase: ")


print("Thank you.")