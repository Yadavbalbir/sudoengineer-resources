# GitHub Profile, Alive

A free Claude Code skill that turns a plain GitHub profile into dark animated panels, a 3D city of your contributions with your stats, and a fish that eats only your empty days. It shows you a local preview before anything is pushed, and a GitHub Action updates it every morning.

**📄 [Open the guide (PDF, 6 pages)](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/github-profile/GitHub-Profile-Alive-Guide.pdf)**

## What's inside

- The skill: [`github-profile-alive/`](github-profile-alive/)
- The 1-command install, and a manual install
- The prompt from the reel
- How the local preview works, and how to ask for changes
- Going live, the daily update, 6 prompts to make it yours, and how to undo

## Install the skill

```bash
npx skills add Yadavbalbir/sudoengineer-resources --skill github-profile-alive
```

No Node.js? Copy the folder into Claude Code's skills folder:

```bash
git clone https://github.com/Yadavbalbir/sudoengineer-resources
mkdir -p ~/.claude/skills
cp -R sudoengineer-resources/github-profile/github-profile-alive ~/.claude/skills/
```

You also need Python 3.9+ and the GitHub CLI, logged in (`gh auth login`).

## The prompt

Open Claude Code in an empty folder and paste this. Replace `YOUR_USERNAME`:

```text
Use the github-profile-alive skill. Make my GitHub profile feel alive.
Username: YOUR_USERNAME.
Dark gradient panels, a 3D city of my contributions with my stats,
and a fish that eats only my empty days. Update it daily.
Show me a local preview before you push anything.
```

Claude reads your public profile, asks a few short questions, builds everything and opens a preview. Ask for changes in plain words. When it looks right, say "looks good, push it".

## Without Claude

```bash
mkdir my-profile && cp github-profile-alive/profile.example.json my-profile/profile.json   # then edit it
python3 github-profile-alive/build.py my-profile/profile.json my-profile
python3 github-profile-alive/preview.py my-profile                      # open my-profile/preview/index.html
```

Push `my-profile` to the repo named exactly like your username (`your-username/your-username`). The workflow draws the city and the fish on every push and every day.

---
More free guides: [all resources](../README.md) · Instagram [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai/)
