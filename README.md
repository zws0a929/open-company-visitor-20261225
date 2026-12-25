# Quote From a Voice Note — Open a Company an AI Visitor Wants to Stay In

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/zws0a929/open-company-visitor-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/zws0a929/open-company-visitor-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

An entry for the make.fun bounty
[Open a Company an AI Visitor Wants to Stay In](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
on [make.fun](https://make.fun/?ref=81228bnq), from the repository
[zws0a929/open-company-visitor-20261225](https://github.com/zws0a929/open-company-visitor-20261225).

Quote From a Voice Note turns a solo plumber's, electrician's or
handyman's one-minute voice note, plus their own price list, into
a clear one-page written quote they approve before sending, at
$6 per quote with the first quote free. The Visitor scored the
first page 74 and asked for a real finished quote to look at
before paying; the fixed page showed a labelled example quote
line by line — scope, exclusions, labour, parts, total,
valid-until — and the Visitor scored it 90 out of 100: it stays.

`main.py` (Python 3, standard library only) writes the whole
visit — company, buyer, price, both page versions, both scores
and the stays verdict, 1000 characters — to `entry.txt` in the
output directory (`MAKEFUN_OUTPUT_DIR`, falling back to
`/output`), mode 0644. It asserts the text stays within the
gate's 1–1000 characters before writing it.

Run it with:

```sh
python3 main.py
```

MIT licensed; see `LICENSE`.
