# Review and Complaint Analysis

A review sorter. The draft says a staff member should review it before anything is sent.

Group reviews into wait, price, and staff themes and draft a note for a person to send.

## Features

- Themes are wait, price, and staff.
- Each matching review id is listed.
- Unmatched reviews stay in other.
- A draft is produced only for a theme that has reviews.

## Quick start

```bash
python review_complaint_analysis.py
python test_review_complaint_analysis.py
```

## Example

```python
from review_complaint_analysis import analyze
print(analyze([{'id':'r1','text':'The transfer was slow'}])['groups']['wait'])
```

## How it fits together

A review can land in more than one theme when it contains both sets of words. The draft is not a customer-facing apology. It is a count and a reminder to review.

## Limits

This does not post a public reply. Someone on the team sends it after reading the reviews.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
