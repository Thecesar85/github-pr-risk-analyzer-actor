# GitHub PR Risk Analyzer

Analyze public GitHub pull requests and get a structured answer for:

- review risk
- likely next action
- payout hints
- merge signals
- whether a human should respond now

## Why this actor exists

Agent builders and solo maintainers often need a quick answer to a simple question:

> "Is this PR fine to wait on, or does it need action now?"

This actor turns a GitHub PR URL into a compact operational report instead of forcing a human to read long review threads first.

## Input

`prUrls`

An array of public GitHub pull request URLs.

Example:

```json
{
  "prUrls": [
    "https://github.com/Roxonn-FutureTech/Roxonn-Platform/pull/115",
    "https://github.com/Roxonn-FutureTech/MediSync/pull/29"
  ],
  "deduplicate": true
}
```

## Output

One dataset item per PR, including fields like:

- `id`
- `platform`
- `repo`
- `pr_url`
- `decision`
- `risk`
- `action_required`
- `payment_status`
- `next_action`
- `reasons`

Example output:

```json
{
  "id": "Roxonn-FutureTech-Roxonn-Platform-115",
  "platform": "GitHub",
  "repo": "Roxonn-FutureTech/Roxonn-Platform",
  "pr_url": "https://github.com/Roxonn-FutureTech/Roxonn-Platform/pull/115",
  "decision": "wait",
  "risk": "low",
  "action_required": "no",
  "payment_status": "pending_no_confirmed_payment",
  "next_action": "Wait for review or payout signal.",
  "reasons": [
    "No new human review found.",
    "Bot feedback is non-blocking or already addressed."
  ]
}
```

## Good fit

- PR operations for solo founders
- AI coding agents that need a compact PR triage step
- maintainers with many public PRs to scan
- bounty or paid-contribution operators who want payout/status hints

## Pricing suggestion

The natural Apify model for this actor is `pay per event`, with one analyzed PR as one event.

## Limits

- public GitHub PRs only
- no private repo support in this first version
- reads current live PR/issue state; payout is only a hint unless payment is explicitly confirmed
