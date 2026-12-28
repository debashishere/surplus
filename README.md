# Surplus

**Sell short-dated food before it goes to waste.**

Surplus is a B2B platform that helps food suppliers find stock that expires soon, offer it to the right buyers, and donate what is left.

## 👉 [Visit now: debashishere.github.io/surplus](https://debashishere.github.io/surplus/)

> **Become one of our first users.** [Join the waitlist](https://docs.google.com/forms/d/e/1FAIpQLSc_aATyWKbcp5G8OXLkVKbUOmMDiLH1RcJ4Pg_RK9j92mnHIg/viewform) for US food suppliers and buyers. "Surplus" is a working title, and the platform is still being built.

## The problem

Good food is often thrown away because selling it takes too long. The date is hidden in a spreadsheet, buyers are called one by one, bids get lost in emails, and the paperwork comes last. Meanwhile the days run out.

## How it works

```mermaid
flowchart LR
    A[Add the stock] --> B[See the days left]
    B --> C[Choose lots and buyers]
    C --> D[Send the offer to one group]
    D --> E{Sold?}
    E -- Yes --> F[Sign online]
    F --> G[Pickup or delivery]
    E -- Not all --> H{Another group?}
    H -- Yes --> D
    H -- No --> I[Donate to a food bank]
```

1. **Add the stock.** Upload a spreadsheet, scan a paper list or connect a Google Sheet. The supplier checks the result before it is saved.
2. **See what is urgent.** Every lot shows how many days it has left.
3. **Offer it in steps.** Regular buyers first, then more buyers, then the marketplace. The supplier chooses the groups and the time for each.
4. **Compare the bids.** All bids for a lot are in one place. The supplier accepts or answers.
5. **Close the deal.** Both sides sign online and agree on pickup or delivery.
6. **Donate the rest.** Cases with no buyer can go to a food bank.

An **AI assistant** can prepare these steps. A person confirms before an offer goes out.

## Who it is for

| | What they get |
| --- | --- |
| **Suppliers** | Less waste, less manual work, and an overview of every offer |
| **Buyers** | Offers with clear dates, amounts and places |
| **Food banks** | Good food that found no buyer |

## A little about the technology

| Part | Built with | What it does |
| --- | --- | --- |
| Web app | React, TypeScript | The screens for suppliers and buyers |
| Server | Node.js, Express, TypeScript | Offers, bids, deals and permissions |
| Document reader | Python, FastAPI | Reads spreadsheets, photos and scanned lists |
| Timed work | Background jobs | Moves an offer to the next group at the right time |
| Data | MongoDB | Stock, buyers, bids and history |
| Assistant | A language model with fixed tools | Suggests a step. The server checks it by its own rules |

Two ideas guide the design:

- **People decide.** The assistant suggests, and the normal rules and permissions still apply to it.
- **Nothing is saved unseen.** Data read from a file or a photo is shown for checking first.

## This repository

It holds only the public page, not the platform itself.

The texts are in `gen.py` and the diagram is in `diagram.py`. After a change, run:

```
python3 gen.py
```

This writes `index.html`, a single page without any other parts to install.
