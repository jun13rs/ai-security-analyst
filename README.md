# AI Security Analyst

Paste a website's link and see the warning signs before you sign up or pay.

**Status:** just started. The checks below are planned, and get ticked off as they are built.

## Checks

**Link**
- [ ] How old the site is
- [ ] Names that copy a well-known brand, like `amaz0n`
- [ ] Public lists of known scam sites

**Sign-up**
- [ ] Past data leaks
- [ ] Forms that ask for more than they need
- [ ] Other companies tracking you on the page
- [ ] Whether you can delete your account

**Payment**
- [ ] Encrypted connection
- [ ] Who handles the card details
- [ ] Payments you can't get back, like crypto only
- [ ] Refund policy

**Honesty**
- [ ] Claims that don't match the facts, like "since 2010" on a new site
- [ ] Sale timers that restart when you refresh
- [ ] A real address or phone number
- [ ] Hidden text that tries to trick an AI

## How it will work

1. Python collects facts about the site
2. Each warning sign is worth points, which add up to a trust percentage
3. AI explains the result in plain English, using only the collected facts
4. Every scan is saved in a SQL database, to compare sites
5. The score is tested on sites already known to be scams or real

Later: a review page for each scanned site.

## Limits

- A good score doesn't prove a site is safe. It means no warning signs were found.
- It only looks at public information and never tries to break into a site.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/scan.py example.com
```
