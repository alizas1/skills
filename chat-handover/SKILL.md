---
name: chat-handover
description: Move work from one chat to a new chat in the middle of the work, so the new chat keeps working the same way, nothing the user still has to decide is lost, and the new chat doesn't re-read what the old one already knew. Two parts. Ending a chat writes a short handover file, saves a copy of the old chat if the setup has a way to, and gives the user one line to paste into the new chat. Starting a chat from that file reads it first and only what it points to. Use whenever the user mentions handing work over to another chat or continuing in a new chat, in any wording. Trigger for: "handover", "hand over", "write a handover", "new chat", "start a new chat", "this chat is getting long", "this one has too much context", "continue in a new chat", "continue in another chat", "pick up from the handover", "read the handover".
---

# Chat Handover

Last updated: 2026-12-11

A handover has two jobs:

1. **Keep the work going the same way.** The new chat knows where the work stands, what the user approved, which names and patterns they set, and what they turned down. Every question they still have to answer reaches the new chat, explained so they can answer without the old chat open.
2. **Cut tokens.** The new chat reads one short file and the few files it names, instead of the whole repo or the whole old chat. If the old chat is saved as a file, the new chat searches it when it needs to check something, and doesn't read it from start to end.

Use this skill whenever the user mentions a handover to another chat or continuing in a new chat, in any wording ("let's continue in a new chat", "pick this up in a new chat", "this one has too much context"). If they say it at the end of a chat, write the handover. If a new chat opens with it, pick up the work from the handover.

Standing rules and memory (project instructions such as AGENTS.md or CLAUDE.md, rule files, saved memory) load in every chat on their own. Never copy them into a handover.

## First run: ask the user how to set it up

The first time this skill runs, before writing or opening a handover, ask the user these four things, one at a time. Save the answers to questions 1 to 3 in `settings.md` next to this file. Save the answer to question 4 in the description at the top of this file, because until the skill starts, an agent sees only that description.

1. **Where to save handover files.** For example, a `handovers/` folder in the repo.
2. **Whether to keep or delete each handover file after use.** Keeping them leaves a record of past work. Deleting them keeps the folder clean, and the next chat can't pick up an old handover by mistake.
3. **Which existing files to read.** Ask separately about files to read before writing a handover and files to read when opening one. For example, a project plan, a task list or a style guide.
4. **How and when to start this skill.** Only when the user asks, or also offer it without being asked, for example when the chat is getting long. Ask for any words the user will use to ask for it. Suggest these: "handover", "hand over", "write a handover", "new chat", "start a new chat", "this chat is getting long", "this one has too much context", "continue in a new chat", "continue in another chat", "pick up from the handover", "read the handover". Then replace the "Trigger for" list in the description with the user's words.

   If the user wants it offered without being asked and uses Claude Code, offer to install `chat-size-check.py` from this folder. Once the chat passes 150,000 tokens, or whatever amount the user chooses, it shows the user a notice suggesting a handover, and again at every further 50,000, or whatever amount the user chooses. To install it, copy it to `~/.claude/hooks/` and add it to the `UserPromptSubmit` hooks in `~/.claude/settings.json`. Show the user the change to their settings file before making it. In other tools, add when to offer it to the description, for example: "Also offer a handover when the chat is getting long."

On every later run, read `settings.md` first and follow it. If the user changes an answer, update `settings.md`, or the description for question 4.

## Part 1: Ending a chat (writing the handover)

### Step 1: Sweep the whole chat

First read the files `settings.md` lists for writing a handover. Then go through the chat from the start, not only the last few messages. Write down:

1. **Where we are.** The file or files being worked on, the step, section or line, and the item on the table right now. The next unused item number, if questions are numbered.
2. **Questions waiting on the user.** Asked and not answered, or answered only in part.
3. **What the user approved,** for example wording, a plan, a design or a code change. Say where it is now: saved in a file (give the file and the line number or section), committed, pushed, or only in the chat. Copy it word for word only if it exists only in the chat.
4. **Text the user wrote to go into the work,** such as a sentence for a page or a line for a post, word for word, and where it goes. Not their instructions or answers. Also any earlier draft they said was better than a later one.
5. **Names and terms.** Ones the user approved and ones they turned down. For example: "members" approved, "subscribers" turned down.
6. **Patterns the user set for this work**, and where they apply and where they don't. For example: headings are in sentence case in the report but in title case on the slides; every section opens with a one-line summary.
7. **Wording and ideas the user turned down**, and why, so they aren't offered again.
8. **Facts the user explained or confirmed** about the work and who it's for. For example: the newsletter goes to about 200 volunteers; most of them read it on their phones.
9. **Things the user said to come back to**: "later", "a separate task", "save it as a basis for next week", "not until step 4 is fixed".
10. **Promises the chat made**: "I'll check X next", "after you approve, I'll also update Y".
11. **What the user was unhappy with**, if anything, in their words, so the new chat fixes it first and doesn't repeat it.
12. **How the user is reviewing**: in the chat, in the file, or in a diff, and the path of any copy used for the comparison.
13. **Plans being filled in as the work goes**, with their paths.

Before listing a question as open, check every message after it for an answer. For example, a question asked in the 3rd message and answered in the 10th is decided: write it down with its answer, not as an open question.

### Step 2: Write each open question so it stands on its own

For each question from the sweep that is still open:

1. Keep the number it had in this chat, if it had one.
2. Say what it is, how it came up, what happens today, and what changes with each answer, in plain words. The user should be able to answer it without the old chat or any file open.
3. For a choice: every option with a letter, what each assumes and what it leads to, real pros and cons, and the recommendation last.
4. Use the user's own words for things, not names made up in the chat.

### Step 3: Save a copy of the old chat

If the setup has a way to save the chat as a file (a backup job, an export, a transcript folder), use it and put the file's path in the handover. Save only the messages and replies, not command output.

If a backup job owns that folder, let the job write the file. Don't write or change it yourself.

If there is no way to save the chat, say so in the handover. The handover file then has to carry everything the new chat needs.

### Step 4: Write the handover file

Save to the folder named in `settings.md`, as `YYYY-MM-DD-<what-the-work-is>.md`, using the file template below. Aim for under 150 lines. To keep it short:

1. **State, not story.** Write what is true now and what is decided. Leave out how the chat got there. The copy of the old chat has the story.
2. **Point, don't paste.** Give file paths with line numbers or the heading text to look for, and say what to look at there. Never paste file contents, diffs or command output. The exception is wording the user wrote or approved that isn't saved in a file yet: copy that word for word.
3. **Name only the files the next step needs.** Mark each one as "read in full" or "read only lines/section X".
4. **Say what not to redo.** Checks already run, files already read and summed up.

Don't commit the file unless the user asks.

### Step 5: Tell the user

In the reply:

1. Start the reply with whether this chat is safe to close, as its own first line. If it isn't, say what has to happen first (a backup not finished, something unsaved, a change that exists only in the chat). Say the handover is written, with a link to the file and to the copy of the old chat.
2. List every open question from Step 2 in full, numbered as in the file. Don't ask the user to read or check the handover file. Do not answer the questions in this chat unless they ask.
3. Give one ready-to-paste line for the new chat, complete, with nothing to fill in:

   `Pick up from the handover in <handover folder>/<file name>.md`

## Part 2: Starting a chat from a handover

1. Read the handover file in full. Read nothing else yet.
2. Read only the files it names, only the parts it says. Don't run broad searches, and don't re-read files it says were summed up.
3. Read the files `settings.md` lists for opening a handover. Read other planning or task files only if the handover says the next step needs them.
4. Don't read the copy of the old chat from start to end unless the work needs it. Before searching it, look in the files being built and the files the handover names. Search the old chat only for what they don't answer. Search it for the words you need and read only the part around each match. Search it:
   1. when the user says something was already discussed or decided,
   2. when something in the handover isn't clear,
   3. before asking the user anything that might already have been answered.
5. Work the same way the old chat did: the approved names, patterns and facts in the handover hold, and nothing the user turned down is offered again.
6. If the handover says what the user was unhappy with, start by fixing that.
7. Show the first open question in full, with its  context and options, as written in the handover. One item per message. Don't list the ones still waiting. New questions continue from the next unused number.
9. When a question is settled, mark it settled in the handover file, so a later handover starts from the right place.
10. When all questions are settled and the work is done, keep or delete the handover file, as `settings.md` says.

## File template

```markdown
# Handover: <what the work is, in the user's words>

Written: YYYY-MM-DD.
Copy of the old chat: <path, or "none saved">. Search it, don't read it in full.

## What this work is and where we are

<Two or three plain sentences: the goal, the file and step or line we're on, and the item on the table.>
Next unused number: <n>.

## How the user is reviewing

<In the chat, in the file, or in a diff, and the path of any copy used for comparison.>

## Approved

- <What was approved, and where it is: the file and line or section, or the exact text if it's only in the chat.> Saved / committed / pushed.

## Text the user wrote for the work

- "<word for word>": where it goes.

## Names and patterns

- <Name or pattern>: approved / turned down. Where it applies.

## Facts the user explained

- <Fact>.

## Turned down (don't offer again)

- <Wording or idea>: <why>.

## What the user was unhappy with

- <In their words, or "nothing">.

## Open questions for the user

**<number>.** <Full question as written in Step 2.>

## Later

- <What the user said to come back to, and when.>

## Promised

- <What the old chat said it would do.>

## Next step for the agent

<What to do first, after the user answers which question.>

## Read these, and only these

- <path>: read in full / read only <lines or heading>. <Why.>

## Already done, don't redo

- <Check run, or file read and summed up, with the result in one line.>
```
