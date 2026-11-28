import datetime

def day_finder(iso_8601_format: str):
    iso_format = iso_8601_format
    date = datetime.date.fromisoformat(iso_format)
    day = date.strftime("%A")

    return day

if __name__ == "__main__":
    day = '2026-11-27T00:00'
    date = datetime.datetime.fromisoformat(day)
    date = date.strftime("%d %b %Y")
    print(date)