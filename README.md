# Code2College Project Portfolio

## 📋 Index

This portfolio is arranged by date of project creation.

| Code | Project | Type | Date Created |
|------|---------|------|--------------|
| **RT** | New Year's Resolution Tracker | Streak Tracker Core | 12/14/26 |
| **AC** | [AutoContact](https://github.com/aquatichan/ai-eng-fall-2026) | Contact Synchronization App | 10/27/26 |
| **HM** | Hirewatch {Hirewheel Scraper, Mobile Version} | Student Opportunity Scraper | 9/16/26 |
| **EX** | MathEXplained Discord Bot {v1} | Community Discord Bot | 7/22/26 |
| **HD** | Hirewheel Scraper {Desktop Version} | Student Opportunity Scraper | 7/20/26 |
| **DD** | DirDelta | Directory Comparison CLI | 7/7/26 |
| **PF** | Portfolix Studio | GitHub Portfolio Generator | 7/7/26 |
| **SC** | [Sunset Cafe Website](https://sunrise-cafe-c2c.netlify.app/) | Responsive Business Website | 6/19/26 |
| **RE** | Runtime Escape | Educational Dungeon Crawler | 6/13/26 |
| **M3** | MP3'd | 3D Synthwave Rhythm Game | 6/11/26 |
| **PB** | Premier Banking | CLI Banking System | 4/23/26 |
| **SY** | Scentasy | Fragrance Discovery Platform | 3/24/26 |

> Use **Ctrl+F** (Windows/Linux) or **⌘+F** (Mac) to search a project's two-letter code (as in the table above) for quick navigation.

---
---
---

## 🔥 New Year's Resolution Tracker [RT]
> **Last Updated:** 12/14/26
 
| Category | Information |
|-----------|-------------|
| **Project** | New Year's Resolution Tracker |
| **Type** | Streak Tracker Core |
| **Platform** | Python Module |
| **Built With** | Python Standard Library |
 
---
 
**Resolution Tracker** is the streak-counting core of a habit app for New Year's resolutions. Each check-in is a (date, resolution) pair, and every resolution has a goal of either "daily" or a number of days per week. The program turns a list of check-ins into days done, longest streak, and current streak for each resolution.
 
It is built in five levels. Daily streaks handle unordered and duplicate check-ins and treat today as unfinished. Streak freezes give each resolution one free missed day per calendar month. Weekly goals count Monday to Sunday weeks that met the target. The last level cleans a hand-typed log by accepting two date formats, ignoring spacing and capitalization, applying undo lines, and listing the line numbers of any bad lines, then produces a sorted report.
 
### ✨ Features
 
| | |
|---|---|
| 📅 | Counts **distinct days done**, so two check-ins on one day still count once |
| 🔥 | Finds the **longest and current daily streak**, and keeps a streak alive when today has no check-in yet |
| 🧊 | Applies **one streak freeze per calendar month**, which covers a missed day without adding to the streak |
| 📆 | Tracks **weekly goals** such as 3 days a week, counted in Monday to Sunday weeks |
| 🧹 | Cleans a **messy hand-typed log**: mixed date formats, extra spaces, capital letters, impossible or future dates, and unknown resolutions |
| ↩️ | Supports **undo lines** that remove the most recently typed check-in for a resolution, even when its date is earlier |
| 📋 | Returns a **sorted report** with days, longest streak, current streak, and unit for every resolution |
| 🧪 | Passes the **35 provided test cases** across all five levels, and uses only the Python standard library |
 
---
---
--- 

## 📱 AutoContact [AC]
> **Last Updated:** 11/1/26

| Category | Information |
|-----------|-------------|
| **Project** | AutoContact |
| **Type** | Contact Synchronization App |
| **Platform** | iOS + Android (Flutter) |
| **Built With** | Dart, Flutter, Next.js, TypeScript, Supabase, PostgreSQL |

---

**AutoContact** simplifies contact sharing and synchronization by allowing groups to maintain a shared roster that every member can import directly into their phone's native Contacts app. Users can create groups or join existing ones through short access codes, establish a reusable contact profile, and automatically access updated contact information from everyone in their group.

The application combines a cross-platform Flutter mobile interface with a Next.js API and Supabase backend to securely manage authentication, group membership, and contact profiles. Its synchronization system intelligently adds new contacts and merges updated phone numbers, emails, and other details into existing entries without deleting information or overwriting saved names.

By eliminating the need to manually exchange contact information, AutoContact makes keeping teams, organizations, and communities connected significantly easier.

Visit the separate repo: [Click me!](https://github.com/aquatichan/ai-eng-fall-2026)

### ✨ Features

| | |
|---|---|
| 👥 | Create shared **group contact rosters** or join existing groups using unique access codes |
| 📇 | Build a reusable **personal contact profile** that automatically appears across all your groups |
| 🔄 | One-step **contact synchronization** that imports new members and merges updated information |
| 🛡️ | Preserves existing contacts by **never deleting entries or renaming saved contacts** |
| 🔐 | Google Sign-In authentication with **Supabase-managed user accounts** |
| 📱 | Cross-platform mobile application supporting **both iOS and Android** |
| 🔗 | Personal **QR codes** that let anyone scan and save your contact card without installing the app |
| ⏱️ | Automatically refreshes group rosters every 10 seconds while open, with additional refresh-on-return and pull-to-refresh support |
| ☁️ | Centralized backend powered by **Next.js, Supabase, and PostgreSQL** |
| 🏷️ | Supports multiple phone numbers, email addresses, and additional contact details with customizable labels |

---
---
---

## 📱 Hirewatch {Hirewheel Scraper, Mobile Version} [HM]
> **Last Updated:** 11/1/26

| Category | Information |
|-----------|-------------|
| **Project** | Hirewatch {Hirewheel Scraper, Mobile Version} |
| **Type** | Student Opportunity Scraper |
| **Platform** | iOS App |
| **Built With** | Swift, SwiftUI, WebKit, libxml2 (original server version: Python, FastAPI, Playwright, SQLite, Docker) |

---

**Hirewatch** takes the desktop watcher's core idea — quietly scan Hirewheel and surface only what changed — and moves it to where students actually look: their phone. The whole thing runs on the iPhone. You sign in on Hirewheel's own login page inside the app, and the phone fetches your pages, runs the extractors, works out what changed, keeps the history, and sends the notification itself. There is no server to host and nothing to pay for.

It started as a SwiftUI app paired with a Python/FastAPI server that drove a real browser. That turned out to be unnecessary, because Hirewheel's pages are server-rendered and a plain HTTPS request with the session cookie already returns everything the extractors need. The extractors were ported to Swift on top of the HTML parser built into iOS and checked against the Python originals, with identical output on every test sample. The app watches **23 pages per scan** (the original 11, plus Program Hub and Marketplace tabs that turned out to be separate pages, plus a small, deliberately bounded crawl into newsletter and event detail pages), with Learning Modules' 188 sub-pages intentionally left uncrawled to keep a scan fast.

*Unofficial and independent — not affiliated with or endorsed by Code2College.*

Read the full README.md for local setup/usage: **[Click me!](hirewheel_scraper_mob/README.md)**

### ✨ Features

| | |
|---|---|
| 📲 | Native **SwiftUI** app that does everything on the phone: sign-in, scanning, diffing, history and notifications, with no server and no third-party code |
| 🕰️ | **Browsable history**: a copy of each page is saved whenever it changes, so you can step back through every state it has been in and see the page as it looked |
| 🧩 | Watches **23 pages per scan**: the 11 original ones, Program Hub/Marketplace tabs discovered to be separate URLs, and a capped crawl of newsletter and event detail pages (188 Learning Modules deliberately skipped) |
| 🔔 | Scans on open, on pull-to-refresh, and in the background, then sends one grouped notification per scan ("Hirewheel — 3 updates"), with per-page mutes |
| 🧱 | A small **CSS-selector engine on top of iOS's built-in libxml2** stands in for BeautifulSoup, so the extractors port line for line with nothing to download |
| 🌓 | Full **light and dark mode** built on semantic color tokens rather than one hardcoded palette |
| 🧪 | Swift extractors checked against the Python originals (25/25 identical outputs), and the original server's **11 Python test modules** remain the reference for extraction, diffing and detail-page bounds |
| 📄 | Ships its own **Terms of Service and Privacy Policy**, written to be explicit that this is an unofficial, independent tool |

---
---
---

## 🤖 MathEXplained Discord Bot [EX]
> **Last Updated:** 7/22/26

| Category | Information |
|-----------|-------------|
| **Project** | MathEXplained Discord Bot |
| **Type** | Community Discord Bot |
| **Platform** | Discord Bot |
| **Built With** | Python, Discord.py, SQLite3, CodeCogs LaTeX API |

---

The **MathEXplained Discord Bot** is a feature-rich Discord application built for the **MathEXplained Magazine** community, providing a centralized platform for collaborative problem solving, competitive math challenges, contributor workflows, and community management.

The bot transforms a traditional Discord server into an interactive mathematics environment by combining a crowdsourced problem database, real-time multiplayer math duels, AI-powered opponents, moderator review systems, mathematical rendering tools, leaderboards, and automated moderation.

Designed with a modular architecture, each major feature is separated into independent components with dedicated SQLite databases, allowing the bot to remain maintainable and easily expandable as MathEXplained grows.

Read the full README.md: **[Click me!](mathexplained-discord-bot/README.md)**

### ✨ Features

| | |
|---|---|
| 📚 | Maintains a **community-submitted mathematics problem database** with categories, difficulty ratings, images, LaTeX support, contributors, and approval workflows |
| ⚔️ | Provides **live multiplayer math duels** where users compete against each other or AI opponents across configurable difficulty levels |
| 📝 | Implements a complete **moderator review pipeline** allowing staff to approve, reject, edit, and manage submissions directly through Discord |
| 🏆 | Tracks persistent **duel statistics and leaderboards** including wins, losses, and player rankings |
| ✏️ | Automatically renders **LaTeX expressions into high-resolution images** for problems, submissions, and mathematical explanations |
| 📐 | Includes infrastructure for **Asymptote diagram rendering** for future advanced geometry support |
| 🛡️ | Provides automated **anti-spam moderation** with offense logging, user actions, and moderator review tools |
| 📊 | Offers database analytics and statistics for monitoring problem contributions and community activity |
| 💬 | Includes built-in feedback reporting and issue submission workflows for continuous improvement |
| 🖥️ | Uses Discord's modern interaction framework with **slash commands, buttons, modals, embeds, and ephemeral responses** for a seamless user experience |

---
---
---

## 🧑‍💻 Hirewheel Scraper {Desktop Version} [HD]
> **Last Updated:** 9/16/26

| Category | Information |
|-----------|-------------|
| **Project** | Hirewheel Scraper {Desktop Version} |
| **Type** | Student Opportunity Scraper |
| **Platform** | Python Desktop Application |
| **Built With** | Python, Playwright, Tkinter |

---

**Hirewheel Scraper {Desktop Version}** is a desktop monitoring tool built for **Code2College students** that continuously watches important Hirewheel pages and alerts users whenever new opportunities appear. Instead of repeatedly checking the portal manually, it performs periodic scans, compares each page against previous snapshots, and displays only newly added, changed, or removed content.

Using a persistent Playwright browser session, the scraper securely reuses the user's own authenticated login (including MFA) without storing credentials. A built-in Tkinter dashboard groups detected changes by page and displays screenshots of each modified page, making it easy to review internship opportunities, marketplace projects, surveys, notifications, events, and news at a glance.

Read the full README.md for local setup/usage: **[Click me!](hirewheel_scraper_des/README.md)**

Its item model, diff engine, and page extractors were later carried over byte-for-byte into **Hirewatch**, the mobile version above, where they've since been run against live Hirewheel data.

### ✨ Features

| | |
|---|---|
| 👀 | Automatically monitors **11 Hirewheel pages** including Notifications, Marketplace, Newsfeed, Surveys, Events, Learning Modules, etc. |
| 🔐 | Uses a real **Playwright browser session** so credentials and MFA remain handled by Hirewheel |
| 🔄 | Performs background scans every **3 hours**, automatically comparing each page against previous snapshots |
| 📌 | Detects **added, changed, and removed** content using stable HTML identifiers for highly accurate diffs |
| 🖼️ | Displays an interactive **Tkinter desktop dashboard** with inline screenshots for every changed page |
| 💾 | Stores per-page JSON snapshots locally to efficiently track historical changes |
| 🚀 | Runs headlessly after the initial login with virtually no user interaction required |
| 🧪 | Includes extractor and pipeline tests covering **all 11 page extractors** for reliable monitoring |

---
---
---

## 📈📉 DirDelta [DD]
> **Last Updated:** 7/7/26

| Category | Information |
|-----------|-------------|
| **Project** | DirDelta |
| **Type** | Directory Comparison CLI |
| **Platform** | Python CLI |
| **Built With** | Python Standard Library |

---

**DirDelta** is a command-line directory comparison tool that recursively analyzes two directory trees and generates a clean, structured change report. It classifies files as **Added**, **Removed**, **Modified**, or **Unchanged** using SHA-256 content verification, while supporting unified diffs, ignore patterns, and JSON exports for automation workflows.

Designed for engineering workflows like backup verification, deployment auditing, and release comparisons, DirDelta prioritizes accurate file analysis, low-noise reporting, and easy integration into scripts or CI pipelines.

Read the full README.md for local setup/usage: [Click me!](dirdelta/README.md)

### ✨ Features

| | |
|---|---|
| 🔍 | Recursively compares **entire directory trees** and matches files by relative path |
| 🔐 | Uses **SHA-256 hashing** for content-accurate modification detection |
| 📂 | Classifies files into **Added, Removed, Modified, and Unchanged** categories |
| 📝 | Generates optional **unified text diffs** while automatically detecting binary files |
| 🚫 | Supports built-in and custom **ignore patterns** for filtering unnecessary files |
| 📊 | Provides detailed **summary statistics** including extension breakdowns |
| 📄 | Exports complete comparison reports as **machine-readable JSON** |
| 🐍 | Zero dependencies — built entirely with the **Python standard library** |

---
---
---

## 💼 Portfolix [PF]
> **Last Updated:** 7/7/26

| Category | Information |
|-----------|-------------|
| **Project** | Portfolix |
| **Type** | GitHub Portfolio Generator |
| **Platform** | Web + Python CLI |
| **Built With** | Python, HTML, CSS, JavaScript |

---

**Portfolix** automatically transforms a developer's public GitHub profile into professional portfolio materials using the GitHub API. A Python CLI collects repository statistics, featured projects, and language data, then generates a single JSON file powering an interactive web studio where users can create and customize portfolio websites, technical CVs, cover letters, and skills summaries.

The project combines automated GitHub data collection with optional AI-enhanced writing and an in-browser editor, allowing developers to generate polished application materials without manually rebuilding them whenever their projects change.

Read the full README.md for local setup/usage: [Click me!](Portfolix/README.md)

### ✨ Features

| | |
|---|---|
| 📊 | Automatically imports **GitHub repositories, languages, and project statistics** |
| 🌐 | Generates **portfolio websites, technical CVs, cover letters, and skills sheets** from a single data source |
| 🤖 | Optional **AI-enhanced writing** for bios, project descriptions, and application materials |
| ✏️ | Built-in **live HTML & CSS editor** with instant preview and customization |
| 🎨 | AI-powered **Beautify** mode for automatic themes, typography, and styling |
| 📱 | Responsive interface with animated backgrounds and light/dark theme support |
| 💡 | Fully static front-end powered by a generated **JSON** file with no backend required |
| 🔄 | Easily regenerate documents anytime by rerunning the Python CLI |

---
---
---

## ☀️ Sunset Cafe Website [SC]
> **Last Updated:** 6/19/26

| Category | Information |
|-----------|-------------|
| **Project** | Sunset Cafe Website |
| **Type** | Responsive Business Website |
| **Platform** | Web @ https://sunrise-cafe-c2c.netlify.app/ |
| **Built With** | HTML, CSS, JavaScript |

---

**Sunset Cafe Website** is a fully responsive promotional website built for a fictional neighborhood café and bakery, designed to showcase its menu, atmosphere, and local identity through a modern, warm, and inviting interface. The site combines elegant typography, high-quality photography, and subtle animations to create the feeling of visiting a cozy brunch destination.

Visitors can explore the restaurant's featured brunch dishes, bakery items, and specialty drinks through an organized menu layout, browse a gallery of food and interior photography, read customer testimonials, and quickly access business hours, location information, and online ordering. The landing page features smooth scrolling navigation to provide a polished user experience across desktop and mobile devices.

The project emphasizes responsive web design, accessibility, performance optimization, and modern front-end development practices while demonstrating how a small business can establish a professional online presence using only HTML, CSS, and JavaScript.

### ✨ Features
| | |
|---|---|
| 📲 | **Responsive café website** optimized for desktop, tablet, and mobile devices |
| 🥞 | Beautifully organized **menu sections** featuring brunch, bakery, and drink offerings |
| 🖼️ | Interactive **photo gallery** showcasing food and café atmosphere |
| ✨ | Animated hero section with **parallax scrolling effects** and smooth page transitions |
| 📍 | Business hours, contact information, and embedded location section for easy customer access |
| ⭐ | Customer testimonial section highlighting the café experience |
| 🛒 | Integrated **online ordering button** for future e-commerce compatibility |
| 🌐 | Built entirely with **HTML, CSS, and JavaScript** with no frameworks or build process required |

---
---
---

## 👹 Runtime Escape [RE]
> **Last Updated:** 7/20/26

| Category | Information |
|-----------|-------------|
| **Project** | Runtime Escape |
| **Type** | Educational Dungeon Crawler |
| **Platform** | Browser |
| **Built With** | HTML, CSS, JavaScript |

---

**Runtime Escape** is a browser-based dungeon crawler that transforms programming concepts into fast-paced action puzzles. Players descend through six procedurally generated worlds, each themed around a fundamental computer science topic, collecting scattered code fragments while avoiding bugs, hazards, and corrupted entities lurking throughout the system.

Every world introduces a unique mechanic inspired by programming itself—from branching conditionals and looping enemies to maze-like list structures, sweeping laser grids, and an epic final battle against the Stack Overflow. Completing each stage requires mastering its gimmick while assembling enough code fragments to repair the program and escape before the runtime collapses.

The game blends arcade gameplay with educational themes, presenting coding ideas through interactive mechanics rather than traditional tutorials. As players progress deeper into the corrupted runtime, each level becomes more challenging, culminating in a final boss fight where combat and programming collide.

### ✨ Features
| | |
|---|---|
| 🏰 | **Six unique worlds**, each centered around a different computer science concept |
| 💾 | **Collect hidden code fragments** to repair the program and unlock the next stage |
| 🎲 | **Procedurally generated levels** for fresh layouts every playthrough |
| 👾 | Multiple enemy types, environmental hazards, and world-specific gimmicks |
| 🌀 | Programming-inspired mechanics including conditionals, loops, lists, laser grids, and boss combat |
| ⚔️ | Real-time movement and melee combat with keyboard or on-screen controls |
| 🧩 | Educational themes presented through gameplay rather than direct instruction |
| 🌐 | Runs entirely in the browser with **no installation or build process required** |

---
---
---

## 🎵 MP3'd [M3]
> **Last Updated:** 6/11/26

| Category | Information |
|-----------|-------------|
| **Project** | MP3'd |
| **Type** | 3D Synthwave Rhythm Game |
| **Platform** | Browser |
| **Built With** | HTML, CSS, JavaScript |

---

**MP3'd** is a 3D synthwave rhythm game that turns any MP3 into a playable music experience. Players drive a neon sports car through a retro-futuristic sunset while steering between lanes and hitting rhythm markers synchronized to the music.

The game supports both **AI-powered beat mapping** (using Gemini) and a fully offline spectral-flux beat detector, allowing custom songs to be converted into playable charts in seconds. Every track becomes a unique driving challenge where positioning and timing matter equally.

As you land perfect hits, your car gradually comes alive—cycling through vibrant colors and glowing brighter with increasing alpha. Miss notes or collide with obstacles, and your car fades toward darkness until it ultimately shatters if its energy reaches zero. Survive until the final note to blaze into the horizon as a rainbow streak.

### ✨ Features
| | |
|---|---|
| 🚗 | **3D synthwave driving gameplay** with lane steering and rhythm mechanics |
| 🎵 | **Play your own MP3 files** by uploading custom songs |
| 🤖 | **AI-generated beat maps** with offline fallback detection |
| 🌈 | Dynamic color and alpha system that visually reflects performance |
| 🛣️ | Endless neon highway with obstacles and particle effects |
| 🎮 | Multiple car models, difficulty settings, and customizable controls |
| 🏆 | Local leaderboard support and persistent settings |
| 📄 | Entire game contained in a **single HTML file** with no build process required |

---
---
---

## 🦁 Premier Banking [PB]
> **Last Updated:** 8/1/26

| Category | Information |
|-----------|-------------|
| **Project** | Premier Banking |
| **Type** | CLI Banking System |
| **Platform** | Python CLI |
| **Built With** | Python 3.12, SQLite3 |

---

**Premier Banking** is a command-line banking application that simulates core financial operations through a secure, menu-driven interface. Designed as the capstone project for the **Code2College Elite102 Banking App Project**, it enables users to create accounts, manage balances, transfer funds, and review transaction history while persisting all data in a relational SQLite database.

Built using Python and SQLite, the application emphasizes clean software architecture, object-oriented programming, and database design. Comprehensive input validation, transaction logging, and a suite of automated unit tests ensure reliable banking operations and data integrity.

Read the full README.md for local setup/usage: **[Click me!](Elite102-Premier-Banking/README.md)**

### ✨ Features

| | |
|---|---|
| 🏦 | Create and manage multiple **bank accounts** with persistent SQLite storage |
| 💸 | Perform **deposits, withdrawals, balance inquiries, and fund transfers** through an interactive CLI |
| 🧾 | Automatically records every transaction with **timestamps, balances, and transaction types** |
| 🔄 | Supports **inter-account transfers** while maintaining transactional consistency |
| 🛡️ | Includes robust **input validation and error handling** for invalid accounts, insufficient funds, and malformed inputs |
| 💾 | Stores account and transaction data in a **relational SQLite database** with foreign key relationships |
| 🧪 | Features a comprehensive **25-test unit test suite** covering all major banking operations |
| 🚀 | Built with a modular architecture using **Python OOP principles**, separating business logic, database operations, and data models |

---
---
---

## 🌅 Scentasy [SY]
> **Last Updated:** 8/1/26

| Category | Information |
|-----------|-------------|
| **Project** | Scentasy |
| **Type** | Fragrance Discovery Platform |
| **Platform** | Full-Stack Web Application |
| **Built With** | React, Vite, Express.js, Node.js |

---

**Scentasy** is a full-stack fragrance discovery platform that helps users understand how a perfume actually performs beyond a typical product listing. Instead of simply displaying notes and marketing descriptions, it visualizes fragrance accords, note pyramids, seasonal versatility, occasion rankings, and real-world longevity in an interactive dashboard.

Built with a React frontend and an Express backend, the application securely proxies requests to the Fragella API so the API key never reaches the browser. Custom SVG visualizations—including a radar chart for fragrance accords and a packed-circle note pyramid—transform raw fragrance data into an intuitive, interactive experience.

Read the full README.md for local setup/usage: **[Click me!](Scentasy/README.md)**

### ✨ Features

| | |
|---|---|
| 🔍 | Search thousands of fragrances by name using the **Fragella API** |
| 🔐 | Protects the **Fragella API key** by routing all requests through a secure Express backend |
| 📊 | Visualizes fragrance **accord strengths** using a custom-built interactive radar chart |
| 🌸 | Displays the complete **note pyramid** as a packed-circle visualization based on fragrance tiers |
| ☀️ | Shows **seasonal performance** and **occasion suitability** through intuitive ranking charts |
| ⏳ | Highlights **real-world longevity** and community ratings to better predict wear performance |
| 🎨 | Uses handcrafted **SVG visualizations** instead of traditional charting libraries for a lightweight, highly customized interface |
| 🚀 | Built with **React 19 + Vite** for a fast, responsive user experience with a secure Express API backend |

---
---
---