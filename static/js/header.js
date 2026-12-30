// Topo da página: some ao descer, volta ao subir, e abre o menu no celular.
(() => {
  const header = document.querySelector(".topbar");
  const button = header.querySelector(".menu-button");
  const links = header.querySelector(".sections");
  let lastY = window.scrollY;

  function setMenu(open) {
    button.setAttribute("aria-expanded", String(open));
  }
  const isOpen = () => button.getAttribute("aria-expanded") === "true";

  button.hidden = false;
  button.addEventListener("click", () => setMenu(!isOpen()));
  links.addEventListener("click", (event) => {
    if (event.target.closest("a")) setMenu(false);
  });
  document.addEventListener("click", (event) => {
    if (!header.contains(event.target)) setMenu(false);
  });
  header.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !isOpen()) return;
    setMenu(false);
    button.focus();
  });

  // Quem navega pelo teclado precisa ver o link em que está.
  header.addEventListener("focusin", () => header.classList.remove("away"));

  function onScroll() {
    const y = Math.max(window.scrollY, 0);
    header.classList.toggle("floating", y > 0);
    // Ignora tremidas de poucos pixels.
    if (Math.abs(y - lastY) < 6) return;
    const goingDown = y > lastY;
    lastY = y;
    const inUse = isOpen() || header.querySelector(":focus-visible");
    header.classList.toggle("away", goingDown && !inUse && y > header.offsetHeight);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
})();
