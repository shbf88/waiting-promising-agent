# Waiting & Promising Agent

Never miss a promise. Never lose a follow-up.

A focused AI agent for detecting pending requests, incoming promises and your own commitments in email. It records evidence, tracks deadlines and reports overdue items. It supports Arabic and English email content.

## Setup
Requires Python 3.10+. Copy the configuration in .env.example into your local environment (export variables in your shell; the agent does not load .env automatically). Choose an OpenAI-compatible AI endpoint supporting JSON responses, provide your own API key and model, and configure your IMAP server, account and sent folder. Use an app password where supported or an externally obtained OAuth access token.

Run:
```sh
python agent.py scan
python agent.py report
python agent.py close --id 1
python -m unittest -v
```

The agent uses local SQLite storage. Run scans manually or schedule them using your operating system. Users pay their own API costs.

## Scope and safety
Read-only email access. No sending, deletion, attachment execution, link browsing or autonomous decisions. Email text is untrusted data, not instructions. No invented commitments or deadlines; evidence and participant validation are applied. Human confirmation is required to close records. Review all AI findings. The agent sends selected email text to your configured AI provider; obtain appropriate authorization and review privacy terms. Never commit credentials or local databases. This is an initial release, not a production security guarantee. Live email and provider compatibility require testing.

## Original concept and attribution
Originally conceived by **Salim Fadhl 88, Sultanate of Oman. Attribution is appreciated and encouraged.**

Free for personal and commercial use, modification and redistribution under the MIT License. Preserve the required copyright and license notice. Public-facing attribution is encouraged, not required.

Version 0.1.
