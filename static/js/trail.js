// A linha que atravessa a página: nome, viagens, trajetória e contato.
//
// 1. build() mede onde estão os pontos e monta um único caminho em SVG.
// 2. A rolagem define até onde a linha deve ir (target).
// 3. frame() aproxima o traço (current) desse alvo, um quadro por vez.
//
// O traço verde é dividido em trechos, um entre cada par de pontos. Assim o
// navegador só redesenha o trecho em movimento, e não a página inteira.
(() => {
  const main = document.querySelector("main");
  const name = document.querySelector(".hero h1");
  const trips = [...document.querySelectorAll(".route li")];
  const jobs = [...document.querySelectorAll(".timeline > li")];
  const contact = document.querySelector("#contact h2");
  if (!name || !contact || !trips.length || !jobs.length) return;

  const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const RADIUS = 14;

  const create = (tag, className) => {
    const element = document.createElementNS("http://www.w3.org/2000/svg", tag);
    element.setAttribute("class", className);
    return element;
  };
  const svg = create("svg", "trail");
  svg.setAttribute("aria-hidden", "true");
  const base = create("path", "trail-base");
  const drawn = create("g", "trail-drawn");
  const start = create("circle", "trail-end lit");
  const end = create("circle", "trail-end");
  start.setAttribute("r", 8);
  end.setAttribute("r", 8);
  svg.append(base, drawn, start, end);
  main.prepend(svg);
  document.documentElement.classList.add("has-trail");

  let marks = []; // cada vértice: altura na página, comprimento até ele, elemento a acender
  let pieces = []; // cada trecho verde: elemento, onde começa, comprimento, quanto falta
  let mainTop = 0;
  let scrollable = 0;
  let total = 0;
  let tripsEnd = 0;
  let current = 0;
  let target = 0;
  let lastTime = 0;
  let running = false;

  // Posição dentro de <main>. Usa offsetTop, que ignora as animações em curso.
  function place(element) {
    let x = 0;
    let y = 0;
    for (let e = element; e && e !== main; e = e.offsetParent) {
      x += e.offsetLeft;
      y += e.offsetTop;
    }
    return { x, y };
  }

  function center(item) {
    const dot = item.querySelector(".dot");
    const { x, y } = place(dot);
    return { x: x + dot.offsetWidth / 2, y: y + dot.offsetHeight / 2, lights: item };
  }

  // Lista de pontos pelos quais a linha passa, sempre na horizontal ou na vertical.
  function route() {
    // A linha desce na margem, à esquerda do texto.
    const margin = parseFloat(getComputedStyle(name.closest(".hero")).paddingLeft);
    const left = margin - Math.min(28, margin / 2);
    const top = (id) => place(document.getElementById(id)).y;

    const firstLine = parseFloat(getComputedStyle(name).lineHeight);
    const stops = trips.map(center);
    const [first, last] = [stops[0], stops.at(-1)];
    const points = [{ x: left, y: place(name).y + firstLine / 2 }];

    const leave = top("projects") - 44; // antes da borda picotada do topo
    points.push({ x: left, y: first.y - 24 }, { x: first.x, y: first.y - 24 }, ...stops);
    points.push({ x: last.x, y: leave }, { x: left, y: leave });

    const items = jobs.filter((item) => item.offsetParent).map(center);
    if (items.length) {
      const entry = items[0].y - 28;
      const exit = top("achievements");
      points.push({ x: left, y: entry }, { x: items[0].x, y: entry }, ...items);
      points.push({ x: items[0].x, y: exit }, { x: left, y: exit });
    }

    const contactLine = parseFloat(getComputedStyle(contact).lineHeight);
    points.push({ x: left, y: place(contact).y + contactLine / 2, lights: end });
    return points;
  }

  // Transforma os pontos em um caminho com cantos arredondados e mede tudo.
  function trace(points) {
    const direction = (a, b) => ({ x: Math.sign(b.x - a.x), y: Math.sign(b.y - a.y) });
    const distance = (a, b) => Math.abs(b.x - a.x) + Math.abs(b.y - a.y);

    let pen = points[0];
    let length = 0;
    let whole = `M${pen.x} ${pen.y}`;
    marks = [{ y: pen.y, length: 0 }];
    pieces = [];

    points.slice(1).forEach((point, index) => {
      const previous = points[index];
      const next = points[index + 2];
      const into = direction(previous, point);
      const out = next && direction(point, next);
      const from = pen;
      const startsAt = length;
      let d;

      if (out && (into.x !== out.x || into.y !== out.y)) {
        const r = Math.min(RADIUS, distance(previous, point) / 2, distance(point, next) / 2);
        const before = { x: point.x - into.x * r, y: point.y - into.y * r };
        const after = { x: point.x + out.x * r, y: point.y + out.y * r };
        const clockwise = into.x * out.y - into.y * out.x > 0 ? 1 : 0;
        d = `L${before.x} ${before.y}A${r} ${r} 0 0 ${clockwise} ${after.x} ${after.y}`;
        length += distance(pen, before) + (Math.PI * r) / 2;
        pen = after;
      } else {
        d = `L${point.x} ${point.y}`;
        length += distance(pen, point);
        pen = point;
      }
      whole += d;
      marks.push({ y: point.y, length, lights: point.lights });

      const path = create("path", "");
      const size = length - startsAt;
      path.setAttribute("d", `M${from.x} ${from.y}${d}`);
      path.style.strokeDasharray = `${size} ${size}`;
      pieces.push({ path, startsAt, size, missing: null });
    });

    total = length;
    base.setAttribute("d", whole);
    drawn.replaceChildren(...pieces.map((piece) => piece.path));
  }

  // Até onde a linha deve ir: ela acompanha uma altura da tela que desce de
  // 80% (no topo da página) até 100% (no fim), para sempre chegar ao contato.
  function updateTarget() {
    if (calm) {
      target = total;
      return;
    }
    const progress = scrollable > 0 ? Math.min(window.scrollY / scrollable, 1) : 1;
    const eye = window.scrollY - mainTop + window.innerHeight * (0.8 + 0.2 * progress);

    const index = marks.findLastIndex((mark) => mark.y <= eye);
    if (index < 0) {
      target = 0;
    } else if (index === marks.length - 1) {
      target = total;
    } else {
      const [from, to] = [marks[index], marks[index + 1]];
      target = from.length + ((eye - from.y) / (to.y - from.y)) * (to.length - from.length);
    }
  }

  function paint() {
    for (const piece of pieces) {
      const missing = Math.min(Math.max(piece.size - (current - piece.startsAt), 0), piece.size);
      if (missing === piece.missing) continue;
      piece.missing = missing;
      piece.path.style.strokeDashoffset = missing;
    }
    for (const mark of marks) {
      mark.lights?.classList.toggle("lit", current >= mark.length - 2);
    }
  }

  function frame(time) {
    const seconds = Math.min(time - lastTime, 50) / 1000;
    lastTime = time;
    // Mais devagar entre as viagens, para dar tempo de ver; depois, junto da rolagem.
    const speed = current < tripsEnd ? 1.8 : 6;
    current += (target - current) * (1 - Math.exp(-speed * seconds));
    if (Math.abs(target - current) < 0.5) current = target;
    paint();

    running = current !== target;
    if (running) requestAnimationFrame(frame);
  }

  function wake() {
    updateTarget();
    if (calm) {
      current = target;
      paint();
    } else if (!running && current !== target) {
      running = true;
      lastTime = performance.now();
      requestAnimationFrame(frame);
    }
  }

  function build() {
    const points = route();
    trace(points);
    // Medidas guardadas aqui para não recalcular o layout a cada rolagem.
    mainTop = main.getBoundingClientRect().top + window.scrollY;
    scrollable = document.documentElement.scrollHeight - window.innerHeight;
    tripsEnd = marks.findLast((mark) => trips.includes(mark.lights)).length;
    for (const [circle, point] of [[start, points[0]], [end, points.at(-1)]]) {
      circle.setAttribute("cx", point.x);
      circle.setAttribute("cy", point.y);
    }
    current = Math.min(current, total);
    paint();
    wake();
  }

  // Refaz o caminho quando algo muda de tamanho: janela, filtro, foto que carregou.
  new ResizeObserver(build).observe(main);
  document.fonts?.ready.then(build);
  window.addEventListener("resize", build);
  window.addEventListener("scroll", wake, { passive: true });
})();
