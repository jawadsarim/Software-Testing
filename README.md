# Humsafar Ecosystem

The complete Humsafar system in one place: the backend, the Guardian and Dependent apps, the wearable band firmware and the project documents.

Humsafar is a remote care and monitoring system for elderly, chronically ill and disabled people. A Guardian watches over a Dependent through a phone app and a wearable band, with emergency alarms, location, medicine reminders, calls and records. This is a final year project (BSSE), supervised by S.M. Khalid Jamal.

**Team:** Muhammad Abdullah Ghafoor (backend, band), Muhammad Talha Khan (Flutter apps), Syed Sarim Jawad Zaidi (design, QA, documentation).

## What is in here

- `backend/` : FastAPI service, PostgreSQL, hosted on Render.
- `frontend/` : the Flutter apps (Android). The app is built in Talha's private repository (`humsafar-talha-frontend`) and is copied in from there.
- `firmware/` : the ESP32 band, which sends heart rate, SpO2, temperature and steps over Bluetooth.
- `docs/` : requirements and design documents, QA reports, designs and diagrams.

## Status

This repository was set up in advance and holds the structure only. The working project is in the team repository `mabdullahghafoor/humsafar`, and the Flutter app is built in Talha's private repository. Work is moved here in one step when the project is ready to be combined.

All work is pushed straight to `main`.
