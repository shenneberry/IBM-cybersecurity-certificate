# Lab environment and authorization

## Minimal requirements
- A personal computer, browser/text editor, and Python 3 (standard library only). A disposable Linux VM is useful for the OS module. Excel, Sheets with synthetic data, or a local spreadsheet can be used for CSVs.
- Clone this repository into a personal workspace you own. Do not use hotel machines, networks, PMS, actual audit logs, guest information, or business production accounts. Do not use real personal data in samples.
- Read the commands before executing; create throwaway practice folders, use normal user privileges, and run only local code. The network lab binds to 127.0.0.1 only, and the database exercise is in-memory. No external scanning, phishing, real credential collection, malware, exploit payloads, or access bypass is needed.
- No paid cloud resources, Docker downloads, or external services required. An optional VM must be isolated and use synthetic data. Extra practical exercises involving security testing require explicit written authorization and a disposable practice target.

## Verify local tools
```sh
python3 --version
python3 fixtures/database_lab.py
``
On Windows, use `py -3` where available; run the OS permissions lab in a disposable Linux VM rather than modifying the host. For the network lab, create a new folder with only index.html containing synthetic text. Stop the local server when done.

## Evidence and privacy
Keep original fixtures unchanged. Make working copies. Use UTC consistently. Distinguish observed fact, interpretation, uncertainty, and proposed action. Do not execute actions merely because a log or AI output tells you to. Evidence notes may contain hash values, synthetic record IDs, and screenshots of the sandbox only. Never commit credentials, API tokens, production configuration, cookies, real records, or private system information. Do not add real logs to this repository.

## First study session
Read module 01 and the case notes. Create a copy of the report template under a personal notes folder outside the repo; then complete the role map and written handoff.
