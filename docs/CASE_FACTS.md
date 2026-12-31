# Knight Capital, August 1, 2012: case facts

Main source: SEC order against Knight Capital Americas LLC, Release No. 34-70694, October 16, 2013
([copy of the order](https://contracts.justia.com/companies/kcg-holdings-inc-18985/contract/555902),
[SEC announcement](https://www.sec.gov/news/press-release/2013-222)).

## What it cost

| Fact | Figure |
|---|---|
| Time | About 45 minutes |
| Customer orders being filled | 212 |
| Trades made | More than 4 million, in 154 stocks |
| Shares traded | More than 397 million |
| Loss | More than $460 million |
| SEC penalty | $12 million |

## What went wrong, and the test for it

| Finding in the order | Paragraph | Test |
|---|---|---|
| The new code was not copied to one of eight servers, and no second person checked | 15 | K01 |
| Code that counted completed shares was moved in 2005, and the old program was not retested | 14 | K02 |
| The new code reused a switch that once started the old program | 13, 16 | K03 |
| Removing the new code from the seven good servers made the problem worse | 27 | K03 |
| 97 automatic emails before the market opened were not acted on | 19 | K04 |
| A $2 million account limit was not tied to any automatic control | 22-23 | K05 |

## How the practice app differs

Northgate Trading is fictional and much simpler. The share price, order sizes and the point where a runaway
order ends are made up. These tests catch the same types of fault. They do not prove what would have
happened at Knight.
