# The process, stage by stage

![The process, stage by stage](images/the-process.png)

*A map of the method as a whole, by stage, with who supplies each part. It will be revised as the method changes; the script that draws it is [images/the-process.py](images/the-process.py).*

## How to read it

Each box is a stage; each colored chip inside it is one kind of input or output:

- **Orange, human:** the author's own prose, canon, rulings, reading and performance.
- **Green, human direction:** decisions the author gives in natural language.
- **Yellow:** the AI edits or reorganizes existing material.
- **Blue:** the AI writes new material.
- **Gray, checks:** critics, tests and scripts. They judge; they don't write the prose, though their verdicts decide what gets rewritten.

Black arrows are the work moving forward; purple dashed arrows are what flows back. The column on the right is the records.

## The stages

- **Ingestion:** the author's existing prose, canon and writing samples, plus interviews where the AI asks the questions and the author answers.
- **Research:** the author's prompts; the AI gathers reference material (price lists, bestiary-style lists, period facts).
- **Carding:** all source material is broken into cards, a story bible with one card per person, place and thing, which the drafter is given. The AI may propose cards, marked as proposals.
- **Reasoning:** natural-language discussion to discover the world's axioms and clean up conflicts. The model recommends; the author rules. Reasoning and carding feed each other.
- **Layout:** the author gives the story top down, the arcs and the key frames (the moments that must happen); the AI fills in the scenes between them ("tweens", as in animation) and produces the outlines. Off-screen logistics check that each scene can be rendered, and each chapter gets its reader-test keys.
- **Rendering** has two ways to produce text. *Synthesize:* the outlines and the cards they need are bundled together, and the AI drafts from that bundle. *Edit from a source:* the source is the author's own words (spoken, dictated or written) or an earlier render, and the passes are edit-only; the author's lines are kept where possible and edited only as much as the prose needs. Both run with critics, and each chapter has a test: a fresh reader must come away knowing what it must convey, and not what it must hold back.

The rendered chapter then goes four ways:

- **Invention:** new supporting cast and objects are extracted, checked, and fed back to the cards.
- **Pacing:** a cold-reader interest check maps what is missing; key-frame interviews replace weak tweens, and the new key frames go back to layout.
- **Reading:** the author reads the ebook and gives direction in natural language, which goes back to reasoning.
- **Performance** (in pilot): once the reading matches the vision, the author reads the chapter aloud section by section and comments between sections in their own words: the motives, the off-screen action, ad-libs, and every place the page disagrees with the picture in their head. Lines and motives go back to the outlines, facts to reasoning, and the recordings are kept.

The loops repeat many times over: read, discuss, re-plan, re-render, until the reading matches the vision.

## How it is used: three outputs

1. **The synthesis:** the final render goes to readers.
2. **The edited performance** (in pilot): built from what the author said, with the AI text they accepted alongside what they added, dropped or reworded, edited only as much as the prose needs. The origin of each statement is tracked.
3. **A packet for a human writer:** the recordings, the outlines and notes, and the cards and ledger as an oracle that answers questions about the world from what is recorded; a human writes the prose.

## The records

Every decision from every stage goes into the ledger, with who made it: the author's rulings, and the model's proposals marked as such ([Marks and the ledger](Marks-and-the-ledger)). Git records every change, and the recordings are kept. Because origin is recorded, each sentence of a chapter can be classed by where it came from: the author's own words, the author's direction, a tween between the author's frames, or a high-level prompt.
