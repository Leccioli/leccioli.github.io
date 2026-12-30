// Entrada dos blocos, só em telas largas: no celular ela atrapalha a leitura.
// O conteúdo já nasce visível no HTML: este arquivo só
// esconde o que está abaixo da tela e mostra, uma vez, quando chega a hora.
const calm = window.matchMedia("(prefers-reduced-motion: reduce), (max-width: 44.99rem)").matches;

if (!calm && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.replace("waiting", "in");
        observer.unobserve(entry.target);
      }
    },
    { rootMargin: "0px 0px -8% 0px" },
  );

  for (const block of document.querySelectorAll(".reveal")) {
    if (block.getBoundingClientRect().top < window.innerHeight) continue;
    block.classList.add("waiting");
    observer.observe(block);
  }
}
