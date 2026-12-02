#!/usr/bin/env python3
# Generate 3 parallel codex prompt files for EP015 (S3E04 미러, v5 parallel + v6 CHARLOCK).
import json, os

NL = chr(10)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = 'EP015'
ps = json.load(open(os.path.join(ROOT, f'episodes/{EP}/script/panel-script.json'), encoding='utf-8'))
panels = sorted(ps['panels'], key=lambda p: (p['page_number'], p['panel_id']))
assert len(panels) == 45, f'expected 45 panels, got {len(panels)}'

full_pages = [p['panel_id'] for p in panels if 'silence' in str(p.get('visual_type', '')).lower()]
assert full_pages == ['p1-1', 'p6-1', 'p11-1', 'p15-1'], full_pages
fp_note = ', '.join(full_pages)

STYLE = 'Bold clean ink linework, flat vibrant cell-shaded colors, rounded expressive character designs, dramatic but playful composition, distinctive 1980s Akira Toriyama manga aesthetic. Simple but expressive backgrounds with bold black shadows. Clean panel borders, dynamic perspective.'

DNA = '''CHARACTER DNA (fixed):
- Wangmiao (왕먀오): 30s Chinese man, neat black hair, big horn-rimmed glasses with white light reflection, thin build, blue-grey shirt (no lab coat), sleeves neatly rolled. Calm scholar posture.
- Shi Qiang (스치친): 40s Chinese man, messy black hair, heavy stubble/beard, narrow tired shrewd eyes, heavy build, worn olive jacket, unlit cigarette between fingers.
- Yang Dong (양동, supporting): 20s Chinese woman, oval face slightly longer than wide, narrow forehead, small straight nose, thin eyebrows, calm almond eyes, neat small mouth; straight black hair below shoulders with bangs swept from her left to her right; light sky-blue blouse under grey cardigan, small brown leather document bag. Follow episodes/EP010/characters/assets/yangdong-canonical.png EXACTLY when she appears.
- 1379번 감시자 (the watcher): NEVER a clear face or body. Appears ONLY as a backlit silhouette behind amber-lit glass, or as an amber glowing message window. Face never visible, no memorable features, no individuality - a shape of doubt, not a person. If a figure must be shown: distant, dark, rim-lit in amber from behind.
- 소페르 (Sophon system): NO human form. Appears ONLY as green terminal-tone patch blocks, sawtooth waveforms and glitch geometry (red accent for corrections).
- 연구팀/통제실 직원: generic varied staff, non-recurring, no memorable faces, simple research attire.
- Palette: present-day scenes = blue-grey cool tone; official patch code/UI = green terminal tone (red for corrections); 1379 unofficial channel messages = warm amber/orange terminal tone; past archival material = warm sepia. Full-page silence panels: ''' + fp_note + '''.'''

THEME = '''EP015-specific visual motif (거울/미러):
- The core image idea of this episode is TWO LABORATORIES FACING EACH OTHER as an infinite mirror: humanity debugging Sophon while Sophon debugs humanity. Use symmetric compositions, reflections, and mirrored framing where the panel-script calls for it.
- Message windows (amber=1379 unofficial, green=official Sophon patch) are glow rectangles with abstract geometry - NEVER render any readable letters, numbers or symbols. Leave clear negative space where text overlays will be added later.
'''

LOCK = '''MANDATORY CHARACTER LOCK (chairman directive v6, 2026-11-13 13:31 - omit and the whole batch fails):
BEFORE generating anything, READ these canonical sheets:
- episodes/EP006/characters/assets/wangmiao-canonical.png (Wangmiao)
- episodes/EP006/characters/assets/shi-qiang-canonical.png (Shi Qiang)
Also READ episodes/EP006/panels/assets/p2-1.png (Wangmiao) and episodes/EP006/panels/assets/p3-1.png (Shi Qiang) FIRST and match facial proportions, outfits, ink weight and shading EXACTLY (chairman directive 2026-11-10 07:30).
Then WRITE a 3-line description of each character's features from the sheets in your log BEFORE the first generation. Generating without these descriptions is forbidden.
Before generating EACH panel, print one confirmation line in your log:
[CHARLOCK] <panel_id>: <character names> = canonical sheet standard (face proportions/hair/glasses/outfit/ink weight/shading matched)
For panels with no characters print: [CHARLOCK] <panel_id>: no characters (scenery/graphic only).
Post-hoc character QA comparison is NOT performed - this pre-read procedure is the only guarantee. Follow it strictly.'''

GROUPS = [('x1', 1, 5, 'Pages 1-5 open the episode: the EP014 answer arrives (amber reply, identity withheld), patch anomalies reproduce the human error order, submitted-vs-unsubmitted documentary comparison, reverse-learning proof. p1-1 is a wordless full-page symmetric cold open - both sides reading each other simultaneously.'),
          ('x2', 6, 10, 'Pages 6-10 carry the mirror middle: two laboratories in infinite reflection (p6-1 wordless full-page signature shot), cost of stopping submission, midpoint fake-defeat (submit or not - the enemy trains on our bug reports), 1379 amber paradox, redesigning disclosure conditions.'),
          ('x3', 11, 15, 'Pages 11-15 close: all-is-lost wordless full page (p11-1 - leaked thought is irrecoverable), the detective traces the watcher gaze backward (p12), limited-disclosure method (p13), observation-as-dialogue execution (p14), p15-1 wordless full-page closing - the recurring unfixed blank as the S3E05 hook (1379 only as amber backlit silhouette).')]

for gname, p0, p1, note in GROUPS:
    sel = [p for p in panels if p0 <= p['page_number'] <= p1]
    lines = [f'{EP} (S3E04 미러 - Mirror) phase4 panel generation - parallel group ep015-{gname} (pages {p0}-{p1}).', '']
    lines += LOCK.split(NL) + ['']
    lines += DNA.split(NL) + ['']
    lines += THEME.split(NL) + ['']
    lines += [
        'Use the built-in image_gen tool to generate and save each panel image to:',
        f'/data/data/com.termux/files/home/.openclaw/workspace/creative-loop-engineering3/episodes/{EP}/panels/assets/<panel_id>.png',
        '',
        'STYLE_BLOCK at the front of every prompt:',
        STYLE,
        '',
        f'Common rules: NO Korean text/letters in images (post-process SVG overlay). NO readable letters, numbers or symbols anywhere - abstract glow geometry only. Full-page/silence panels get maximum impact. {note} After saving, verify each file is over 300KB, retry if not. Print the size table at the end.',
        '',
        'Panels:',
        '',
    ]
    for p in sel:
        chars = ', '.join(p.get('characters_in_frame', [])) or 'no characters'
        pal = p.get('color_palette', '')
        lines.append(f"- {p['panel_id']} ({p.get('camera_angle','normal')}, {p.get('visual_type','normal')}) [in frame: {chars}] (palette: {pal}): {p['description']}")
    path = os.path.join(ROOT, f'prompt-{EP.lower()}-{gname}.txt')
    open(path, 'w', encoding='utf-8').write(NL.join(lines) + NL)
    print(f'{path}: {len(sel)} panels (pages {p0}-{p1})')
print('done')
