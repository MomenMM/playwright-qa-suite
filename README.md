![tests](https://github.com/MomenMM/playwright-qa-suite/actions/workflows/ci.yml/badge.svg)

# playwright-qa-suite

End-to-end UI tests for the [PlayWithWeb QA sandbox](https://playwithweb.com/qa/), written in Python with pytest and Playwright.

Each UI test is named after the case it covers in the site's own published list ([test-cases.json](https://playwithweb.com/data/test-cases.json), 13 levels x 10 cases), so a file maps straight back to its spec. `test_api_users.py` is the one exception: it is an API check and does not touch the sandbox.

## What it covers

| Test | Case | Checks |
| --- | --- | --- |
| `test_L1-TC03.py` | L1-TC03 | Sign-in page renders, the fields accept input, the password field is masked, signing in lands on the home page, and the tab title and hero headline are correct |
| `test_L2-TC03.py` | L2-TC03 | The banner account link opens the sign-in flow and a valid user gets in |
| `test_L2-TC04.py` | L2-TC04 | A wrong password shows "Invalid email or password.", then the correct one succeeds |
| `test_L3-TC05.py` | L3-TC05 | Sorting by price, low to high, reorders the products |
| `test_L4-TC01.py` | L4-TC01 | The loading spinner shows while products load, the cards render, then the spinner hides |
| `test_api_users.py` | - | GET /users/2 against the demo API returns 200 and the expected user |

## How it's built

- **Page objects** (`login_page.py`, `home_page.py`, `products_page.py`) expose locators and nothing else. No assertions inside them.
- **`helpers.py`** holds the sign-in flow, shared by the `logged_in` fixture and the sign-in test. `login_step()` signs in and then checks the signed-in heading appeared, so a broken login fails at the login instead of three steps later.
- **`conftest.py`** provides `env_config`, `base_url`, and a `logged_in` fixture that hands a test a `Page` that is already signed in.
- **`config.py`** holds the environment table: base URL and demo account per environment.

The split: page objects expose, action helpers act, setup helpers verify, tests assert.

## Stack

- Python 3.12
- pytest 9.2.0 with pytest-playwright
- Playwright 1.65.2, Chromium
- requests, for the API test
- GitHub Actions for CI

## Running locally

```bash
git clone https://github.com/MomenMM/playwright-qa-suite.git
cd playwright-qa-suite

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install --with-deps chromium

pytest
```

Useful flags:

```bash
pytest --env qa            # pick an environment from config.py (default: qa)
pytest -k L4               # run one level's cases
pytest --collect-only -q   # confirm pytest is collecting the files you expect
```

## Configuration

Environments live in `config.py` as an `ENVS` dict and are selected with `--env`. Only `qa` is defined today. The credentials in there are the sandbox's public demo account, not secrets.

## Continuous integration

Every push and pull request runs the suite on GitHub Actions: `ubuntu-latest`, Python 3.12, pip dependencies restored from cache, Chromium installed, then `pytest`. The status badge is at the top of this file.

## Target

The public QA sandbox at [playwithweb.com/qa](https://playwithweb.com/qa/). 
`test_api_users.py` calls the public demo API at [reqres.in](https://reqres.in).
