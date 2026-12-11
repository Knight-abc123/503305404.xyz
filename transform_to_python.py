import re, os

# 1. Generate the Minimalist B&W Python Favicon (< [Python Logo] > in black squircle)
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="115" fill="#000000"/>
  <!-- Left < Chevron -->
  <path d="M 135 160 L 55 256 L 135 352" fill="none" stroke="#ffffff" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Right > Chevron -->
  <path d="M 377 160 L 457 256 L 377 352" fill="none" stroke="#ffffff" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Minimalist B&W Python Logo Center -->
  <g transform="translate(156, 156) scale(8.33)">
    <path fill="#ffffff" stroke="#000000" stroke-width="0.3" fill-rule="evenodd" d="M11.914 0C5.82 0 6.2 2.642 6.2 2.642l.008 2.738h5ut\s+)?(?:icon|apple-touch-icon)"[^>]*>\n?', '', html)
html = html.replace('content="Pseudo IDE"', 'content="Python 3 IDE"')
html = html.replace("</title>", '</title>\n  <link rel="icon" type="image/svg+xml" href="/images/python-favicon.svg?v=1" />')

# Inject Screen Layout CSS into <style>
screen_css = """
    /* EXACT OUTPUT SCREEN LAYOUT */
    :root {
      --screen-w: 44%;
      --focus-col-w: 48%;
      --color-gfx: #38bdf8;
    }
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
      touch-action: none;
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
    body.screen-open:not(.focus-mode) #consoleResizer { grid-column: 1 / 4; grid-row: 2; height: 6px; cursor: row-resize; }
    body.screen-open:not(.focus-mode) #consolePanel { grid-column: 1 / 4; grid-row: 3; width: 100% !important; }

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
      body.focus-mode.screen-open #consoleResizer { grid-column: 3; grid-row: 2; height: 6px; width: 100%; cursor: row-resize; border-left: none; border-right: none; }
      body.focus-mode.screen-open #consolePanel { grid-column: 3; grid-row: 3; width: 100% !important; }
    }

    @media (max-width: 860px) {
      body.screen-open .center-workspace { display: flex !important; flex-direction: column !important; }
      body.screen-open #editorContainer { flex: 1 1 240px !important; min-height: 180px; }
      body.screen-open #outputScreenResizer { display: none !important; }
      body.screen-open #outputScreenPanel { display: flex !important; height: 200px !important; border-top: 1px solid var(--border); border-left: none; flex-shrink: 0; }
      body.screen-open #consolePanel { height: 180px !important; flex-shrink: 0; }
    }
  </style>"""
html = html.replace("  </style>", screen_css, 1)

# Add 🖥 Screen button to header
html = html.replace(
    '<button class="btn" id="btnToggleCatalog"',
    '<button class="btn" id="btnToggleScreen" title="Toggle Output Screen">🖥 Screen</button>\n      <button class="btn" id="btnToggleCatalog"',
    1
)

# Insert Output Screen Panel and Resizer between Editor and Console
screen_html = """
      <div id="outputScreenResizer"></div>
      <section id="outputScreenPanel">
        <div class="panel-top-header">
          <span>OUTPUT SCREEN (TURTLE / CANVAS)</span>
          <div style="display:flex; align-items:center; gap:4px;">
            <button class="btn btn-icon" id="btnToggleGrid" style="height:22px; font-size:10px;">Grid</button>
            <button class="btn btn-icon" id="btnClearCanvas" style="height:22px; font-size:10px;">Clear</button>
            <button class="btn btn-icon" id="btnCloseScreen" style="height:22px; font-size:10px;">✕</button>
          </div>
        </div>
        <div class="screen-canvas-wrap">
          <canvas id="outputCanvas" width="480" height="360"></canvas>
        </div>
      </section>
"""
html = re.sub(r'(\s*<div\s+class="panel-resizer-h"\s+id="consoleResizer"[^>]*>)', screen_html + r"\1", html, count=1)

# Replace Block Palette with Python 3 blocks
py_palette = """<aside class="block-palette-panel" id="blockPalette">
      <div class="panel-top-header"><span>Python 3 Palette</span><button class="btn btn-icon" id="btnCollapsePalette" style="padding:2px 6px; font-size:10px;">◀</button></div>
      <div class="palette-group group-comments"><div class="palette-group-title">Comments</div><div class="palette-item" data-code="# "><span class="palette-item-text"># ...</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-var"><div class="palette-group-title">Variables</div><div class="palette-item" data-code="x = 0"><span class="palette-item-text">x = 0</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="x += 1"><span class="palette-item-text">x += 1</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-io"><div class="palette-group-title">Input / Output</div><div class="palette-item" data-code='print("Hello")'><span class="palette-item-text">print(...)</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code='name = input("Enter: ")'><span class="palette-item-text">input(...)</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-sel"><div class="palette-group-title">Conditionals</div><div class="palette-item" data-code="if x > 0:"><span class="palette-item-text">if ...:</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="elif x == 0:"><span class="palette-item-text">elif ...:</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="else:"><span class="palette-item-text">else:</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-iter"><div class="palette-group-title">Loops</div><div class="palette-item" data-code="for i in range(1, 6):"><span class="palette-item-text">for i in range(...):</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="while count > 0:"><span class="palette-item-text">while ...:</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="break"><span class="palette-item-text">break</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-arr"><div class="palette-group-title">Lists & Dicts</div><div class="palette-item" data-code="items = [1, 2, 3]"><span class="palette-item-text">items = [...]</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="items.append(4)"><span class="palette-item-text">.append(...)</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code='data = {"key": "val"}'><span class="palette-item-text">data = {...}</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group group-sub"><div class="palette-group-title">Functions</div><div class="palette-item" data-code="def greet(name):"><span class="palette-item-text">def ...(...):</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="    return value"><span class="palette-item-text">return ...</span><button type="button" class="palette-add-btn">+</button></div></div>
      <div class="palette-group" style="color:var(--color-gfx)"><div class="palette-group-title">Turtle Screen</div><div class="palette-item" data-code="import turtle"><span class="palette-item-text">import turtle</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code='turtle.color("#38bdf8")'><span class="palette-item-text">turtle.color(...)</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.forward(80)"><span class="palette-item-text">turtle.forward(...)</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.right(90)"><span class="palette-item-text">turtle.right(...)</span><button type="button" class="palette-add-btn">+</button></div><div class="palette-item" data-code="turtle.circle(40)"><span class="palette-item-text">turtle.circle(...)</span><button type="button" class="palette-add-btn">+</button></div></div>
    </aside>"""
html = re.sub(r'<aside\s+class="block-palette-panel"[^>]*>.*?</aside>', py_palette, html, count=1, flags=re.DOTALL)

# Update Tab from "Python 3" to "Pseudocode" (Transpiler reverses direction)
html = html.replace('<button class="tab-btn" data-tab="tabPython">Python 3</button>', '<button class="tab-btn" data-tab="tabPython">Pseudocode</button>')
html = html.replace('<span>Auto-transpiled Python 3</span>', '<span>Auto-transpiled Cambridge Pseudocode</span>')
html = html.replace('<span>Pseudocode Catalog</span>', '<span>Python 3 Catalog</span>')
html = html.replace('placeholder="Search commands, syntax, definitions..."', 'placeholder="Search Python 3 commands, syntax, functions..."')

# Update Footer links
html = html.replace('subject=Support%20-%20Pseudo%20IDE', 'subject=Support%20-%20Python%20IDE')
html = html.replace('<a href="/" class="btn footer-home-btn" title="Back to Home">Home</a>', '<a href="/pseudo" class="btn footer-home-btn" title="Pseudocode IDE">Pseudo</a>\n      <a href="/" class="btn footer-home-btn" title="Back to Home">Home</a>')

# Replace Presets & Code with rich Python 3 demos
py_code_presets = """    const DEFAULT_CODE = `# Python 3 & Output Screen Demo
import turtle

name = input("Enter your name: ")
print(f"Hello, {name}! Drawing star on Output Screen...")

colors = ["#38bdf8", "#a78bfa", "#34d399", "#fbbf24", "#fb7185"]
turtle.pensize(3)
for i in range(5):
    turtle.color(colors[i])
    turtle.forward(90)
    turtle.right(144)

scores = [85, 92, 78, 95]
scores.append(88)
print("Scores:", scores)
print("Average:", round(sum(scores) / len(scores), 1))`;

    const CODE_PRESETS = [
      { id: 'demo', name: 'Turtle & Python Demo', code: DEFAULT_CODE },
      { id: 'blank', name: 'Blank canvas', code: '' },
      { id: 'spiral', name: 'Rainbow Spiral', code: `import turtle
colors = ["#60a5fa", "#34d399", "#fbbf24", "#fb7185", "#a78bfa"]
turtle.pensize(2)
for i in range(18):
    turtle.color(colors[i % 5])
    turtle.forward(15 + i * 7)
    turtle.right(60)` },
      { id: 'search', name: 'Linear Search', code: `names = ["Ali", "Sara", "Omar", "Lina"]
target = input("Search name: ")
found = False
for i in range(len(names)):
    if names[i] == target:
        print(f"Found {target} at index {i}")
        found = True
        break
if not found:
    print(f"{target} not found")` },
      { id: 'dict', name: 'Dictionary Counter', code: `word = "banana"
counts = {}
for ch in word:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1
print("Character counts:", counts)` },
      { id: 'func', name: 'Functions & Math', code: `def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Enter number: "))
print(f"{num}! = {factorial(num)}")` }
    ];
"""

html = re.sub(r'const\s+DEFAULT_CODE\s*=.*?(?=const\s+CATALOG_DATA)', py_code_presets + "\n", html, flags=re.DOTALL)

# Replace Catalog Data with Python 3 Catalog
py_catalog = """    const CATALOG_DATA = [
      {
        category: 'Comments', color: 'var(--color-comment)',
        items: [{ syntax: '# ...', insertCode: '# ', def: 'Single-line comment in Python.', example: '# Calculate total' }]
      },
      {
        category: 'Variables & Data', color: 'var(--color-var)',
        items: [
          { syntax: 'x = value', insertCode: 'x = 0', def: 'Assigns a value to a variable.', example: 'count = 10\\nname = "Alice"' },
          { syntax: 'x += 1', insertCode: 'x += 1', def: 'In-place increment/decrement (+=, -=, *=, /=).', example: 'total += price' }
        ]
      },
      {
        category: 'Input / Output', color: 'var(--color-io)',
        items: [
          { syntax: 'print(...)', insertCode: 'print()', def: 'Prints values to the console.', example: 'print(f"Total: {total}")' },
          { syntax: 'x = input(...)', insertCode: 'input("Enter: ")', def: 'Reads user input as a string (use int() or float() to cast).', example: 'age = int(input("Age: "))' }
        ]
      },
      {
        category: 'Conditionals', color: 'var(--color-sel)',
        items: [
          { syntax: 'if condition:', insertCode: 'if :\\n    ', def: 'Executes indented block if condition is True.', example: 'if score >= 50:\\n    print("Pass")' },
          { syntax: 'elif condition:', insertCode: 'elif :\\n    ', def: 'Alternative condition if prior conditions were False.', example: 'elif score >= 40:\\n    print("Review")' },
          { syntax: 'else:', insertCode: 'else:\\n    ', def: 'Fallback block when all prior conditions were False.', example: 'else:\\n    print("Fail")' }
        ]
      },
      {
        category: 'Loops', color: 'var(--color-iter)',
        items: [
          { syntax: 'for i in range(n):', insertCode: 'for i in range(1, 6):\\n    ', def: 'Iterates over a sequence of numbers.', example: 'for i in range(1, 6):\\n    print(i)' },
          { syntax: 'while condition:', insertCode: 'while :\\n    ', def: 'Repeats while condition is True.', example: 'while count > 0:\\n    count -= 1' },
          { syntax: 'break', insertCode: 'break', def: 'Exits the nearest enclosing loop immediately.', example: 'if found: break' }
        ]
      },
      {
        category: 'Lists & Dicts', color: 'var(--color-arr)',
        items: [
          { syntax: 'lst = [1, 2, 3]', insertCode: 'items = []', def: 'Creates a dynamic Python list.', example: 'scores = [85, 92, 78]' },
          { syntax: 'lst.append(x)', insertCode: '.append()', def: 'Adds an item to the end of a list.', example: 'scores.append(90)' },
          { syntax: 'd = {"k": "v"}', insertCode: 'data = {}', def: 'Creates a key-value dictionary.', example: 'user = {"id": 1, "name": "Ali"}' }
        ]
      },
      {
        category: 'Functions', color: 'var(--color-sub)',
        items: [
          { syntax: 'def name(params):', insertCode: 'def func():\\n    ', def: 'Defines a reusable Python function.', example: 'def add(a, b):\\n    return a + b' },
          { syntax: 'return value', insertCode: 'return ', def: 'Exits function and returns result.', example: 'return a + b' }
        ]
      },
      {
        category: 'Turtle Graphics', color: 'var(--color-gfx)',
        items: [
          { syntax: 'import turtle', insertCode: 'import turtle\\n', def: 'Enables Canvas graphics on the Output Screen.', example: 'import turtle' },
          { syntax: 'turtle.forward(dist)', insertCode: 'turtle.forward(80)', def: 'Moves turtle forward drawing a line.', example: 'turtle.forward(100)' },
          { syntax: 'turtle.right(deg)', insertCode: 'turtle.right(90)', def: 'Rotates turtle right by degrees.', example: 'turtle.right(90)' },
          { syntax: 'turtle.color(hex)', insertCode: 'turtle.color("#38bdf8")', def: 'Sets drawing pen color.', example: 'turtle.color("#10b981")' },
          { syntax: 'turtle.circle(radius)', insertCode: 'turtle.circle(40)', def: 'Draws a circle with the given radius.', example: 'turtle.circle(50)' }
        ]
      }
    ];
"""

html = re.sub(r'const\s+CATALOG_DATA\s*=.*?(?=const\s+DEFAULT_PALETTE_WIDTH)', py_catalog + "\n    ", html, flags=re.DOTALL)

# Replace Storage Keys to isolate from Pseudocode IDE
html = html.replace('nepal_pseudo_settings_v1', 'python_runner_settings_v1')
html = html.replace('nepal_pseudo_code_v1', 'python_runner_code_v1')

# Replace classifyLine for Python Block Badges
py_classify = """
    function classifyLine(rawLine) {
      const line = rawLine.trim();
      if (line.startsWith('#')) return { type: 'comment-block', kind: 'COMMENT', label: '#' };
      if (/^print\\b/i.test(line)) return { type: 'io-block', kind: 'PREFIX', label: 'PRINT' };
      if (/^([a-zA-Z_]\\w*)\\s*=\\s*(?:(?:int|float)\\(\\s*)?input\\b/i.test(line)) return { type: 'io-block', kind: 'ASSIGN', label: 'INPUT' };
      if (/^if\\b/i.test(line)) return { type: 'sel-block', kind: 'PREFIX', label: 'IF' };
      if (/^elif\\b/i.test(line)) return { type: 'sel-block', kind: 'PREFIX', label: 'ELIF' };
      if (/^else\\s*:/i.test(line)) return { type: 'sel-block', kind: 'KEYWORD', label: 'ELSE' };
      if (/^for\\b/i.test(line)) return { type: 'iter-block', kind: 'PREFIX', label: 'FOR' };
      if (/^while\\b/i.test(line)) return { type: 'iter-block', kind: 'PREFIX', label: 'WHILE' };
      if (/^(break|continue)$/i.test(line)) return { type: 'iter-block', kind: 'KEYWORD', label: line.toUpperCase() };
      if (/^def\\b/i.test(line)) return { type: 'sub-block', kind: 'PREFIX', label: 'DEF' };
      if (/^return\\b/i.test(line)) return { type: 'sub-block', kind: 'PREFIX', label: 'RETURN' };
      if (/^(import\\s+turtle|turtle\\.)/i.test(line)) return { type: 'sub-block', kind: 'PREFIX', label: 'TURTLE' };
      if (/\\.append\\(/i.test(line)) return { type: 'arr-block', kind: 'PREFIX', label: 'APPEND' };
      if (/^([a-zA-Z_]\\w*)\\s*(\\[.*?\\])?\\s*(\\+=|-=|\\*=|\\/=|%=|=)/i.test(line)) return { type: 'assign-block', kind: 'ASSIGN', label: '=' };
      return { type: 'var-block', kind: 'RAW', label: '' };
    }
"""

html = re.sub(r'function\s+classifyLine\s*\(.*?\)\s*\{.*?\n    \}', py_classify.strip(), html, count=1, flags=re.DOTALL)

# Inject Canvas Engine & Screen Resizer Logic
canvas_engine_js = """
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
    const btnClearScreen = document.getElementById('btnClearCanvas');
    if (btnClearScreen) btnClearScreen.addEventListener('click', resetScreen);
    const btnToggleGrid = document.getElementById('btnToggleGrid');
    if (btnToggleGrid) btnToggleGrid.addEventListener('click', () => { showGrid = !showGrid; btnToggleGrid.classList.toggle('active-toggle', showGrid); resetScreen(); });

    // Output Screen Pointer-Captured Resizer Dragging (mouse + touch)
    const scrResizer = document.getElementById('outputScreenResizer');
    if (scrResizer) {
      let isDragging = false;
      scrResizer.addEventListener('pointerdown', (e) => {
        isDragging = true;
        scrResizer.setPointerCapture(e.pointerId);
        document.body.classList.add('no-transition');
      });
      scrResizer.addEventListener('pointermove', (e) => {
        if (!isDragging) return;
        const ws = centerWorkspace.getBoundingClientRect();
        const distRight = ws.right - e.clientX;
        const pct = Math.max(20, Math.min(70, Math.round((distRight / ws.width) * 100)));
        document.documentElement.style.setProperty('--screen-w', `${pct}%`);
        document.documentElement.style.setProperty('--focus-col-w', `${pct}%`);
      });
      const stopDrag = (e) => {
        if (isDragging) {
          isDragging = false;
          try { scrResizer.releasePointerCapture(e.pointerId); } catch (_) {}
          document.body.classList.remove('no-transition');
        }
      };
      scrResizer.addEventListener('pointerup', stopDrag);
      scrResizer.addEventListener('pointercancel', stopDrag);
    }
"""

html = html.replace('// --- EXECUTION CORE ---', canvas_engine_js + '\n    // --- EXECUTION CORE ---', 1)

with open("python.html", "w", encoding="utf-8") as f:
    f.write(html)

sz = os.path.getsize("python.html")
print(f"2. python.html successfully built! ({sz} bytes)")
