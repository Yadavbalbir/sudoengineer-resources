# GSAP Skills: Your GitHub, as an Animated Portfolio

The official GSAP skills for Claude Code, Cursor and Codex, how to install them in one command, the prompt from the reel, and the full portfolio site. Put in your GitHub username and it builds itself from your real repos.

**📄 [Open the guide (PDF, 9 pages)](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/gsap-animations/GSAP-Skills-Portfolio-Guide.pdf)**

## What's inside

- GSAP, and why every plugin is free now (commercial use included)
- What AI gets wrong about GSAP without the skill
- The 8 skills, and how to install them in Claude Code, Cursor, Codex and 40+ agents
- The prompt from the reel, plus a detailed version
- How each section of the site is animated (ScrollTrigger, SplitText, DrawSVG, ScrambleText)
- Free deploy on GitHub Pages or Vercel, and 6 prompts to make it yours

## Install the skills

In Claude Code:

```text
/plugin marketplace add greensock/gsap-skills
/plugin install gsap-skills@gsap-skills
```

Any agent (Cursor, Codex, Copilot, Windsurf and more):

```bash
npx skills add https://github.com/greensock/gsap-skills
```

## Use the site

[`portfolio/index.html`](portfolio/index.html) is one file with no build step.

1. Download it and double-click it. You see a sample profile (made-up data).
2. Open it in an editor and set `const GITHUB_USER = "your-username";` near the top of the script.
3. Reload. Your name, top 6 repos, stars, followers and languages come from the public GitHub API.

---
More free guides: [all resources](../README.md) · Instagram [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai/)
