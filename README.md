# 🤖 AutoQuoteTweeter

A Python automation script that fetches a random quote from [Quotes to Scrape](https://quotes.toscrape.com/random) and automatically posts it to Twitter (X) using Selenium.

Developed with ❤️ by **Muhammad Hammad Ashraf**, proudly under the **CoreXmanzoid** banner.

---

## ✨ Features

- Fetches a random quote along with the author and tags
- Automatically formats and posts the quote to Twitter
- Uses Selenium to automate login and tweeting process
- Credentials securely loaded from a `.env` file
- Simple and extendable codebase

---

## 🚀 Getting Started

### 🔧 Prerequisites

- Python 3.7+
- Google Chrome installed
- ChromeDriver compatible with your Chrome version
- A Twitter (X) account
- A `.env` file with your credentials

### 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/auto-quote-tweet.git
cd auto-quote-tweeter
```

2. **Install dependencies**

```bash
pip install selenium python-dotenv
```

3. **Create a `.env` file**

```env
MY_EMAIL=your-email@example.com
MY_USERNAME=your-twitter-username
MY_PASSWORD=your-twitter-password
```

4. **Run the script**

```bash
python main.py
```

---

## 📸 Screenshots


![Screenshot](https://i.ibb.co/Zpb16Lh4/tweet.jpg)

---

## 🛠️ Technologies Used

- [Python](https://www.python.org/)
- [Selenium](https://www.selenium.dev/)
- [dotenv](https://pypi.org/project/python-dotenv/)
- [QuotesToScrape](https://quotes.toscrape.com/)
- [Twitter / X](https://x.com)

---

## ⚠️ Important Notes

- Twitter’s UI and login flow may change. This may break the automation — ensure you keep Selenium selectors up to date.
- Use with caution. Frequent automation might violate Twitter’s terms of service.
- This project is for educational and personal use only.

---

## 👤 Author

**Muhammad Hammad Ashraf**  
Owner at **CoreXmanzoid**  
[GitHub](https://github.com/coreXmanzoid) <!-- Update with your actual GitHub link -->

---

## 🪪 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
