import re, os

# 1. Create the Minimalist B&W Python Favicon (< [Python Logo] > inside black squircle)
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="115" fill="#000000"/>
  <path d="M 135 160 L 55 256 L 135 352" fill="none" stroke="#ffffff" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M 377 160 L 457 256 L 377 352" fill="none" stroke="#ffffff" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <g transform="translate(156, 156) scale(8.33)">
    <path fill="#ffffff" stroke="#000000" stroke-width="0.3" fill-rule="evenodd" d="M11.914 0C5.82 0 6.2 2.642 6.2 2.642l.008 2.738h5.814v.821H3.898S0 5.758 0 11.907c0 6.147 3.403 5.93 3.403 5.93h2.03v-2.853s-.11-3.402 3.35-3.402h5.765s3.24.052 3.24-3.131V1.432S18.28 0 11.914 0zm-3.206 1.84a1.045 1.045 0 1 1 0 2.093 1.045 1.045 0 0 1 0-2.093z"/>
    <path fill="#ffffff" stroke="#000000" stroke-width="0.3" fill-rule="evenodd" d="M12.086 24c6.094 0 5.714-2.642 5.714-2.642l-.008-2.738h-5.814v-.821h8.124S24 18.242 24 12.093c0-6.147-3.403-5.93-3.403-5.93h-2.03v2.853s.11 3.402-3.35 3.402h-5.765s-3.24-.052-3.24 3.131v7.02S5.72 24 12.086 24zm3.206-1.84a1.045 1.045 0 1 1 0-2.093 1.045 1.045 0 0 1 0 2.093z"/>
  </g>
</svg>"""

with open("images/python-favicon.svg", "w", encoding="utf-8") as f:
    f.write(FAVICON_SVG)
print("1. images/python-favicon.svg generated!")

# 2. Read the battle-tested pseudo.html as our base
with open("pseudo.html", "r", encoding="utf-8") as f:
    html = f.read()

# Update title & favicon
html = re.sub(r"<title>.*?</title>", "<title>Python 3 Runner</title>", html)
html = re.sub(r'<link[^>]+rel="(?:shortcut\s+)?(?:icon|apple-touch-icon)"[^>]*>\n?', '', html)
html = html.replace("</title>", '</title>\n  <link rel="icon" type="image/svg+xml" href="/images/python-favicon.svg?v=1" />')

# Inject Screen Layout CSS
screen_css = """
    /* OUTPUT SCREEN - EXACT POSITIONING */
    #outputScreenPanel {
      display: none;
      flex-direction: column;
      background: #101012;
      border-left: 1px solid var(--border);
      min-width: 140px;
      min-height: 100px;
      overflow: hidden;
      transition: opacity 0.2s ease;
    }
    #outputScreenResizer {
      display: none;
      width: 6px;
      background: #18181b;
      border-left: 1px solid var(--border);
      border-right: 1px solid var(--border);
      cursor: col-resize;
      z-index: 30;
    }
    .screen-canvas-wrap {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 10px;
      background: #0c0c0e;
      overflow: auto;
    }
    #outputCanvas {
      background: #111113;
      border: 1px solid var(--border);
      border-radius: 8px;
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
      box-shadow: 0 4px 18px rgba(0,0,0,0.5);
    }

    /* 1. Normal mode: Screen is NEXT TO code, ABOVE console */
    body.screen-open:not(.focus-mode) .center-workspace {
      display: grid !important;
      grid-template-columns: 1fr auto var(--screen-w, 44%) !important;
      grid-template-rows: 1fr auto var(--console-h, 210px) !important;
      flex-direction: unset !important;
    }
    body.screen-open:not(.focus-mode) .editor-container { grid-column: 1; grid-row: 1; height: 100% !important; }
    body.screen-open:not(.focus-mode) #outputScreenResizer { display: flex; grid-column: 2; grid-row: 1; }
    body.screen-open:not(.focus-mode) #outputScreenPanel { display: flex; grid-column: 3; grid-row: 1; border-left: none; }
    body.screen-open:not(.focus-mode) .panel-resizer-h { grid-column: 1 / 4; grid-row: 2; height: 6px; cursor: row-resize; }
    body.screen-open:not(.focus-mode) .console-panel { grid-column: 1 / 4; grid-row: 3; width: 100% !important; }

    /* 2. Focus mode: Screen is ABOVE console, RIGHT OF code */
    @media (min-width: 861px) {
      body.focus-mode.screen-open .center-workspace {
        display: grid !important;
        grid-template-columns: 1fr auto var(--focus-col-w, 48%) !important;
        grid-template-rows: 1fr auto var(--console-h, 210px) !important;
        flex-direction: unset !important;
      }
      body.focus-mode.screen-open .editor-container { grid-column: 1; grid-row: 1 / 4; height: 100% !important; }
      body.focus-mode.screen-open #outputScreenResizer { display: flex; grid-column: 2; grid-row: 1 / 4; }
      body.focus-mode.screen-open #outputScreenPanel { display: flex; grid-column: 3; grid-row: 1; border-left: none; }
      body.focus-mode.screen-open .panel-resizer-h { grid-column: 3; grid-row: 2; height: 6px; width: 100%; cursor: row-resize; border-left: none; border-right: none; }
      body.focus-mode.screen-open .console-panel { grid-column: 3; grid-row: 3; width: 100% !important; }
    }

    @media (max-width: 860px) {
      body.screen-open .center-workspace { display: flex !important; flex-direction: column !important; }
      body.screen-open #editorContainer { flex: 1 1 240px !important; min-height: 180px; }
      body.screen-open #outputScreenResizer { display: none !important; }
      body.screen-open #outputScreenPanel { display: flex !important; height: 200px !important; border-top: 1px solid var(--border); border-left: none; flex-shrink: 0; }
      body.screen-open .console-panel { height: 180px !important; flex-shrink: 0; }
    }
  </style>"""
html = html.replace("  </style>", screen_css, 1)

# Add 🖥 Screen button to header
html = html.replace(
    '<button class="btn" id="btnToggleCatalog"',
    '<button class="btn" id="btnToggleScreen" title="Open Output Screen">🖥 Screen</button>\n      <button class="btn" id="btnToggleCatalog"',
    1
)

# Insert Screen Panel & Resizer HTML right before horizontal resizer
screen_html = """
      <div id="outputScreenResizer"></div>
      <section id="outputScreenPanel">
        <div class="panel-top-header">
          <span>OUTPUT SCREEN (TURTLE / CANVAS)</span>
          <div style="display:flex;gap:4px;">
            <button class="btn btn-icon" id="btnToggleGrid" style="height:22px;font-size:10px;">Grid</button>
            <button class="btn btn-icon" id="btnClearScreen" style="height:22px;font-size:10px;">Clear</button>
            <button class="btn btn-icon" id="btnCloseScreen" style="height:22px;font-size:10px;">✕</button>
          </div>
        </div>
        <div class="screen-canvas-wrap">
          <canvas id="outputCanvas" width="480" height="360"></canvas>
        </div>
      </section>
"""
html = re.sub(r'(\s*<div\s+(?:id="consoleResizer"|class="panel-resizer-h")[^>]*>)', screen_html + r"\1", html, count=1)

# Replace Palette HTML with rich Python 3 blocks
py_palette = """<aside class="block-palette-panel" id="blockPalette">
      <div class="panel-top-header"><span>Python 3 Palette</span><button class="btn btn-icon" id="btnCollapsePalette" style="height:22px;">◀</button></div>
      <div class="palette-group group-comments"><div class="palette-group-title">Comments</div><div class="palette-item" data-code="# comment"><span class="palette-item-text"># ...</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-var"><div class="palette-group-title">Variables</div><div class="palette-item" data-code="x = 0"><span class="palette-item-text">x = 0</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="x += 1"><span class="palette-item-text">x += 1</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-io"><div class="palette-group-title">Input / Output</div><div class="palette-item" data-code='print("Hello")'><span class="palette-item-text">print(...)</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code='name = input("Enter: ")'><span class="palette-item-text">input(...)</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-sel"><div class="palette-group-title">Conditionals</div><div class="palette-item" data-code="if x > 0:"><span class="palette-item-text">if ...:</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="elif x == 0:"><span class="palette-item-text">elif ...:</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="else:"><span class="palette-item-text">else:</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-iter"><div class="palette-group-title">Loops</div><div class="palette-item" data-code="for i in range(1, 6):"><span class="palette-item-text">for i in range(...):</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="while count > 0:"><span class="palette-item-text">while ...:</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="break"><span class="palette-item-text">break</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-arr"><div class="palette-group-title">Lists & Dicts</div><div class="palette-item" data-code="items = [1, 2, 3]"><span class="palette-item-text">items = [...]</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="items.append(4)"><span class="palette-item-text">.append(...)</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code='data = {"key": "val"}'><span class="palette-item-text">data = {...}</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-sub"><div class="palette-group-title">Functions</div><div class="palette-item" data-code="def greet(name):"><span class="palette-item-text">def ...(...):</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="    return value"><span class="palette-item-text">return ...</span><button class="palette-add-btn">+</button></div></div>
      <div class="palette-group" style="color:var(--color-gfx)"><div class="palette-group-title">Turtle Screen</div><div class="palette-item" data-code="import turtle"><span class="palette-item-text">import turtle</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code='turtle.color("#38bdf8")'><span class="palette-item-text">turtle.color(...)</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.forward(80)"><span class="palette-item-text">turtle.forward(...)</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.right(90)"><span class="palette-item-text">turtle.right(...)</span><button class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.circle(40)"><span class="palette-item-text">turtle.circle(...)</span><button class="palette-add-btn">+</button></div></div>
    </aside>"""
html = re.sub(r'<aside\s+class="block-palette-panel"[^>]*>.*?</aside>', py_palette, html, count=1, flags=re.DOTALL)

# Update footer Support link to Python IDE
html = html.replace('subject=Support%20-%20Pseudo%20IDE', 'subject=Support%20-%20Python%20IDE')

# Inject Screen Resizer & Canvas Handlers into JavaScript
screen_js = """
    // --- OUTPUT SCREEN ENGINE ---
    const outCanvas = document.getElementById('outputCanvas');
    const outCtx = outCanvas ? outCanvas.getContext('2d') : null;
    let showGrid = false;
    const turtleState = { x: 240, y: 180, angle: 0, penDown: true, color: '#ffffff', size: 2, bg: '#111113' };

    function resetScreen() {
      if (!outCanvas || !outCtx) return;
      turtleState.x = outCanvas.width / 2; turtleState.y = outCanvas.height / 2;
      turtleState.angle = 0; turtleState.penDown = true; turtleState.color = '#ffffff'; turtleState.size = 2;
      outCtx.fillStyle = turtleState.bg;
      outCtx.fillRect(0, 0, outCanvas.width, outCanvas.height);
      if (showGrid) {
        outCtx.strokeStyle = '#222226'; outCtx.lineWidth = 1;
        for (let x = 0; x <= outCanvas.width; x += 40) { outCtx.beginPath(); outCtx.moveTo(x, 0); outCtx.lineTo(x, outCanvas.height); outCtx.stroke(); }
        for (let y = 0; y <= outCanvas.height; y += 40) { outCtx.beginPath(); outCtx.moveTo(0, y); outCtx.lineTo(outCanvas.width, y); outCtx.stroke(); }
      }
    }
    resetScreen();

    function openScreenIfNeeded() {
      if (!document.body.classList.contains('screen-open')) {
        document.body.classList.add('screen-open');
        const b = document.getElementById('btnToggleScreen');
        if (b) b.classList.add('active-toggle');
      }
    }

    const btnScreen = document.getElementById('btnToggleScreen');
    if (btnScreen) {
      btnScreen.addEventListener('click', () => {
        document.body.classList.toggle('screen-open');
        btnScreen.classList.toggle('active-toggle');
      });
    }
    const btnCloseScreen = document.getElementById('btnCloseScreen');
    if (btnCloseScreen) {
      btnCloseScreen.addEventListener('click', () => {
        document.body.classList.remove('screen-open');
        if (btnScreen) btnScreen.classList.remove('active-toggle');
      });
    }
    const btnClearScreen = document.getElementById('btnClearScreen');
    if (btnClearScreen) btnClearScreen.addEventListener('click', resetScreen);
    const btnToggleGrid = document.getElementById('btnToggleGrid');
    if (btnToggleGrid) btnToggleGrid.addEventListener('click', () => { showGrid = !showGrid; btnToggleGrid.classList.toggle('active-toggle', showGrid); resetScreen(); });

    // Output Screen Resizer Dragging (mouse + touch)
    const scrResizer = document.getElementById('outputScreenResizer');
    if (scrResizer) {
      let isDragging = false;
      const onMove = (clientX) => {
        if (!isDragging) return;
        const ws = document.querySelector('.center-workspace').getBoundingClientRect();
        const distRight = ws.right - clientX;
        const pct = Math.max(22, Math.min(68, Math.round((distRight / ws.width) * 100)));
        document.documentElement.style.setProperty('--screen-w', pct + '%');
        document.documentElement.style.setProperty('--focus-col-w', pct + '%');
      };
      scrResizer.addEventListener('pointerdown', (e) => {
        isDragging = true;
        scrResizer.setPointerCapture(e.pointerId);
        document.body.classList.add('no-transition');
      });
      scrResizer.addEventListener('pointermove', (e) => { if (isDragging) onMove(e.clientX); });
      const onUp = (e) => {
        if (isDragging) {
          isDragging = false;
          try { scrResizer.releasePointerCapture(e.pointerId); } catch (_) {}
          document.body.classList.remove('no-transition');
        }
      };
      scrResizer.addEventListener('pointerup', onUp);
      scrResizer.addEventListener('pointercancel', onUp);
    }
"""

html = html.replace('</script>\n</body>', screen_js + '\n  </script>\n</body>')

with open("python.html", "w", encoding="utf-8") as f:
    f.write(html)

sz = os.path.getsize("python.html")
print(f"2. python.html built successfully ({sz} bytes)!")
