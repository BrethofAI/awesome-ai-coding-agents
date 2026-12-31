# Contributing

A tool is here because it is the best of the best at its job, and for no
other reason. We leave out what is merely fine, and we take out what has been
overtaken. Nobody can pay for a place.

## Suggest a tool

You use something great that is missing? Open an issue with its link and tell
us what makes it better than the ones here. Corrections to an existing entry are welcome as
an issue or a pull request.

**You made the tool?** This list is our own choice, so we don't take
submissions from makers here. Your place is with our two sister projects,
which are open to every working product: add it to
[The Global Almanac](https://theglobalalmanac.com/), the catalog, and
launch it on [Debut Week](https://debutweek.com/submit/), where new software
starts every Monday.

## `llms_txt_status` is maintained automatically

That field is a *derived fact* about a live URL, not an editorial decision, so
a daily job (`scripts/validate.py --heal`) keeps it honest. Hand-editing a
status to override the checker will just be reverted — fix the URL instead.

The check sniffs the response body, not only the status code: many docs sites
answer *any* unknown path with HTTP 200 and their app shell, and a code-only
check would read that as a working `llms.txt`. Flips require a streak — 3
consecutive definitive failures to demote, 2 consecutive clean fetches to
promote — so one bad network day changes nothing. Streak counters live in
`.health.json`; don't hand-edit that either.

## Schema

See an existing entry under `entries/` as a template. Required fields:
- `name`, `slug`, `url`
- `tagline` (one sentence)
- `description` (multi-paragraph for showcase entries)
- `license` (open-source / commercial / freemium / paid / source-available)
- `deployment` (local / self-hosted / saas / library / cli)
- `added` (YYYY-MM-DD)

## What we list

- The best of its kind, in active development or clearly finished
- Open-source and commercial tools alike
- Only what public documentation lets us verify

## What we don't accept

- Dead projects (last commit > 12 months, broken site)
- Wrappers with no substance ("just a ChatGPT prompt frontend")
- Affiliate-link or referral-heavy listings
- Generic marketing copy without substance

## Receipts required

Every claim in an entry needs a verifiable source. We don't quote prices;
which plan tiers exist must link the pricing page. Feature claims must be testable. "Best in class"
claims need to identify the dimension you're measuring.

## License

By submitting a PR you agree that your contribution is licensed under
the same terms as the repo (MIT).
