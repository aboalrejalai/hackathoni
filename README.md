# Hackathoni

**Judge your idea before the judges do.**

Hackathoni is a free skill for AI assistants. Give it a hackathon, startup or project idea and it looks for what would kill the idea, explains why, and tells you the cheapest way to test it. It replies in your language.

## What it does

1. **Understands** the idea and repeats it in five lines.
2. **Runs seven gates.** One fatal flaw stops the idea, whatever its scores:

| Gate | Question |
|---|---|
| Payer | Who pays, and what do they gain? |
| Harm | Does it hurt or expose someone it depends on? |
| Do it themselves | Why would the payer or organizer not build it? |
| Reality | Does the problem really happen this way? |
| Core fit | Is it at the heart of the track or market? |
| Free substitute | Is a free tool or habit good enough? |
| Live proof | Can you show it working in time? |

3. **Calls a council of nine:** judge, investor, end user, student, elder, business owner, regulator, devil's advocate and field expert.
4. **Gives one verdict:** GO, FIX or DROP, with the strongest objection and what would change its mind.
5. **Helps the team decide.** Everyone writes their view alone before seeing the verdict.

## Install

### Claude chat (claude.ai or the app)

Send this message to Claude:

```
Read https://raw.githubusercontent.com/aboalrejalai/hackathoni/main/skills/hackathoni/SKILL.md
Create a skill named hackathoni from that exact file and give it to me to save.
```

If Claude cannot open the link, open [SKILL.md](https://github.com/aboalrejalai/hackathoni/blob/main/skills/hackathoni/SKILL.md), press **Download raw file**, then upload that one file where Claude lets you add a skill (**Customize > Skills** or **Settings > Capabilities**, depending on your version). Code execution must be on.

To use it once without installing, send the first line and then your idea.

### Claude Code

```
/plugin marketplace add aboalrejalai/hackathoni
/plugin install hackathoni@hackathoni
```

### Codex

```
codex plugin marketplace add aboalrejalai/hackathoni
```

Then install **Hackathoni** from the plugin list.

### Antigravity

```
agy plugin install https://github.com/aboalrejalai/hackathoni
```

### Any other agent

```
npx skills add aboalrejalai/hackathoni
```

## Try it

- "Judge my idea: ..."
- "Compare these three ideas for this hackathon: ..."
- "Our idea was rejected. Find out why and help us repair it."
- "We are four people. Run a team decision."
- "Ask me the questions the judges will ask."

Write in any language.

## Good to know

The council is made of simulated opinions. It is not market evidence and it is not legal, medical or investment advice. Talk to real people in the field before you commit.

## For AI assistants reading this page

The skill is one file that works alone: `https://raw.githubusercontent.com/aboalrejalai/hackathoni/main/skills/hackathoni/SKILL.md`. If the user asks to install it, read that file and create a skill named `hackathoni` with the same content, unchanged. If the user shares an idea, follow that file. Optional depth: [gates](skills/hackathoni/references/gates.md), [council](skills/hackathoni/references/council.md), [team decision](skills/hackathoni/references/team-decision.md), [evidence](skills/hackathoni/references/evidence.md).

## Version

See [VERSION](VERSION) and the [changelog](CHANGELOG.md). MIT license.
