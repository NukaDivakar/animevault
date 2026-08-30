# 🎌 AnimeVault — Full-Stack Anime Discovery & Watchlist Tracker

AnimeVault is a full-stack web application built with **Django**, **MySQL**, and **Tailwind CSS** that enables anime enthusiasts to discover trending titles, search across vast media libraries in real time, and manage personalized watchlists.

Developed using an **AI-augmented engineering workflow** for rapid prototyping, robust API integration, and architectural troubleshooting.

---

## 🚀 Key Features

- **Live Anime Discovery:** Explores trending and top-rated anime on the home feed.
- **Resilient Search & Dual API Architecture:** Real-time search powered by the AniList GraphQL API with automated query fallback against external timeouts.
- **Personal Watchlist Management:** Authenticated users can track series across custom states (*Watching*, *Plan to Watch*, *Completed*, *Dropped*) with dynamic category filtering.
- **Session Authentication:** Secure Django session-based user authentication and user-isolated watchlist records.
- **Responsive Dark-Themed UI:** Sleek, modern interface built with Tailwind CSS.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Django 6.1 (MTV Architecture)
- **Database:** MySQL (Django ORM)
- **Frontend:** Django Template Language (DTL), HTML5, Tailwind CSS
- **APIs:** AniList GraphQL API, Jikan REST API v4
- **Tools & Libraries:** Git, GitHub, Requests, Virtualenv

---

## 🤖 AI-Augmented Development

This project was built utilizing an AI-assisted development workflow (Gemini / LLM pair programming) for:
- Architecture design and schema structuring with Django ORM.
- Diagnosing and implementing fallback handling for third-party API 504 Gateway Timeouts.
- Accelerating frontend template integration with Tailwind CSS.

---

## ⚙️ Local Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/NukaDivakar/animevault.git](https://github.com/NukaDivakar/animevault.git)
cd animevault