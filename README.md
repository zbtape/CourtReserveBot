# CourtReserve Bot

A Telegram bot that automates court reservations on [CourtReserve](https://courtreserve.com). Schedule tennis and pickleball court bookings in advance and the bot handles the rest.

## Features

- Schedule court reservations via Telegram
- Supports multiple accounts
- Automatically books courts when they become available
- Fallback logic tries alternative courts and time slots

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

### 3. Configure accounts

Copy `accounts.example.json` to `accounts.json` and add your CourtReserve account details:

```bash
cp accounts.example.json accounts.json
```

### 4. Run

```bash
python main.py
```

### Docker

```bash
docker build -t courtreserve-bot .
docker run --env-file .env -v $(pwd)/accounts.json:/app/accounts.json courtreserve-bot
```

## Bot Commands

- `/reserve` - Create a new reservation
- `/logs` - View log files
- `/next` - Show next scheduled run time

## License

MIT
