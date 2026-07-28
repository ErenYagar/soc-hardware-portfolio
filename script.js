const root = document.documentElement;
const header = document.querySelector("[data-header]");
const langToggle = document.querySelector("[data-lang-toggle]");
const langLabel = document.querySelector("[data-lang-label]");
const menuToggle = document.querySelector("[data-menu-toggle]");
const mobileNav = document.querySelector("[data-mobile-nav]");

const copyNodes = [...document.querySelectorAll("[data-zh][data-en]")];
let language = localStorage.getItem("portfolio-language") || "zh";

function setLanguage(nextLanguage) {
  language = nextLanguage === "en" ? "en" : "zh";
  root.lang = language === "zh" ? "zh-Hant" : "en";
  copyNodes.forEach((node) => {
    node.textContent = node.dataset[language];
  });
  langLabel.textContent = language === "zh" ? "EN" : "中";
  langToggle.setAttribute(
    "aria-label",
    language === "zh" ? "Switch to English" : "切換為繁體中文",
  );
  localStorage.setItem("portfolio-language", language);
}

function closeMenu() {
  document.body.classList.remove("menu-open");
  mobileNav.classList.remove("is-open");
  menuToggle.setAttribute("aria-expanded", "false");
}

langToggle.addEventListener("click", () => setLanguage(language === "zh" ? "en" : "zh"));
menuToggle.addEventListener("click", () => {
  const opening = !mobileNav.classList.contains("is-open");
  mobileNav.classList.toggle("is-open", opening);
  document.body.classList.toggle("menu-open", opening);
  menuToggle.setAttribute("aria-expanded", String(opening));
});
mobileNav.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));

const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 },
);

document.querySelectorAll(".reveal").forEach((node) => revealObserver.observe(node));
window.addEventListener("scroll", () => header.classList.toggle("is-scrolled", window.scrollY > 24), { passive: true });

setLanguage(language);
