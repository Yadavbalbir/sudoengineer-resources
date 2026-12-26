# Your First Pull Request

How to get your code into a real open source project on GitHub, step by step, with every command.

**📄 [Open the guide (PDF, 5 pages)](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/first-pull-request/First-Pull-Request-Guide.pdf)**

## What's inside

- How to find a good first issue, and what to comment before you start
- Every command, in order
- What to write in your pull request, and how to answer a review
- Fixes for common Git errors

## The commands

First, click **Fork** on the project's GitHub page. Then:

```bash
git clone https://github.com/your-name/project.git
cd project
git switch -c fix-tab-title
```

Fix the problem and check that it works. Then:

```bash
git add path/to/file
git commit -m "Show the problem name in the browser tab"
git push -u origin fix-tab-title
```

Now open the original project on GitHub and click **Compare & pull request**.

## Official links

- [Contributing to a project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)
- [Creating a pull request from a fork](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork)
- [Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)

Not made by or linked to GitHub. Checked on 26 December 2026.

---
More free guides: [all resources](../README.md) · Instagram [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai/)
