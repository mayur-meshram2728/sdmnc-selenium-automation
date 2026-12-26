# SDMNC Website — Selenium Automation (Python)

Automation for the SDMNC Software assignment: **Manual Testing & Automation Testing (Selenium)**.
Candidate: **Mayur Meshram** · Website under test: https://www.sdmncsoftware.com/

## What is automated (8 test cases) and why
| Automated test | Manual case | Why automate it |
|---|---|---|
| Homepage title | TC-01 | Smoke test; run after every deployment |
| Homepage main heading | TC-02 | Confirms correct page/content loaded |
| Contact navigation | TC-07 | Critical user journey to reach the company |
| Contact form present | TC-09 | Guards the known defect BUG-01 until fixed |
| Career Apply links | TC-13 | Recruitment is a key conversion path |
| Footer contact details | TC-19 | Phone/address must never disappear silently |
| Images load | TC-27 | Many images on the site; manual checking is slow |
| Internal links not broken | TC-31 | Link rot is common and easy to check by script |

Login automation is included as a skipped placeholder: no public login/register page was
found during manual testing (BUG-08). Set `SDMNC_LOGIN_URL` once SDMNC confirms the URL and
provide test credentials through environment variables — never hard-code passwords.

## Structure (Page Object Model)
```
pages/base_page.py    shared waits/helpers
pages/home_page.py    HomePage, ContactPage, CareerPage objects
tests/test_sdmnc.py   8 pytest tests with assertions
conftest.py           Chrome driver fixture (headless by default)
```

## Run
```bash
pip install -r requirements.txt
pytest -v                 # headless
HEADLESS=0 pytest -v      # watch in a real Chrome window
```
Requires Google Chrome. Selenium 4 downloads the matching driver automatically.
Screenshots can be captured with `page.save_screenshot("name")` into `screenshots/`.
