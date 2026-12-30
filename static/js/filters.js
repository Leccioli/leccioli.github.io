// Filtro da linha do tempo. Sem JavaScript, a lista completa continua visível.
const filters = document.querySelector(".filters");

if (filters) {
  const buttons = filters.querySelectorAll("button");
  const items = document.querySelectorAll(".timeline > li");
  filters.hidden = false;

  filters.addEventListener("click", (event) => {
    const clicked = event.target.closest("button");
    if (!clicked) return;

    const chosen = clicked.dataset.filter;
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button === clicked));
    }
    for (const item of items) {
      item.hidden = chosen !== "all" && item.dataset.category !== chosen;
    }
  });
}
