from slugify import slugify
def main():
    title = "  Hello World  "
    # convert title to url slug
    slug = slugify(title, allow_unicode=True)
    print(slug)

if __name__ == "__main__":
    main()
