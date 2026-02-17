# 🕵️‍♂️ Anonymous Feedback Telegram Bot

A lightweight, asynchronous Telegram bot built with **aiogram 3.x** that allows users to send anonymous messages to an administrator. The administrator can reply to these messages directly through the bot, maintaining user privacy.

## ✨ Features

* **Anonymity:** Uses `copy_to` instead of forwarding, ensuring the original sender's profile is hidden from the admin.
* **Two-Way Communication:** The admin can reply to any anonymous message using Telegram's "Reply" feature.
* **Media Support:** Supports text, photos, voice messages, and video notes.
* **Simple State Management:** Uses an in-memory dictionary to map message IDs to users for seamless replies.

---

## 🚀 Getting Started

### 1. Prerequisites

* Python 3.8+
* `aiogram` library

### 2. Installation

Clone this repository or copy the code to a file named `main.py`. Install the required dependency:

```bash
pip install aiogram

```

### 3. Configuration

Open `main.py` and update the following constants:

* `TOKEN`: Your bot token from [@BotFather]().
* `ADMIN_ID`: Your personal Telegram ID (you can get this from [@userinfobot]()).

> ⚠️ **Security Tip:** For production, it is highly recommended to store these in an `.env` file or environment variables rather than hardcoding them.

---

## 🛠 How It Works

### For Users

1. User sends a message to the bot.
2. The bot copies the message to the Admin and confirms receipt.
3. The user's identity remains hidden.

### For Admins

1. The Admin receives the message via the bot.
2. To reply, the Admin simply **right-clicks (or taps) the message and selects "Reply"**.
3. The bot intercepts the reply and sends it back to the specific user.

---

## 📋 Technical Details

* **Framework:** `aiogram` (v3.x)
* **Asynchronous:** Built on `asyncio` for high performance.
* **Storage:** `reply_storage` is an in-memory dictionary.
* *Note: If the bot restarts, the mapping is cleared, and the admin will be unable to reply to messages sent before the restart.*



---

## ⚠️ Limitations

* **Persistence:** Since `reply_storage` is a Python dictionary, data is lost on bot restart. For long-term use, consider integrating a database like **SQLite** or **Redis**.
* **Large Files:** Very large media files might be subject to Telegram's bot API limits.
