/**
 * PriceWise – script.js
 * Features: Dark mode, loading animation, search autocomplete,
 *           auto-dismiss flash messages, smooth scroll.
 */

// ─── LOADING SCREEN ────────────────────────────────────────────────
(function injectLoader() {
  const loader = document.createElement("div");
  loader.id = "loader";
  loader.innerHTML = '<div class="loader-spinner"></div>';
  document.body.prepend(loader);

  window.addEventListener("load", () => {
    setTimeout(() => loader.classList.add("hidden"), 300);
  });
})();


// ─── DARK MODE TOGGLE ──────────────────────────────────────────────
(function initDarkMode() {
  const html    = document.documentElement;
  const toggle  = document.getElementById("darkToggle");
  const icon    = document.getElementById("darkIcon");

  const saved = localStorage.getItem("theme") || "light";
  html.setAttribute("data-theme", saved);
  updateIcon(saved);

  if (toggle) {
    toggle.addEventListener("click", () => {
      const current = html.getAttribute("data-theme");
      const next    = current === "dark" ? "light" : "dark";
      html.setAttribute("data-theme", next);
      localStorage.setItem("theme", next);
      updateIcon(next);
    });
  }

  function updateIcon(theme) {
    if (!icon) return;
    icon.className = theme === "dark"
      ? "bi bi-sun-fill"
      : "bi bi-moon-stars-fill";
  }
})();


// ─── AUTO-DISMISS FLASH MESSAGES ──────────────────────────────────
document.addEventListener("DOMContentLoaded", () => {
  setTimeout(() => {
    document.querySelectorAll(".flash-container .alert").forEach(el => {
      el.classList.remove("show");
      setTimeout(() => el.remove(), 400);
    });
  }, 4000);
});


// ─── SEARCH AUTOCOMPLETE ───────────────────────────────────────────
(function initAutocomplete() {
  const input = document.getElementById("heroSearch");
  const list  = document.getElementById("autocomplete");
  if (!input || !list) return;

  let timer;

  input.addEventListener("input", () => {
    clearTimeout(timer);
    const q = input.value.trim();
    if (q.length < 2) {
      list.innerHTML = "";
      list.classList.remove("show");
      return;
    }
    timer = setTimeout(() => fetchSuggestions(q), 250);
  });

  // Hide on outside click
  document.addEventListener("click", e => {
    if (!input.contains(e.target) && !list.contains(e.target)) {
      list.classList.remove("show");
    }
  });

  async function fetchSuggestions(q) {
    try {
      const res  = await fetch(`/suggestions?q=${encodeURIComponent(q)}`);
      const data = await res.json();

      if (!data.length) {
        list.innerHTML = "";
        list.classList.remove("show");
        return;
      }

      list.innerHTML = data.map(p =>
        `<li onclick="goToProduct(${p.id})">
           <i class="bi bi-search text-muted"></i>
           <span>${highlight(p.name, q)}</span>
           <span class="ms-auto cat-tag" style="font-size:0.7rem">${p.category}</span>
         </li>`
      ).join("");
      list.classList.add("show");
    } catch (_) { /* silent fail */ }
  }

  function highlight(text, q) {
    const re = new RegExp(`(${q})`, "gi");
    return text.replace(re, '<mark>$1</mark>');
  }
})();

// Navigate to product detail
function goToProduct(id) {
  window.location.href = `/product/${id}`;
}


// ─── NAVBAR SCROLL EFFECT ──────────────────────────────────────────
(function navScroll() {
  const nav = document.getElementById("mainNav");
  if (!nav) return;
  window.addEventListener("scroll", () => {
    nav.style.boxShadow = window.scrollY > 30
      ? "0 4px 30px rgba(0,0,0,0.12)"
      : "";
  }, { passive: true });
})();


// ─── SMOOTH SCROLL (anchor links) ─────────────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener("click", e => {
    const target = document.querySelector(link.getAttribute("href"));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });
});


// ─── ANIMATE CARDS ON SCROLL (IntersectionObserver) ───────────────
(function animateCards() {
  if (!("IntersectionObserver" in window)) return;

  const cards = document.querySelectorAll(".product-card, .how-step, .feature-tile, .compare-card");
  cards.forEach((el, i) => {
    el.style.opacity  = "0";
    el.style.transform = "translateY(24px)";
    el.style.transition = `opacity 0.4s ease ${i * 0.06}s, transform 0.4s ease ${i * 0.06}s`;
  });

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity   = "1";
        entry.target.style.transform = "translateY(0)";
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  cards.forEach(el => observer.observe(el));
})();
