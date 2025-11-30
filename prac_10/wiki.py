import wikipedia

query = input("Enter page title: ")
while query != "":
    query = query.strip()
    try:
        page = wikipedia.page(query, auto_suggest=False)
        print(page.title)
        print(page.summary)
        print(page.url)

    except wikipedia.exceptions.DisambiguationError as choices:
        print("We need a more specific title. Try one of the following, or a new search:")
        print(choices.options[:10])

    except wikipedia.exceptions.PageError:
        print(f'Page id "{query}" does not match any pages. Try another id!')

    query = input("Enter page title: ")

print("Thank you.")