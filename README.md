# Hukum

**Say it. Your PC does it.**

Hukum is a voice assistant for Windows that uses your computer for you. It's always listening.
Say what you want, for example "draft an email to Sam about tomorrow's call", "turn on night light"
or "sort my Downloads into folders". Hukum reads the window in front of you, works out the steps,
then clicks, types and runs commands. It answers out loud, asks when it needs you, and you answer
by voice. A small floating orb shows what it's doing. Say "Hukum" to wake it, and it replies "Hukum?".

> **Read this first.** This was built quickly with Claude and tested only on my own PC.
> It can click, type and run PowerShell on your computer. Before you run it, read
> `hukum.py` and `hukum_mcp.py` yourself, or ask Claude, ChatGPT or a developer to review them.
> It asks you before anything that sends, deletes, moves, posts, pays or changes settings, but it
> can still get things wrong. Use it at your own risk.

## Sign in with your own subscription

Hukum thinks with **your own Claude or ChatGPT plan**. No API key needed.

| Your plan | What setup does | Speed |
|---|---|---|
| **Claude Pro or Max** | Installs the official **Claude Code** app and opens Claude's sign-in page | About 5–10 s a command |
| **ChatGPT Plus or Pro** | Installs the official **Codex** app and opens ChatGPT's sign-in page | Similar (newest option, least tested) |

You sign in on Claude's or OpenAI's own page in your browser. **Hukum never sees, copies or stores
your login.** It only starts Claude Code or Codex on your PC and lets them use Hukum's tools, and
usage counts against your own plan. Hukum is not made by, or affiliated with, Anthropic or OpenAI.

Developers who prefer an Anthropic API key can set `BRAIN=api` and `ANTHROPIC_API_KEY` in `.env`.

## What you need

- Windows 10 or 11, and a microphone
- A Claude Pro/Max or ChatGPT Plus/Pro plan
- Python 3.10 or newer (setup installs Python 3.12 for you if it's missing)

## Set up (once)

1. Unzip the folder anywhere, for example Documents.
2. Double-click **setup.bat**. It takes 1–2 minutes.
3. Double-click **run.bat**. Type `I AGREE`, then pick 1 (Claude) or 2 (ChatGPT). It installs Claude
   Code or Codex if needed and opens the sign-in page in your browser. Sign in with your plan.

You can switch later: right-click the orb, then **AI**.

## Use

| Do this | How |
|---|---|
| Give a command | Just say it. After 60 s of silence it goes on standby; then start with "Hukum, …" |
| Answer its question or approve a risky step | Say it ("yes", "no", "make it Sam"), or press **Ctrl+Alt+Y** / **Ctrl+Alt+N** |
| Change your mind mid-task | Just say it ("actually, send it to Priya instead") |
| Stop a task | Say "stop", or press **Esc** twice |
| Interrupt its voice | Talk over it for about 2 seconds |
| Pause or resume listening | Click the orb, or press **Ctrl+Alt+V** |
| Type a command, switch AI or mic, see the log, quit | Right-click the orb |
| Report a problem | Say "report a problem", or right-click the orb, then **Report a problem…** |

After the first run, start it from the **Hukum** shortcut on your desktop. It runs with no black window.

To check your setup, run `run.bat --selftest`.

Every step is written to the `logs` folder, so you can see exactly what it did.

## Report a problem

Say **"report a problem"**, or right-click the orb and choose **Report a problem…**. A window shows
the whole report: your Windows version, which AI you use, and the last part of the log.

The report is cleaned before you see it. Emails, phone numbers, keys, web addresses (only the site
name is kept), your Windows user name and anything Hukum typed for you are removed. You can read it
and delete anything else. Then you choose what to do with it: **Copy**, **Open GitHub issue**,
**Email support** (support@ritz7.ai) or **Save file**. Nothing is sent until you send it yourself.

## How it works (why it's fast)

- It reads the window as a **list of buttons and fields** (Windows UI Automation) instead
  of guessing from screenshots. Screenshots are only a fallback.
- It takes **direct routes** first: URLs, `ms-settings:` pages, PowerShell and keyboard shortcuts.
- The AI can do **several steps in one go**, and the screen is re-read after each batch.
- With a subscription, Hukum's tools reach Claude Code or Codex through `hukum_mcp.py`, a small
  local bridge. It accepts connections from this PC only, locked with a random key.

## Updates

Drop a new `hukum.py` (or `requirements.txt`) into the folder while Hukum is running. Hukum checks
the new file, waits until it's idle, and restarts itself on the new version (installing any new
packages). It never downloads code from the internet on its own.

## Your words

Copy `my-words.example.txt` to `my-words.txt`. List the names you use often (your company,
colleagues, apps) and how speech recognition mishears them. The file stays on your PC and helps
Hukum understand you.

## Microphone

A beep and a live level meter show it's listening. If it picks the wrong mic, right-click the orb,
then **Microphone**.

## Settings

Edit `.env` (copied from `.env.example`) to change the AI, models, hotkey, speech language, voice
replies or cursor speed. You can also add an optional speech-to-text key: **Sarvam** (Indian
accents, Hindi and Kannada) or **Wispr Flow** (uses your own words and the app you're in).

## Privacy

Your commands, the text of the window in front of you and any screenshots it takes go to the AI you
chose (Anthropic or OpenAI), under your own account. Your voice goes to Google's speech service, or
to Sarvam or Wispr Flow if you add their key. API keys stay in the `.env` file on your PC. Never
share that file.

## Limits

- By design, it won't type passwords or sign in for you.
- Some apps and web pages expose few controls. Then it falls back to screenshots, which is slower.
- It sees one screen at a time (the one with the front window).

---
Built by Ritesh Hegde · ritz7.ai · made with Claude
