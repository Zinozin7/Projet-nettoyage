/* ===========================================================
   Balayo Débarras — interactions du site
   =========================================================== */

/* Fourchettes de prix affichées par l'estimateur.
   À COMPLÉTER : remplacer null par le texte voulu, par exemple "à partir de 90 €".
   Tant qu'une valeur vaut null, l'estimateur affiche « Sur devis ». */
var PRIX = {
  "objet":    { prix: "dès 35 € / m³", desc: "Un canapé, un frigo, un matelas, quelques meubles…" },
  "cave":     { prix: "à partir de 200 €", desc: "Cave, box, garage ou grenier à vider." },
  "studio":   { prix: "à partir de 260 €", desc: "Studio ou T2 meublé à vider entièrement." },
  "t3":       { prix: "à partir de 540 €", desc: "Appartement T3 / T4, avec cave éventuelle." },
  "maison":   { prix: "à partir de 840 €", desc: "Maison ou pavillon, dépendances comprises." },
  "pro":      { prix: "à partir de 380 €", desc: "Bureaux, commerce, réserve ou entrepôt." }
};

(function () {
  /* En-tête : bordure au défilement + boutons flottants */
  var header = document.querySelector(".site-header");
  var floating = document.querySelector(".floating");
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle("scrolled", y > 10);
    if (floating) floating.classList.toggle("visible", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var menu = document.querySelector(".mobile-menu");
  document.querySelectorAll("[data-menu-open]").forEach(function (b) {
    b.addEventListener("click", function () { menu.classList.add("open"); });
  });
  document.querySelectorAll("[data-menu-close], .mobile-menu a").forEach(function (b) {
    b.addEventListener("click", function () { menu.classList.remove("open"); });
  });

  /* Prestations : bascule Particuliers / Professionnels */
  document.querySelectorAll(".audience-switch button").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".audience-switch button").forEach(function (b) {
        b.classList.toggle("active", b === btn);
        b.setAttribute("aria-selected", b === btn);
      });
      document.querySelectorAll("[data-audience]").forEach(function (list) {
        list.hidden = list.getAttribute("data-audience") !== btn.getAttribute("data-target");
      });
    });
  });

  /* Avant / après : curseur */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var input = ba.querySelector("input");
    function set() { ba.style.setProperty("--pos", input.value + "%"); }
    input.addEventListener("input", set);
    set();
  });

  /* Estimateur de prix */
  var chips = document.querySelectorAll(".chips button");
  var val = document.querySelector(".estimate .val");
  var desc = document.querySelector(".estimate .desc");
  function pick(btn) {
    chips.forEach(function (c) { c.classList.toggle("active", c === btn); });
    var d = PRIX[btn.getAttribute("data-key")];
    val.textContent = d.prix ? d.prix : "Sur devis";
    desc.textContent = d.desc;
  }
  chips.forEach(function (c) { c.addEventListener("click", function () { pick(c); }); });
  if (chips.length) pick(document.querySelector(".chips button.active") || chips[0]);

  /* Formulaire : afficher le nombre de photos choisies */
  var file = document.querySelector("#photos");
  if (file) {
    file.addEventListener("change", function () {
      var n = file.files.length;
      document.querySelector(".upload small").textContent =
        n ? n + " photo" + (n > 1 ? "s" : "") + " sélectionnée" + (n > 1 ? "s" : "") : "JPG ou PNG, plusieurs photos possibles";
    });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
