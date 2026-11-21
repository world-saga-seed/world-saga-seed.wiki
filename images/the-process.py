import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Patch

C = {'H': '#f4b183', 'N': '#a9d18e', 'D': '#ffe699', 'G': '#9dc3e6', 'K': '#d9d9d9'}
NAMES0 = None
NAMES = {'H': "Human: the author's own prose, rulings, reading, performance",
         'N': 'Human direction: decisions given in natural language',
         'D': "AI edits or reorganizes existing material",
         'G': "AI writes new material",
         'K': 'Checks: critics, tests, scripts; they judge, they don\'t write the prose'}
EDGE, INK, DIM = '#333333', '#1a1a1a', '#555555'
CHIP_H, PAD_T, STEP = 3.5, 6.0, 4.3

B = {  # name: (x, y_top, w, chips, dashed_border)
    'Ingestion':     (2, 142, 44, [('H', 'Existing prose, canon, samples'), ('N', 'Interviews (AI asks)')], False),
    'Research':      (60, 142, 44, [('N', 'Prompts'), ('G', 'Reference material')], False),
    'Carding':       (2, 116, 44, [('D', 'Sources into cards'), ('G', 'Proposals, marked')], False),
    'Reasoning':     (60, 116, 44, [('N', 'Discussion: axioms, conflicts'), ('G', 'Model recommends')], False),
    'Layout':        (28, 90, 44, [('N', 'Story, arcs, key frames'), ('G', 'Tweens, outlines'), ('K', 'Logistics, reader-test keys')], False),
    'Invention':     (0, 24, 27, [('G', 'New cast, objects'), ('K', 'Invention check')], False),
    'Pacing':        (30, 24, 27, [('K', 'Cold-reader interest'), ('N', 'Key-frame interviews')], False),
    'Reading':       (60, 24, 27, [('H', 'Reads the epub'), ('N', 'Direction')], False),
    'Performance':   (90, 24, 27, [('H', 'Read aloud, ad-libs'), ('H', 'Motives, off-screen')], False),
    'Ledger':        (126, 116, 32, [('H', "The author's rulings"), ('G', "Model's proposals, marked"), ('K', 'Git: every change')], True),
    'Voice capture': (126, 24, 32, [('H', 'The recordings')], True),
}

fig, ax = plt.subplots(figsize=(14, 17))
ax.set_xlim(-4, 160); ax.set_ylim(-50, 152); ax.axis('off')
fig.patch.set_facecolor('white')
geo = {}
for name, (x, yt, w, chips, dashed) in B.items():
    h = PAD_T + len(chips) * STEP + 0.6
    geo[name] = (x, yt - h, w, h)
    ax.add_patch(FancyBboxPatch((x, yt - h), w, h, boxstyle='round,pad=0.3,rounding_size=1.4',
                                fc='#f7f7f7' if dashed else 'white', ec=EDGE, lw=1.6 if dashed else 1.4,
                                ls='--' if dashed else '-', zorder=2))
    ax.text(x + 1.4, yt - 2.5, name, fontsize=12, fontweight='bold', color=INK, va='center', zorder=3)
    if name == 'Performance':
        ax.text(x + w / 2, yt - h - 2.2, '(in pilot)', fontsize=9, fontstyle='italic', color=DIM, ha='center', va='center', zorder=3)
    cy = yt - PAD_T
    for kind, text in chips:
        ax.add_patch(FancyBboxPatch((x + 1.4, cy - CHIP_H), w - 2.8, CHIP_H, boxstyle='round,pad=0.1,rounding_size=0.7',
                                    fc=C[kind], ec='#666666', lw=0.7, zorder=3))
        ax.text(x + w / 2, cy - CHIP_H / 2, text, fontsize=8.5, ha='center', va='center', color=INK, zorder=4)
        cy -= STEP

# Rendering: two lanes
RX, RYT, RW = 22, 64, 63
lanes = [('Synthesize', [('D', 'Bundle: outlines + cards'), ('G', 'Draft'), ('K', 'Critics, unit tests')]),
         ('Edit from a source', [('H', "Source: the author's words"), ('G', 'or an earlier render'), ('D', 'Edit-only passes'), ('K', 'Critics, unit tests')])]
rh = PAD_T + 3.6 + 4 * STEP + 4.2
geo['Rendering'] = (RX, RYT - rh, RW, rh)
ax.add_patch(FancyBboxPatch((RX, RYT - rh), RW, rh, boxstyle='round,pad=0.3,rounding_size=1.4', fc='white', ec=EDGE, lw=1.4, zorder=2))
ax.text(RX + 1.4, RYT - 2.5, 'Rendering', fontsize=12, fontweight='bold', color=INK, va='center', zorder=3)
ax.text(RX + 17, RYT - 2.5, 'two ways to produce text', fontsize=8.5, fontstyle='italic', color=DIM, ha='left', va='center', zorder=3)
ax.plot([RX + RW / 2, RX + RW / 2], [RYT - rh + 1.5, RYT - 5.5], color='#bbbbbb', lw=1, zorder=3)
for li, (lname, chips) in enumerate(lanes):
    lx = RX + li * RW / 2 + 1.4
    lw = RW / 2 - 2.8
    ax.text(lx + lw / 2, RYT - PAD_T - 0.6, lname, fontsize=9.5, fontweight='bold', color=INK, ha='center', va='center', zorder=3)
    cy = RYT - PAD_T - 3.6
    for kind, text in chips:
        ax.add_patch(FancyBboxPatch((lx, cy - CHIP_H), lw, CHIP_H, boxstyle='round,pad=0.1,rounding_size=0.7', fc=C[kind], ec='#666666', lw=0.7, zorder=3))
        ax.text(lx + lw / 2, cy - CHIP_H / 2, text, fontsize=8.4, ha='center', va='center', color=INK, zorder=4)
        cy -= STEP
ax.text(RX + RW / 2, RYT - rh + 2.0, "The edits work on the author's words, or on an earlier render.", fontsize=8.3, fontstyle='italic', color=DIM, ha='center', va='center', zorder=3)

def pt(name, side, f=0.5):
    x, y, w, h = geo[name]
    return {'top': (x + w * f, y + h + 0.4), 'bottom': (x + w * f, y - 0.4),
            'left': (x - 0.4, y + h * f), 'right': (x + w + 0.4, y + h * f)}[side]

def arrow(a, sa, b, sb, fa=0.5, fb=0.5, rad=0.0, back=False, both=False, label=None, lpos=0.5, loff=(0, 0)):
    p, q = pt(a, sa, fa), pt(b, sb, fb)
    col = '#7a5c99' if back else EDGE
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='<|-|>' if both else '-|>', mutation_scale=13, color=col,
                                 lw=1.3, ls='--' if back else '-', connectionstyle=f'arc3,rad={rad}', zorder=1))
    if label:
        mx = p[0] + (q[0] - p[0]) * lpos + loff[0]
        my = p[1] + (q[1] - p[1]) * lpos + loff[1]
        ax.text(mx, my, label, fontsize=8.2, color=col, ha='center', va='center',
                bbox=dict(fc='white', ec='none', pad=0.5), zorder=5)

# forward
arrow('Ingestion', 'bottom', 'Carding', 'top')
arrow('Research', 'bottom', 'Carding', 'top', fa=0.2, fb=0.85)
arrow('Carding', 'right', 'Reasoning', 'left', both=True)
arrow('Carding', 'bottom', 'Layout', 'top', fa=0.75, fb=0.3)
arrow('Layout', 'bottom', 'Rendering', 'top')
arrow('Rendering', 'bottom', 'Invention', 'top', fa=0.1, fb=0.6)
arrow('Rendering', 'bottom', 'Pacing', 'top', fa=0.35, fb=0.5)
arrow('Rendering', 'bottom', 'Reading', 'top', fa=0.65, fb=0.35)
arrow('Rendering', 'bottom', 'Performance', 'top', fa=0.92, fb=0.25, label='once the reading\nmatches the vision', lpos=0.6, loff=(5, 1.5))
arrow('Performance', 'right', 'Voice capture', 'left', fa=0.6, fb=0.5)
# back
arrow('Invention', 'top', 'Carding', 'bottom', fa=0.15, fb=0.1, back=True, label='new cards', lpos=0.5, loff=(0, 0))
arrow('Pacing', 'left', 'Layout', 'left', fa=0.7, fb=0.4, rad=-0.42, back=True, label='missing\nkey frames', lpos=0.5, loff=(-9, 0))
arrow('Reading', 'top', 'Reasoning', 'bottom', fa=0.98, fb=0.62, back=True, label='direction', lpos=0.5, loff=(0, 0))
arrow('Performance', 'top', 'Reasoning', 'right', fa=0.8, fb=0.4, rad=0.15, back=True, label='facts', lpos=0.5, loff=(3, 0))
arrow('Performance', 'top', 'Layout', 'right', fa=0.4, fb=0.35, rad=0.25, back=True, label='lines,\nmotives', lpos=0.45, loff=(3, 0))

ax.text(142, 62, 'The loops repeat, many\ntimes over: read, discuss,\nre-plan, re-render, until\nthe reading matches\nthe vision.', fontsize=9.2, ha='center', va='top', color='#7a5c99', fontstyle='italic')
ax.text(142, 121.5, 'Records', fontsize=11, fontweight='bold', ha='center', color=DIM)
ax.text(142, 96, 'Every decision, from every\nstage, with who made it.', fontsize=8.6, ha='center', va='top', color=DIM, linespacing=1.35)
ax.plot([123, 123], [-2, 120], color='#bbbbbb', lw=1, ls=':')

ax.text(78, 150, 'The process, stage by stage', fontsize=15, fontweight='bold', ha='center', color=INK)
ax.text(78, 146.5, 'Black: the work moving forward.  Purple dashed: what flows back.  Right: the records.',
        fontsize=9.3, ha='center', color=DIM)

# outputs: three ways to use it
OY = -2
ax.plot([0, 158], [OY + 2.5, OY + 2.5], color='#bbbbbb', lw=1)
ax.text(1, OY + 0.2, 'How it is used: three outputs', fontsize=12, fontweight='bold', color=INK, va='top')
outs = [('1. The synthesis', [('G', 'Final render, to readers')], ''),
        ('2. The edited performance (in pilot)', [('H', "The author's spoken words"), ('D', 'Edited only as needed')], ''),
        ('3. A packet for a human writer', [('H', 'The recordings'), ('G', 'Outlines and notes'), ('D', 'Cards and ledger: the oracle'), ('H', 'A human writes the prose')], '')]
ox = 0
for title, chips, verdict in outs:
    w = 51
    yt = OY - 4.5
    h = PAD_T + 4 * STEP + 1.2
    ax.add_patch(FancyBboxPatch((ox, yt - h), w, h, boxstyle='round,pad=0.3,rounding_size=1.4', fc='white', ec=EDGE, lw=1.4, zorder=2))
    ax.text(ox + 1.4, yt - 2.5, title, fontsize=11.5, fontweight='bold', color=INK, va='center', zorder=3)
    cy = yt - PAD_T
    for kind, text in chips:
        ax.add_patch(FancyBboxPatch((ox + 1.4, cy - CHIP_H), w - 2.8, CHIP_H, boxstyle='round,pad=0.1,rounding_size=0.7', fc=C[kind], ec='#666666', lw=0.7, zorder=3))
        ax.text(ox + w / 2, cy - CHIP_H / 2, text, fontsize=8.5, ha='center', va='center', color=INK, zorder=4)
        cy -= STEP
    ax.text(ox + w / 2, yt - h + 2.4, verdict, fontsize=9, fontstyle='italic', fontweight='bold', color=DIM, ha='center', va='center', zorder=3)
    ox += w + 2.5
ax.legend(handles=[Patch(fc=C[k], ec='#666666', label=NAMES[k]) for k in 'HNDGK'],
          loc='lower left', bbox_to_anchor=(0.0, 0.0), ncol=2, fontsize=9.3, frameon=False)
fig.savefig('images/the-process.png', dpi=150, bbox_inches='tight', facecolor='white')
print('ok')
