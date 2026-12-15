from playwright.sync_api import sync_playwright
import json


url = "https://www.link-academy.com/python-development-program"


courses = {}


with sync_playwright() as p:


    browser = p.chromium.launch(headless=True)
    page = browser.new_page()


    page.goto(url, wait_until="domcontentloaded")


    page.wait_for_selector("table.tabela")


    rows = page.locator("table.tabela tr").all()


    for row in rows:
        columns = row.locator("td").all()


        if len(columns) == 3:
            number = columns[0].inner_text().strip()
            code = columns[1].inner_text().strip()
            name = columns[2].inner_text().strip()


            if number.isdigit():
                courses[code] = name


    browser.close()


with open("link_academy_courses.json", "w",
          encoding="utf-8") as file:
    json.dump(courses, file, indent=4, ensure_ascii=False)


print(f"Total courses extracted: {len(courses)}")
print("JSON file generated successfully!")