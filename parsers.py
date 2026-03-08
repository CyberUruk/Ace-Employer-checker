import re

BuzzWords = [
    "python", "linux", "sql", "IT", "programming", "coding", "developer", "data science", "desktop support", "networking"
]

def parse_company_page(name, soup):
    text = soup.get_text(" ", strip=True).lower()
    tech_found = [t for t in BuzzWords if t in text]
    hiring = any(word in text for word in [
        "hiring", "job", "career", "join us", "we are looking for", "vacancy"
    ])
    return {
        "company": name,
        "tech_stack": ",".join(tech_found),
        "hiring_signal": hiring,
        "page_length": len(text),
    }