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

## Which AI does the thinking? You choose

| Option | What you need | Speed |
|---|---|---|
| **Your Claude subscription** | Claude Pro or Max. Hukum uses the official **Claude Code** app, which setup installs for you. | Good (about 5–10 s a command) |
| **Your ChatGPT subscription** | ChatGPT Plus or Pro. Hukum uses the official **Codex** app, which setup installs for you. | Good (newest option, least tested) |
| **An Anthropic API key** | A key from console.anthropic.com. You pay per use. | Fastest (about 3–5 s) |

You sign in inside Claude Code or Codex, in their own browser window. **Hukum never sees,
copies or stores your Claude or ChatGPT login.** It only starts those apps on your PC and lets
them use Hukum's tools. Usage counts against your own plan. Hukum is not made by, or affiliated
with, Anthropic or OpenAI.

## What you need

- Windows 10 or 11, and a microphone
- One of the three options above
- Python 3.10 or newer (setup installs Python 3.12 for you if it's missing)

## Set up (once)

1. Unzip the folder anywhere, for example Documents.
2. Double-click **setup.bat**. It takes 1–2 minutes.
3. Double-click **run.bat**. Type `I AGREE`, then pick 1, 2 or 3. For a subscription, it offers to
   install Claude Code or Codex and opens their sign-in page.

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
