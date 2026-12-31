/*
 * MWE Tribe JavaScript
 * Handles only the mobile navigation menu toggle (no extra libraries).
 */

document.addEventListener("DOMContentLoaded", () => {
  const menuButton = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#site-nav");

  if (!menuButton || !nav) {
    return;
  }

  function setMenuOpen(isOpen) {
    nav.classList.toggle("is-open", isOpen);
    menuButton.setAttribute("aria-expanded", String(isOpen));
    menuButton.setAttribute(
      "aria-label",
      isOpen ? "Close navigation menu" : "Open navigation menu"
    );
  }

  // Toggle mobile menu when hamburger button is clicked
  menuButton.addEventListener("click", () => {
    const isCurrentlyOpen = menuButton.getAttribute("aria-expanded") === "true";
    setMenuOpen(!isCurrentlyOpen);
  });

  // Close the menu after choosing any link inside the nav
  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      setMenuOpen(false);
    });
  });

  // Close the menu when pressing Escape
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && nav.classList.contains("is-open")) {
      setMenuOpen(false);
      menuButton.focus();
    }
  });

  // Reset mobile menu state when resizing up to desktop width (matches CSS 960px)
  const desktopMedia = window.matchMedia("(min-width: 960px)");
  desktopMedia.addEventListener("change", (event) => {
    if (event.matches) {
      setMenuOpen(false);
    }
  });
});
