"use strict";

document.documentElement.classList.add("js");

// Mobile menu
const menuToggle = document.querySelector(".menu-toggle");
const siteNav = document.getElementById("site-nav");

function setMenu(open) {
  menuToggle.setAttribute("aria-expanded", String(open));
  siteNav.classList.toggle("open", open);
}

menuToggle.addEventListener("click", () => {
  setMenu(menuToggle.getAttribute("aria-expanded") !== "true");
});

siteNav.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenu(false);
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && siteNav.classList.contains("open")) {
    setMenu(false);
    menuToggle.focus();
  }
});

// Map stops <-> retreat cards
const mapStops = document.querySelectorAll(".map-stop");

function updateSelectedStop() {
  const hash = window.location.hash;
  for (const stop of mapStops) {
    const matches = stop.getAttribute("href") === hash || `#${stop.id}` === hash;
    if (matches) {
      stop.setAttribute("aria-current", "location");
    } else {
      stop.removeAttribute("aria-current");
    }
  }
}

for (const stop of mapStops) {
  stop.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const card = document.querySelector(stop.getAttribute("href"));
    card?.focus({ preventScroll: true });
  });
}

window.addEventListener("hashchange", updateSelectedStop);
updateSelectedStop();

// Enquiry form -> WhatsApp
const enquiryForm = document.getElementById("enquiry-form");

if (enquiryForm) {
  const WHATSAPP = "https://wa.me/919021561612?text=";
  const errorBox = document.getElementById("form-error");
  const stayKey = new URLSearchParams(window.location.search).get("stay");

  if (stayKey) {
    const option = enquiryForm.querySelector(`option[data-key="${CSS.escape(stayKey)}"]`);
    if (option) option.selected = true;
  }

  const today = new Date();
  const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  enquiryForm.checkin.min = localToday;
  enquiryForm.checkout.min = localToday;
  enquiryForm.checkin.addEventListener("change", () => {
    enquiryForm.checkout.min = enquiryForm.checkin.value || localToday;
  });

  const formatDate = (value) => {
    if (!value) return "";
    const [y, m, d] = value.split("-").map(Number);
    return new Date(y, m - 1, d).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" });
  };

  const showError = (message, field) => {
    errorBox.textContent = message;
    errorBox.hidden = false;
    if (field) {
      field.setAttribute("aria-invalid", "true");
      field.focus();
    }
  };

  enquiryForm.addEventListener("submit", (event) => {
    event.preventDefault();
    errorBox.hidden = true;
    enquiryForm.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));

    const f = enquiryForm.elements;
    const name = f.name.value.trim();
    const phone = f.phone.value.trim();

    if (!name) return showError("Please enter your name.", f.name);
    if (!/^[+0-9 ()-]{8,}$/.test(phone)) return showError("Please enter a valid phone or WhatsApp number.", f.phone);
    if (f.checkin.value && f.checkout.value && f.checkout.value <= f.checkin.value) {
      return showError("Check-out must be after check-in.", f.checkout);
    }

    const lines = [
      "Hello Vasundhara Retreat, I would like to enquire about a stay.",
      "",
      `Name: ${name}`,
      `Phone: ${phone}`,
      `Stay: ${f.stay.value}`,
    ];
    if (f.checkin.value || f.checkout.value) {
      lines.push(`Dates: ${formatDate(f.checkin.value) || "?"} to ${formatDate(f.checkout.value) || "?"}`);
    }
    lines.push(`Guests: ${f.adults.value || 0} adults, ${f.children.value || 0} children`);
    if (f.message.value.trim()) lines.push(`Message: ${f.message.value.trim()}`);

    window.location.href = WHATSAPP + encodeURIComponent(lines.join("\n"));
  });
}

// Generic WhatsApp forms (safari availability, free safari planning call)
document.querySelectorAll("form.wa-form").forEach((form) => {
  const WHATSAPP = "https://wa.me/919021561612?text=";
  const errorBox = form.querySelector(".form-error");
  const params = new URLSearchParams(window.location.search);
  const parkKey = params.get("park");
  if (parkKey && form.park) {
    const option = form.park.querySelector(`option[data-key="${CSS.escape(parkKey)}"]`);
    if (option) option.selected = true;
  }
  if (parkKey) {
    form.querySelectorAll('input[name="parks"]').forEach((box) => {
      if (box.value.toLowerCase().includes(parkKey.split("-")[0])) box.checked = true;
    });
  }

  const now = new Date();
  const localToday = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  form.querySelectorAll('input[type="date"]').forEach((input) => { input.min = localToday; });

  const formatDate = (value) => {
    const [y, m, d] = value.split("-").map(Number);
    return new Date(y, m - 1, d).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" });
  };

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    errorBox.hidden = true;
    form.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));

    for (const field of form.querySelectorAll("[required]")) {
      const value = field.value.trim();
      const bad = !value || (field.type === "tel" && !/^[+0-9 ()-]{8,}$/.test(value));
      if (bad) {
        const label = field.dataset.label || "this field";
        errorBox.textContent = field.type === "tel" ? "Please enter a valid phone or WhatsApp number." : `Please fill in ${label.toLowerCase()}.`;
        errorBox.hidden = false;
        field.setAttribute("aria-invalid", "true");
        field.focus();
        return;
      }
    }

    const lines = [form.dataset.intro, ""];
    form.querySelectorAll("[data-label]").forEach((field) => {
      let value = field.value.trim();
      if (!value) return;
      if (field.type === "date") value = formatDate(value);
      if (false) {
        const [y, m] = value.split("-").map(Number);
        value = new Date(y, m - 1, 1).toLocaleDateString("en-IN", { month: "long", year: "numeric" });
      }
      lines.push(`${field.dataset.label}: ${value}`);
    });
    const parks = [...form.querySelectorAll('input[name="parks"]:checked')].map((box) => box.value);
    if (parks.length) lines.push(`Parks: ${parks.join(", ")}`);

    window.location.href = WHATSAPP + encodeURIComponent(lines.join("\n"));
  });
});

// Conversion tracking hooks (GA4 / GTM read window.dataLayer if installed)
document.addEventListener("click", (event) => {
  const link = event.target.closest('a[href^="tel:"], a[href*="wa.me/"], a[href^="mailto:"]');
  if (!link) return;
  const href = link.getAttribute("href");
  const type = href.startsWith("tel:") ? "click_to_call" : href.startsWith("mailto:") ? "click_email" : "click_whatsapp";
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ event: type, page_path: window.location.pathname, link_text: link.textContent.trim().slice(0, 60) });
});
document.addEventListener("submit", (event) => {
  const form = event.target;
  if (!form.matches("#enquiry-form, form.wa-form")) return;
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ event: "enquiry_submit", form_id: form.id || form.querySelector("h2")?.textContent || "form", page_path: window.location.pathname });
}, true);
