from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Heb',  r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('HebB', r'C:\Windows\Fonts\arialbd.ttf'))

# ── colours ───────────────────────────────────────────────────────────────────
C_DARK  = colors.HexColor('#1a1a2e')
C_BLUE  = colors.HexColor('#16213e')
C_MID   = colors.HexColor('#0f3460')
C_GREEN = colors.HexColor('#155724')
C_TEAL  = colors.HexColor('#0c5460')
C_RED2  = colors.HexColor('#721c24')
C_BG    = colors.HexColor('#f8f9fa')
C_CODE  = colors.HexColor('#f1f3f4')
C_LINE  = colors.HexColor('#dee2e6')
C_WHITE = colors.white
C_NATI  = colors.HexColor('#d4edda')
C_ITAI  = colors.HexColor('#d1ecf1')
C_NOA   = colors.HexColor('#f8d7da')
C_WARN  = colors.HexColor('#fff3cd')

# ── styles ────────────────────────────────────────────────────────────────────
S = {
    'cover_title': ParagraphStyle('ct', fontName='HebB', fontSize=28,
                                   textColor=C_WHITE, alignment=TA_CENTER,
                                   spaceAfter=8, leading=36),
    'cover_sub':   ParagraphStyle('cs', fontName='Heb', fontSize=13,
                                   textColor=colors.HexColor('#adb5bd'),
                                   alignment=TA_CENTER, spaceAfter=4),
    'h1':  ParagraphStyle('h1', fontName='HebB', fontSize=15,
                           textColor=C_DARK, alignment=TA_LEFT,
                           spaceBefore=12, spaceAfter=5),
    'h2':  ParagraphStyle('h2', fontName='HebB', fontSize=12,
                           textColor=C_MID, alignment=TA_LEFT,
                           spaceBefore=8, spaceAfter=4),
    'h3':  ParagraphStyle('h3', fontName='HebB', fontSize=11,
                           textColor=C_BLUE, alignment=TA_LEFT,
                           spaceBefore=6, spaceAfter=3),
    'body': ParagraphStyle('body', fontName='Heb', fontSize=10,
                            alignment=TA_LEFT, spaceAfter=4, leading=16),
    'bul':  ParagraphStyle('bul', fontName='Heb', fontSize=10,
                            alignment=TA_LEFT, spaceAfter=3,
                            leftIndent=15, leading=15),
    'code': ParagraphStyle('code', fontName='Courier', fontSize=8.5,
                            alignment=TA_LEFT, spaceAfter=0,
                            backColor=C_CODE, borderPad=5, leading=13),
    'check': ParagraphStyle('chk', fontName='Heb', fontSize=10,
                             alignment=TA_LEFT, spaceAfter=3, leading=15),
    'nati_h': ParagraphStyle('nh', fontName='HebB', fontSize=13,
                              textColor=C_GREEN, alignment=TA_LEFT,
                              spaceBefore=10, spaceAfter=5),
    'itai_h': ParagraphStyle('ih', fontName='HebB', fontSize=13,
                              textColor=C_TEAL, alignment=TA_LEFT,
                              spaceBefore=10, spaceAfter=5),
    'noa_h':  ParagraphStyle('oh', fontName='HebB', fontSize=13,
                              textColor=C_RED2, alignment=TA_LEFT,
                              spaceBefore=10, spaceAfter=5),
}

W = A4[0] - 4 * cm

def sp(n=6): return Spacer(1, n)
def hr(): return HRFlowable(width='100%', thickness=1, color=C_LINE, spaceAfter=4)

def h1(t):
    return [HRFlowable(width='100%', thickness=2, color=C_DARK, spaceAfter=3),
            Paragraph(t, S['h1'])]

def h2(t): return Paragraph(t, S['h2'])
def h3(t): return Paragraph(t, S['h3'])
def body(t): return Paragraph(t, S['body'])
def bul(t):  return Paragraph('• ' + t, S['bul'])
def chk(sym, t): return Paragraph(sym + '  ' + t, S['check'])

def code_block(lines):
    return Paragraph('<br/>'.join(lines), S['code'])

def colored_box(paragraphs, bg):
    tbl = Table([[p] for p in paragraphs], colWidths=[W])
    tbl.setStyle(TableStyle([
        ('BACKGROUND',   (0,0), (-1,-1), bg),
        ('LEFTPADDING',  (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING',   (0,0), (0,0),   8),
        ('BOTTOMPADDING',(0,-1),(-1,-1), 8),
    ]))
    return tbl

def tbl(rows, headers, widths=None):
    if widths is None:
        widths = [W / len(headers)] * len(headers)
    hrow = [Paragraph(c, ParagraphStyle('th', fontName='HebB', fontSize=10,
             textColor=C_WHITE, alignment=TA_CENTER)) for c in headers]
    data = [hrow] + [[Paragraph(str(c), ParagraphStyle('td', fontName='Heb',
             fontSize=10, alignment=TA_CENTER, leading=14)) for c in row]
             for row in rows]
    t = Table(data, colWidths=widths)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,0),  C_DARK),
        ('ROWBACKGROUNDS',(0,1), (-1,-1), [C_WHITE, C_BG]),
        ('GRID',          (0,0), (-1,-1), 0.5, C_LINE),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    return t

# ── document ──────────────────────────────────────────────────────────────────
OUT = r'C:\Programming_Courses\Python\Python Pygame Project\docs\team_briefing.pdf'
doc = SimpleDocTemplate(OUT, pagesize=A4,
                        rightMargin=2*cm, leftMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)
story = []

# ── COVER ─────────────────────────────────────────────────────────────────────
cover = Table([
    [Paragraph('Semester Under Fire', S['cover_title'])],
    [Paragraph('Team Briefing Document', S['cover_sub'])],
    [sp(4)],
    [Paragraph('Nati  •  Itai  •  Noa', S['cover_sub'])],
    [Paragraph('Ruppin Academic Center  |  Submission: 19/07/2026', S['cover_sub'])],
], colWidths=[W])
cover.setStyle(TableStyle([
    ('BACKGROUND',    (0,0), (-1,-1), C_DARK),
    ('TOPPADDING',    (0,0), (-1,-1), 14),
    ('BOTTOMPADDING', (0,0), (-1,-1), 14),
]))
story += [cover, sp(16)]

# ── 1. ABOUT ──────────────────────────────────────────────────────────────────
story += h1('1. About the Game')
story += [
    body('2D survival game in Python + Pygame. You play an Israeli student on campus who must survive.'),
    body('Collect resources, shoot paper balls at enemies, and avoid being caught by the professor, deadline, missiles — and especially the military officer.'),
    sp(4),
    tbl([
        ['Semester Under Fire', 'Game name'],
        ['Python 3.12 + Pygame 2.6', 'Technology'],
        [r'C:\Programming_Courses\Python\Python Pygame Project', 'Project folder'],
        ['py -3.12 main.py', 'How to run'],
        ['19/07/2026', 'Submission date'],
    ], ['Value', 'Field'], widths=[W*0.55, W*0.45]),
    sp(8),
]

# ── 2. HOW TO RUN ─────────────────────────────────────────────────────────────
story += h1('2. How to Run')
story += [
    bul('Make sure Pygame is installed:  pip install pygame'),
    bul('Run the game:  py -3.12 main.py'),
    bul('On the menu screen — press ENTER to start'),
    sp(4),
    tbl([
        ['WASD / Arrow Keys', 'Move'],
        ['SPACE',             'Shoot a paper ball'],
        ['M',                 'Mute / Unmute music'],
        ['R',                 'Play again (Game Over screen)'],
        ['ENTER',             'Start / Return to menu'],
    ], ['Key', 'Action'], widths=[W*0.3, W*0.7]),
    sp(8),
]

# ── 3. FILE STRUCTURE ─────────────────────────────────────────────────────────
story += h1('3. File Structure')
story += [
    code_block([
        'Python Pygame Project/',
        '├── main.py          &lt;-- game loop, 3 screens (menu / playing / game over)',
        '├── player.py        &lt;-- Player class',
        '├── enemy.py         &lt;-- 4 enemy types + factory function',
        '├── collectible.py   &lt;-- 5 collectible types',
        '├── bullet.py        &lt;-- paper ball projectile',
        '├── settings.py      &lt;-- ALL constants (speeds, sizes, colours, scores)',
        '├── assets/          &lt;-- images and sounds (currently empty)',
        '├── docs/            &lt;-- this document and other team docs',
        '└── README.md',
    ]),
    sp(8),
]

# ── 4. FILE BY FILE ───────────────────────────────────────────────────────────
story += h1('4. File-by-File Explanation')

# settings.py
story += [h2('settings.py — The Control Panel')]
story += [
    body('All numbers live here. To change speed, size, or score — edit this file only. Never scatter magic numbers across multiple files.'),
    sp(4),
    tbl([
        ['SCREEN_WIDTH / HEIGHT', '800 x 600 pixels'],
        ['FPS',                   '60 frames per second'],
        ['PLAYER_SPEED',          '5  — pixels moved per frame'],
        ['PLAYER_LIVES',          '3'],
        ['PLAYER_SIZE',           '40 px  (starting size)'],
        ['MAX_PLAYER_SIZE',       '64 px  (cap after collecting items)'],
        ['SCORE_PER_LEVEL',       '100  — points needed to advance one level'],
        ['INVINCIBLE_DURATION',   '120 frames = 2 seconds of flicker after a hit'],
        ['BULLET_SPEED',          '10'],
        ['PROFESSOR_SPEED',       '2.0'],
        ['MISSILE_SPEED',         '4.0'],
        ['DEADLINE_SPEED',        '1.5'],
        ['OFFICER_SPEED',         '3.0'],
        ['SPEED_INCREASE_PER_LEVEL', '0.3 extra speed added to enemies each level'],
    ], ['Constant', 'Value / Meaning'], widths=[W*0.45, W*0.55]),
    sp(8),
]

# player.py
story += [h2('player.py — Player class')]
story += [
    body('Inherits from pygame.sprite.Sprite — Pygame\'s built-in base class that gives us .image and .rect for free, used for drawing and collision detection.'),
    sp(4),
    tbl([
        ['self.lives',      'Remaining lives'],
        ['self.score',      'Current score'],
        ['self.size',       'Current pixel size (grows when collecting items)'],
        ['self.invincible', 'True for 2 seconds after taking a hit'],
        ['self.aim_dx/dy',  'Last movement direction — bullets fire this way'],
    ], ['Field', 'Description'], widths=[W*0.32, W*0.68]),
    sp(6),
    tbl([
        ['update()',                'Called every frame — handles movement and invincibility'],
        ['_handle_movement()',      'Reads keys, moves rect. clamp_ip() keeps player on screen'],
        ['_update_invincibility()', 'Flicker: toggles visible every 5 frames using modulo'],
        ['take_hit()',              'Subtracts a life, activates invincibility. Returns False if already invincible'],
        ['collect(kind)',           'Adds score + grows player by 3 px (capped at MAX_PLAYER_SIZE)'],
        ['fire()',                  'Returns aim direction and starts shoot cooldown'],
        ['draw(surface)',           'Draws player only if visible=True (flicker effect)'],
    ], ['Method', 'Description'], widths=[W*0.35, W*0.65]),
    sp(8),
]

# bullet.py
story += [h2('bullet.py — Bullet (paper ball)')]
story += [
    body('Takes x, y, dx, dy (direction). Normalises direction with math.hypot so diagonal shots travel at the same speed as straight shots.'),
    body('Every frame it moves itself. When it exits the screen — self.kill() removes it from all sprite groups automatically.'),
    sp(8),
]

# collectible.py
story += [h2('collectible.py — Collectible items')]
story += [
    tbl([
        ['coffee',       'C', '10',  'Brown'],
        ['notes',        'N', '15',  'Pale yellow'],
        ['energy_drink', 'E', '20',  'Bright green'],
        ['money',        '$', '25',  'Dark green'],
        ['food',         'F', '10',  'Orange'],
    ], ['Type', 'Letter', 'Score', 'Colour'], widths=[W*0.28, W*0.15, W*0.17, W*0.4]),
    sp(4),
    body('spawn_random_collectible() — picks a random type and places it at a random screen position.'),
    sp(8),
]

# enemy.py
story += [h2('enemy.py — Enemies')]
story += [
    body('All enemies inherit from Enemy (which inherits from Sprite). random_edge_position() returns a point just outside one of the 4 screen edges.'),
    sp(4),
    tbl([
        ['Professor', 'Red, glasses',   'Chases player — calculates angle with math.hypot every frame', '2.0'],
        ['Missile',   'Orange triangle','Falls straight down, self.kill() when off screen',              '4.0'],
        ['Deadline',  'Purple "DL"',    'Chases like Professor but slower',                              '1.5'],
        ['Officer',   'Blue "IDF"',     'Bounces off walls randomly. Unlocks at level 3.',               '3.0'],
    ], ['Class', 'Appearance', 'Behaviour', 'Speed'], widths=[W*0.17, W*0.2, W*0.45, W*0.18]),
    sp(4),
    body('spawn_enemy_for_level(level) — picks a random appropriate enemy and adds (level-1) * SPEED_INCREASE_PER_LEVEL to its speed.'),
    sp(8),
]

# main.py
story += [h2('main.py — Game class (the brain)')]
story += [
    tbl([
        ['STATE_MENU',      'Title / instructions screen'],
        ['STATE_PLAYING',   'Active gameplay'],
        ['STATE_GAME_OVER', 'End screen with restart option'],
    ], ['State', 'Description'], widths=[W*0.35, W*0.65]),
    sp(6),
    tbl([
        ['all_sprites',  'Every object on screen — used for drawing'],
        ['enemies',      'For collision with player and bullets'],
        ['collectibles', 'For collision with player'],
        ['bullets',      'For collision with enemies'],
    ], ['Sprite Group', 'Purpose'], widths=[W*0.3, W*0.7]),
    sp(6),
    tbl([
        ['_load_backgrounds()', 'Loads 3 background images. Falls back to solid colour if file missing'],
        ['_setup_game()',        'Resets everything for a fresh game'],
        ['run()',                'Main loop: handle_events → update → draw, 60 fps'],
        ['_check_collisions()',  'Player↔enemy: take_hit | bullet↔enemy: kill+score | player↔item: collect'],
        ['_check_level_up()',    'Every 100 points: level++ and swap background'],
        ['_draw_game()',         'Draws background, sprites, HUD, and DRAFTED! flash'],
    ], ['Method', 'Description'], widths=[W*0.35, W*0.65]),
    sp(8),
]

# ── 5. STATUS ─────────────────────────────────────────────────────────────────
story += h1('5. Current Status')

done_items = ['Player movement (WASD + arrow keys)',
              'Paper ball shooting (SPACE)',
              'Flicker + invincibility on hit',
              'Lives system → Game Over',
              '4 enemy types with different behaviours',
              '5 collectible types',
              'Player grows on each collect (+3 px, max 64)',
              'Level up every 100 points',
              'Enemies get faster each level',
              'Background changes per level (with colour fallback)',
              'DRAFTED! flash when Officer hits you',
              'Background music + mute (M key)',
              '3 screens: menu / game / game over']

todo_items = ['Art: player sprite, enemy sprites, collectible sprites, 3 backgrounds',
              'Sound: shoot.wav, collect.wav, hit.wav, music.mp3',
              'Level announcement text ("Week 1 — Semester begins...")',
              'Gradual enemy unlock by level',
              'Final README + demo video (3-6 min)']

story += [
    colored_box([Paragraph('What works now', S['h2'])] +
                [Paragraph('✅  ' + t, S['bul']) for t in done_items], C_NATI),
    sp(6),
    colored_box([Paragraph('Still needed', S['h2'])] +
                [Paragraph('❌  ' + t, S['bul']) for t in todo_items], C_NOA),
    sp(8),
]

# ── 6. TASK DIVISION ──────────────────────────────────────────────────────────
story += h1('6. Task Division')
story.append(PageBreak())

# NATI
story += [Paragraph('Nati — main.py + game feel', S['nati_h'])]
story += [colored_box([
    h3('Task 1 — Level announcement text'),
    body('In settings.py add:'),
    code_block([
        'LEVEL_MESSAGES = [',
        '    "Week 1 — Semester begins. The professor has his eye on you.",',
        '    "Week 2 — Midterms. Deadlines are closing in.",',
        '    "Week 3 — Out of money. Find cash fast.",',
        '    "Week 4 — Draft notice arrived. Watch out for the officer.",',
        '    "Week 5 — Total chaos. Just survive.",',
        ']',
    ]),
    body('In main.py, inside _check_level_up: when the level increases, store the message in self.level_message and display it centred on screen for 180 frames (3 seconds) using a self.level_message_timer countdown.'),
    sp(6),
    h3('Task 2 — Score popup (+10 floating text)'),
    body('When a collectible is picked up, show "+10" that floats upward and fades. In _setup_game:'),
    code_block(['self.score_popups = []  # list of [text, x, y, timer]']),
    body('When an item is collected — append to the list. Each frame: y -= 1, timer -= 1, remove when timer reaches 0. Draw in _draw_game after sprites.'),
], C_NATI), sp(8)]

# ITAI
story += [Paragraph('Itai — enemy.py + game balance', S['itai_h'])]
story += [colored_box([
    h3('Task 1 — Gradual enemy unlock by level'),
    body('Currently spawn_enemy_for_level picks from all types at level 1. Change it to:'),
    code_block([
        'def spawn_enemy_for_level(level):',
        '    choices = [Professor]                    # level 1 only',
        '    if level >= 2: choices.append(Missile)',
        '    if level >= 3: choices += [Deadline, Officer]',
        '    enemy = random.choice(choices)()',
        '    enemy.speed += (level - 1) * SPEED_INCREASE_PER_LEVEL',
        '    return enemy',
    ]),
    sp(6),
    h3('Task 2 — Fix Professor jitter'),
    body('The Professor can vibrate when it reaches the exact centre of the player (dist = 0 causes division by zero then jitter). Fix in Professor.update():'),
    code_block([
        'dist = math.hypot(dx, dy)',
        'if dist < 5:   # close enough — stop moving',
        '    return',
    ]),
    sp(6),
    h3('Task 3 — Understand the code'),
    body('Read enemy.py line by line before the defense. Be ready to explain: random_edge_position(), why we use math.hypot, what self.kill() does, and why we multiply by SPEED_INCREASE_PER_LEVEL.'),
], C_ITAI), sp(8)]

# NOA
story += [Paragraph('Noa — assets + visual integration', S['noa_h'])]
story += [colored_box([
    h3('Task 1 — Background images (most important)'),
    body('Generate 3 images with ChatGPT / DALL-E and save to assets/:'),
    tbl([
        ['bg_level1.jpg', 'Ruppin campus — daytime, cartoon style'],
        ['bg_level2.jpg', 'Ruppin campus — sunset'],
        ['bg_level3.jpg', 'Ruppin campus — night'],
    ], ['Filename', 'Description'], widths=[W*0.35, W*0.65]),
    body('Recommended prompt: "Ruppin Academic Center campus, daytime, cartoon style, 800x600, no text"'),
    body('Recommended size: 800x600 pixels. The code already loads them — just drop the files in assets/.'),
    sp(6),
    h3('Task 2 — Player sprite'),
    body('Create a PNG of a cartoon Israeli student, transparent background, 40x40 px. Save as assets/player.png'),
    body('In player.py __init__, replace the Surface creation with:'),
    code_block([
        'try:',
        '    img = pygame.image.load("assets/player.png").convert_alpha()',
        '    self.original_image = pygame.transform.scale(img, (PLAYER_SIZE, PLAYER_SIZE))',
        'except:',
        '    self.original_image = pygame.Surface(...)  # keep existing as fallback',
    ]),
    sp(6),
    h3('Task 3 — Sound files'),
    body('Find free files on freesound.org and save to assets/:'),
    tbl([
        ['shoot.wav',   'Paper crumple / throw sound'],
        ['collect.wav', 'Pickup / coin sound'],
        ['hit.wav',     'Impact / hurt sound'],
        ['music.mp3',   'Background music loop'],
    ], ['Filename (in assets/)', 'Description'], widths=[W*0.4, W*0.6]),
    body('No code changes needed — the game already loads these files automatically if they exist.'),
], C_NOA), sp(8)]

# ── 7. WORK PHASES ────────────────────────────────────────────────────────────
story += h1('7. Work Phases & Checkpoints')
story += [
    colored_box([
        h2('Phase A — Everyone works independently'),
        bul('Nati: level messages + score popups in main.py'),
        bul('Itai: gradual enemy unlock + Professor fix in enemy.py'),
        bul('Noa: create all assets (images + sounds)'),
    ], C_BG),
    sp(6),
    colored_box([
        h2('Checkpoint 1 — Merge and test'),
        Paragraph('py -3.12 main.py', ParagraphStyle('cmd', fontName='Courier',
                   fontSize=10, alignment=TA_LEFT, textColor=C_MID, spaceAfter=6)),
        chk('[ ]', 'Game opens without errors'),
        chk('[ ]', 'Level announcement text appears'),
        chk('[ ]', 'Enemies unlock gradually by level'),
        chk('[ ]', 'Score popup floats upward'),
        chk('[ ]', 'Background changes between levels'),
    ], C_WARN),
    sp(6),
    colored_box([
        h2('Phase B — Noa integrates assets into the code'),
        bul('Nati and Itai help plug in images and sounds'),
        bul('Run again and verify everything looks correct'),
    ], C_BG),
    sp(6),
    colored_box([
        h2('Checkpoint 2 — Full playtest'),
        bul('Everyone plays for 10 minutes'),
        bul('Note anything that feels broken, boring, or too hard'),
    ], C_WARN),
    sp(6),
    colored_box([
        h2('Phase C — Polish + submission'),
        bul('Finalise README.md'),
        bul('Record demo video (3-6 minutes): gameplay + code walkthrough'),
        bul('ZIP the project folder → submit to Moodle'),
    ], C_BG),
    sp(8),
]

# ── 8. GOLDEN RULES ───────────────────────────────────────────────────────────
story += h1('8. Golden Rules Before the Defense')
story += [
    colored_box([
        h2('Warning — There is a live defense (frontal exam)'),
        bul('Every line of code you write must be explainable by you'),
        bul('Do not copy code you do not understand'),
        bul('Before the defense: read your own files line by line'),
        bul('Typical defense questions:'),
        Paragraph('   "What is a Sprite?",  "How does the flicker work?",  "Why math.hypot?",  "What does self.kill() do?"', S['body']),
    ], colors.HexColor('#f8d7da')),
    sp(8),
]

doc.build(story)
print(f'PDF saved to: {OUT}')
