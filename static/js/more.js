// Trajetória resumida: começa só com os destaques, e o botão abre o resto.
// Quem esconde é o JavaScript. Sem ele, a lista completa continua na página.
const more = document.querySelector(".more");

if (more) {
  const list = document.querySelector(".timeline");
  list.classList.add("collapsed");
  more.hidden = false;

  more.addEventListener("click", () => {
    const open = !list.classList.toggle("collapsed");
    more.setAttribute("aria-expanded", String(open));
    more.textContent = open ? more.dataset.less : more.dataset.more;
  });
}
