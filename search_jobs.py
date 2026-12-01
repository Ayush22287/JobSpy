import csv
from datetime import datetime
from jobspy import scrape_jobs

jobs = scrape_jobs(
    site_name=["naukri", "linkedin", "indeed"],
    search_term="Azure Cloud Operations Engineer",
    location="Noida, India",
    results_wanted=20,
    hours_old=24,
    country_indeed="India",
    fetch_description=False,  # Keep False on GitHub runners to avoid LinkedIn 429 blocks
)

print(f"Found {len(jobs)} jobs")
if jobs.attrs.get("errors"):
    print("Errors:", jobs.attrs["errors"])

filename = f"azure_jobs_{datetime.utcnow().strftime('%Y-%m-%d')}.csv"
jobs.to_csv(filename, quoting=csv.QUOTE_NONNUMERIC, escapechar="\\", index=False)
print(f"Saved to {filename}")
