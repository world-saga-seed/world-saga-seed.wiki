# Before you start

**What happens to what you have already written.** Your files in `existing/` are never changed; they stay as the record. That is held by Claude's instructions, as the readers' blindness is (below), and git keeps a copy of every version besides. Claude reads them, puts the facts on cards and takes each scene back into an outline. Your own pages become the style samples every new draft is measured against. A chapter is redrafted only when you ask for it.

**What has been tested.** One long series (three volumes, about 300,000 words) in **first person, past tense**. Other narrations (close third, omniscient, several viewpoints, an expressive narrator) have been through one test of a single chapter, and the fixes it found are in the kit: a POV file that every critic reads (who narrates, how close, and what each narrator may know), the attribution test for books with several viewpoints, and a knowledge guard (what a narrator knows, wrongly believes and does not know, chapter by chapter), so an unreliable narrator's wrong beliefs are voiced on purpose and never corrected. They have not yet carried a whole book, so expect rough edges there.

**How blind the readers are.** Each reader and critic is a fresh agent, never a copy of the session that wrote the chapter, told to read only the prose and given neutral file names, so the test does not give itself away. That is held by the prompt, not by a locked sandbox. And the readers are the same kind of model as the drafter, so they can share its blind spots: something the model gets wrong without noticing, its readers may not notice either. That is one more reason your own read is the last test.

**What you need:** a computer with Claude Code installed and signed in. You do not need to know Python or git: Claude does. The kit's scripts use Python 3 and the book's history is kept in git; Claude checks both are there, helps you install either if it is missing, and runs every script and git command for you. After the setup the daily work can run from a phone ([Working from a phone](Working-from-a-phone)).

**What it costs, in tokens and time.** One pass over a chapter (the drafter, then the critics) took 350,000 to 600,000 tokens and 15 to 25 minutes on the series the kit came from, and a volume runs to tens of millions. On a Pro or Max plan that draws on your usage limit; on the API it comes to tens of dollars a volume. The figures, what they mean for your plan, and how much of the bible a chapter reads are in the kit, where a session can read them: [kit/method/costs.md](https://github.com/world-saga-seed/world-saga-seed/blob/master/kit/method/costs.md). Prices change, so render one chapter and check `/usage` before you start a volume.

**Content limits.** The kit runs on Claude Code, so [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) applies to everything it drafts, and Claude will decline what the policy forbids. Fiction differs in what it is comfortable with (many light novels are written to other sensitivities), so this is said up front rather than found out mid-book. Among other things, no sexual content involving minors is written, whatever the setting: an invented world, a nonhuman species, a different age of consent, or a body that looks older does not change it.

A long book makes this easy to get wrong by accident. Characters grow up across a series, and their cards and sheets hold every age at once, so material from one part of a life can be read beside another. Wherever a scene touches sex or romance, its outline and notes state the parties and their ages, and those ages are true to the story: a label is not a way around the policy. If these limits do not suit your book, use another tool.

**What this leaves open.** Romance between teenagers that is not sexual (a crush, a confession, a first kiss as a coming-of-age beat) is within the limits. So is romance between characters who really are adults, subject to the policy on how explicit it gets. A book whose genre sets its cast at fifteen can age the cast up, or keep its young arcs non-sexual and carry any adult romance after a true time skip, with the ages stated. Calling a childlike character centuries old does not change what is written.

**Where your manuscript goes.** As with any Claude Code session, the files Claude reads are sent to Anthropic to be processed, under the terms of your plan; check your account's privacy settings for whether your chats may be used to train models. The kit sends nothing anywhere else: its scripts run on your computer, and the book is copied to an online backup (such as a private GitHub repository) only if you ask.

**During the alpha, until 15 December 2026,** issues, comments and pull requests are open to collaborators only. To comment, ask to be added as a collaborator in the Discord discussion where the alpha was shared; anyone can read, clone and fork the kit meanwhile.

**Feedback:** open an issue for anything that breaks, confuses you, or makes Claude do something odd. Say which workflow and step you were on. To give back an improvement you found (a better critic, a voice rule, a cheaper step), see [CONTRIBUTING.md](https://github.com/world-saga-seed/world-saga-seed/blob/master/CONTRIBUTING.md): describe it in an issue, or send it yourself through your own fork, reviewed there first.


## Three things to know

- **It is slow at the start on purpose.** The first weeks are interview, cards and outlines. That is where the book is decided.
- **Every number here was measured on another book** (reader scores, the bars a critic must pass on planted faults: how many it finds, and how many of its findings are real, card and file sizes, batch sizes). Before trusting one, run it on a chapter you know is good and one you know is weak, and set your own.
- **The rules are yours to change.** When a rule stops serving your book, change it in `plan/README.md` and say why.
