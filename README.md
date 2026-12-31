# Trading Release Tests: Lessons from Knight Capital

On August 1, 2012, Knight Capital lost more than $460 million in about 45 minutes after a faulty software
release. This project rebuilds the same types of fault in a small practice app and tests for them, in Python
with Playwright and Pytest.

> Northgate Trading is fictional and uses fake money. This project is not connected to or endorsed by Knight
> Capital, and it does not claim that these tests would have prevented the loss.

![Server 8 was missed by the update, so an order for 100 shares bought 10,000](docs/app.png)

## Results

The same tests run on two copies of the app: one with the faults left in, and one with them repaired
(Chromium, December 30, 2026).

| Copy | Result |
|---|---|
| Faulty | 5 failed, 8 passed: every fault is caught |
| Fixed | 13 passed |

| ID | What happened at Knight | What the test checks |
|---|---|---|
| K01 | The update missed one of eight servers | All eight servers show the new version |
| K02 | An old program no longer counted completed shares | An order for 100 shares buys 100, on each server |
| K03 | Removing the new code made the problem worse | The old program never runs after a rollback |
| K04 | 97 warning emails were not acted on | A warning appears and trading stays closed |
| K05 | A $2 million account limit had no automatic control | Trading stops at the limit |

K02 runs once for each server. On the faulty copy, seven pass and only Server 8 fails, so a check on one
server could have missed it.

Sources are in [docs/CASE_FACTS.md](docs/CASE_FACTS.md), mainly the SEC's 2013 order.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -v --build faulty
pytest -v --build fixed
```

To open the app yourself, run `python app.py` (faulty) or `python app.py fixed`, then go to
http://127.0.0.1:5071.

## About this project

I completed this as guided training in test automation. The app, the test setup, the case research and test K00
were prepared with an AI assistant (Claude). I completed tests K01 to K05 with step-by-step guidance.

Jafar Al Sharab (Doc J)
