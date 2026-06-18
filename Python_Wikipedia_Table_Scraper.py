from bs4 import BeautifulSoup
import requests
import pandas as pd

# ---------------------------------------------------------
# 1. SEND REQUEST TO THE WEBSITE
# ---------------------------------------------------------
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

# Download the webpage
page = requests.get(url)

# Parse the HTML content
soup = BeautifulSoup(page.text, "html.parser")

# Optional: Print the full HTML (for debugging)
# print(soup.prettify())


# ---------------------------------------------------------
# 2. LOCATE THE TARGET TABLE
# Wikipedia pages often contain multiple tables.
# The table we want is the second one (index 1)
# ---------------------------------------------------------
table = soup.find_all("table")[1]

# Print the table HTML (optional)
# print(table)


# ---------------------------------------------------------
# 3. EXTRACT TABLE HEADERS (TH TAGS)
# ---------------------------------------------------------
world_titles = table.find_all("th")

# Clean header text
world_table_titles = [title.text.strip() for title in world_titles]

print("Column Titles Found:")
print(world_table_titles)


# ---------------------------------------------------------
# 4. CREATE EMPTY DATAFRAME WITH COLUMN HEADERS
# ---------------------------------------------------------
df = pd.DataFrame(columns=world_table_titles)

# ---------------------------------------------------------
# 5. EXTRACT ALL ROWS (TR TAGS)
# ---------------------------------------------------------
rows = table.find_all("tr")

# Loop through each row except the header row
for row in rows[1:]:
    row_data = row.find_all("td")
    individual_row_data = [data.text.strip() for data in row_data]

    # Add row to DataFrame
    if len(individual_row_data) == len(world_table_titles):
        df.loc[len(df)] = individual_row_data


# ---------------------------------------------------------
# 6. SHOW THE FINAL DATAFRAME
# ---------------------------------------------------------
print("\nFinal DataFrame:")
print(df)


# ---------------------------------------------------------
# 7. SAVE TO CSV FILE
# ---------------------------------------------------------
df.to_csv(r"C:\python projects\Companies.csv", index=False)

print("\nCSV file saved successfully!")
