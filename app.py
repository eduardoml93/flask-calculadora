from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Calculadora</title>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet"/>
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --bg:        #EFEFEA;
      --calc-bg:   #F7F7F2;
      --display-bg:#1C1C1E;
      --btn:       #E2E2DA;
      --btn-hover: #D4D4CC;
      --btn-press: #C8C8C0;
      --op:        #FF6B00;
      --op-hover:  #E55F00;
      --eq:        #0066FF;
      --eq-hover:  #0055DD;
      --text:      #1C1C1E;
      --text-light:#F7F7F2;
      --muted:     #888884;
      --shadow:    rgba(0,0,0,0.12);
    }

    body {
      background: var(--bg);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      font-family: 'DM Sans', sans-serif;
    }

    .label {
      font-size: 0.7rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--muted);
      margin-bottom: 1.4rem;
      font-family: 'DM Mono', monospace;
    }

    /* ── CALCULADORA ── */
    .calc {
      background: var(--calc-bg);
      border-radius: 24px;
      box-shadow:
        0 2px 4px var(--shadow),
        0 8px 24px var(--shadow),
        0 32px 64px rgba(0,0,0,0.08);
      overflow: hidden;
      width: 320px;
    }

    /* ── DISPLAY ── */
    .display {
      background: var(--display-bg);
      padding: 1.6rem 1.6rem 1.2rem;
      min-height: 120px;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      align-items: flex-end;
      gap: 0.3rem;
    }

    .history {
      font-family: 'DM Mono', monospace;
      font-size: 0.85rem;
      color: var(--muted);
      min-height: 1.2em;
      word-break: break-all;
      text-align: right;
      transition: opacity 0.15s;
    }

    .result {
      font-family: 'DM Mono', monospace;
      font-size: 2.6rem;
      font-weight: 300;
      color: var(--text-light);
      word-break: break-all;
      text-align: right;
      line-height: 1.1;
      transition: font-size 0.1s;
    }

    .result.small  { font-size: 1.8rem; }
    .result.xsmall { font-size: 1.3rem; }

    /* ── BOTÕES ── */
    .buttons {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1px;
      background: #DEDED8;
      border-top: 1px solid #DEDED8;
    }

    button {
      background: var(--btn);
      border: none;
      padding: 0;
      height: 72px;
      font-family: 'DM Sans', sans-serif;
      font-size: 1.1rem;
      font-weight: 500;
      color: var(--text);
      cursor: pointer;
      transition: background 0.08s, transform 0.06s;
      outline: none;
      -webkit-tap-highlight-color: transparent;
    }

    button:hover  { background: var(--btn-hover); }
    button:active { background: var(--btn-press); transform: scale(0.96); }

    button:focus-visible {
      outline: 2px solid var(--eq);
      outline-offset: -2px;
    }

    /* variantes */
    button.op {
      background: #FFE8D6;
      color: var(--op);
      font-size: 1.3rem;
    }
    button.op:hover  { background: #FFD9BF; }
    button.op:active { background: #FFC9A8; }

    button.eq {
      background: var(--eq);
      color: #fff;
      font-size: 1.3rem;
    }
    button.eq:hover  { background: var(--eq-hover); }
    button.eq:active { background: #0044BB; }

    button.fn {
      background: #E8E8E0;
      color: var(--muted);
      font-size: 0.95rem;
      font-weight: 400;
    }
    button.fn:hover  { background: #DCDCD4; }

    button.zero { grid-column: span 2; }

    /* ── FOOTER ── */
    .footer {
      margin-top: 1.6rem;
      font-size: 0.68rem;
      color: #BBBBB5;
      font-family: 'DM Mono', monospace;
      letter-spacing: 0.1em;
    }

    @media (prefers-reduced-motion: reduce) {
      button { transition: none; }
    }
  </style>
</head>
<body>

<p class="label">Calculadora</p>

<div class="calc">
  <div class="display">
    <div class="history" id="history"></div>
    <div class="result"  id="result">0</div>
  </div>

  <div class="buttons">
    <!-- linha 1 -->
    <button class="fn" data-action="clear">C</button>
    <button class="fn" data-action="sign">+/−</button>
    <button class="fn" data-action="percent">%</button>
    <button class="op" data-action="op" data-value="÷">÷</button>
    <!-- linha 2 -->
    <button data-action="digit" data-value="7">7</button>
    <button data-action="digit" data-value="8">8</button>
    <button data-action="digit" data-value="9">9</button>
    <button class="op" data-action="op" data-value="×">×</button>
    <!-- linha 3 -->
    <button data-action="digit" data-value="4">4</button>
    <button data-action="digit" data-value="5">5</button>
    <button data-action="digit" data-value="6">6</button>
    <button class="op" data-action="op" data-value="−">−</button>
    <!-- linha 4 -->
    <button data-action="digit" data-value="1">1</button>
    <button data-action="digit" data-value="2">2</button>
    <button data-action="digit" data-value="3">3</button>
    <button class="op" data-action="op" data-value="+">+</button>
    <!-- linha 5 -->
    <button class="zero" data-action="digit" data-value="0">0</button>
    <button data-action="dot">.</button>
    <button class="eq"   data-action="equals">=</button>
  </div>
</div>

<p class="footer">flask · python</p>

<script>
  let current  = '0';
  let previous = '';
  let operator = '';
  let fresh    = false; // próximo dígito começa nova entrada

  const resultEl  = document.getElementById('result');
  const historyEl = document.getElementById('history');

  function setDisplay(val) {
    current = String(val);
    const len = current.length;
    resultEl.className = 'result' + (len > 12 ? ' xsmall' : len > 9 ? ' small' : '');
    resultEl.textContent = current;
  }

  function setHistory(val) {
    historyEl.textContent = val;
  }

  function handleDigit(d) {
    if (fresh) { current = d; fresh = false; }
    else current = current === '0' ? d : current + d;
    setDisplay(current);
  }

  function handleDot() {
    if (fresh) { current = '0'; fresh = false; }
    if (!current.includes('.')) current += '.';
    setDisplay(current);
  }

  function handleOp(op) {
    if (operator && !fresh) calculate(false);
    previous = current;
    operator = op;
    fresh    = true;
    setHistory(previous + ' ' + op);
  }

  function calculate(final = true) {
    if (!operator || !previous) return;
    const a = parseFloat(previous);
    const b = parseFloat(current);
    let res;
    if (operator === '+') res = a + b;
    else if (operator === '−') res = a - b;
    else if (operator === '×') res = a * b;
    else if (operator === '÷') res = b !== 0 ? a / b : 'Erro';

    if (typeof res === 'number') {
      // evita floating point grotesco
      res = parseFloat(res.toPrecision(12));
    }

    if (final) {
      setHistory(previous + ' ' + operator + ' ' + current + ' =');
      operator = '';
      previous = '';
    }
    setDisplay(res);
    fresh = true;
  }

  function handleClear() {
    current = '0'; previous = ''; operator = ''; fresh = false;
    setDisplay('0'); setHistory('');
  }

  function handleSign() {
    setDisplay(parseFloat(current) * -1);
  }

  function handlePercent() {
    setDisplay(parseFloat(current) / 100);
  }

  // delegação de eventos
  document.querySelector('.buttons').addEventListener('click', e => {
    const btn = e.target.closest('button');
    if (!btn) return;
    const action = btn.dataset.action;
    const value  = btn.dataset.value;

    if (action === 'digit')   handleDigit(value);
    else if (action === 'dot')     handleDot();
    else if (action === 'op')      handleOp(value);
    else if (action === 'equals')  calculate(true);
    else if (action === 'clear')   handleClear();
    else if (action === 'sign')    handleSign();
    else if (action === 'percent') handlePercent();
  });

  // teclado
  document.addEventListener('keydown', e => {
    if ('0123456789'.includes(e.key)) handleDigit(e.key);
    else if (e.key === '.')  handleDot();
    else if (e.key === '+')  handleOp('+');
    else if (e.key === '-')  handleOp('−');
    else if (e.key === '*')  handleOp('×');
    else if (e.key === '/')  { e.preventDefault(); handleOp('÷'); }
    else if (e.key === 'Enter' || e.key === '=') calculate(true);
    else if (e.key === 'Backspace') {
      if (current.length > 1) setDisplay(current.slice(0, -1));
      else setDisplay('0');
    }
    else if (e.key === 'Escape') handleClear();
  });
</script>
</body>
</html>"""

@app.route("/")
def index():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)
