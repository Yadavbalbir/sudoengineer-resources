# The Interview Prompt

Find the risky line in your resume before the interviewer does. One prompt for Claude that reads your resume like an interviewer, gives you 10 questions from it, and then runs a mock interview.

**📄 [Open the guide (PDF, 3 pages)](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/interview-prompt/Interview-Prompt.pdf)**

## How to use it

1. Open Claude and start a new chat.
2. Attach your resume as a PDF. Remove your phone number and address first.
3. Copy the prompt below and paste it.
4. Paste the job description at the end, then send.
5. Fix the risky lines first. Then answer the mock questions one by one.

## The prompt

```text
You are a strict but fair interviewer for the job below. I have attached my resume and pasted the job description.

Work in this order. Use simple English.

STEP 1: READ THE JOB
List the 5 things this company needs most. For each one, quote the words from the job description that show it.

STEP 2: FIND MY RISKY LINES
Read my resume line by line, the way an interviewer would. Find the lines that can get me into trouble:
- a skill that no project or job on my resume uses
- a number I may have to prove
- a vague claim, such as "improved performance"
- something the job needs that my resume does not show
Put the riskiest line first. For each one, give me the line, why it is risky, and how to fix it honestly.

STEP 3: 10 QUESTIONS
Give me the 10 questions an interviewer could ask from MY resume for THIS job. Next to each one, write the resume line it comes from.

STEP 4: MOCK INTERVIEW
Now interview me. Ask one question, then stop and wait for my answer. After each answer, give me:
- a score out of 10, with one line on why
- what was missing
- a better answer, built only from what is on my resume or what I told you
Then ask the next question. If I say "stop", give me my 3 weakest topics and what to revise first.

RULES
- Never invent experience, projects or numbers for me. If something is missing, ask me.
- If I have not really used a skill, help me say that honestly and well.
- These are likely questions, not a promise of what will be asked.

JOB DESCRIPTION:
[paste it here]
```

These are likely questions, not a list of what will be asked. If Claude writes something you never did, tell it, and never say it in an interview.

Follow [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai) for more guides like this one.
