const PIECES = {
  "samoa-warriors": "Samoa Warriors Tee",
  "cook-islands": "Cook Islands Tee",
  tonga: "Tonga Tee",
  maori: "Maori Tee",
  niue: "Niue Tee",
  "custom-name": "Custom Name Tee",
  "samoa-women": "Samoa Women's Design",
  other: "Something else",
};

const header = document.querySelector(".site-header");
const toggle = document.querySelector(".nav-toggle");
const panel = document.querySelector(".nav-panel");

function setMenu(open) {
  if (!header || !toggle || !panel) return;
  header.classList.toggle("is-open", open);
  toggle.setAttribute("aria-expanded", open ? "true" : "false");
  toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  panel.hidden = !open;
  document.body.classList.toggle("menu-open", open);
}

if (toggle && panel) {
  toggle.addEventListener("click", () => {
    setMenu(toggle.getAttribute("aria-expanded") !== "true");
  });
  panel.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setMenu(false));
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") setMenu(false);
  });
}

if (header) {
  const onScroll = () => {
    header.classList.toggle("is-scrolled", window.scrollY > 8);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
}

const form = document.querySelector("form[name='contact']");
if (form) {
  const note = document.querySelector("[data-piece-note]");
  const select = form.querySelector("[name='piece']");
  const params = new URLSearchParams(window.location.search);
  const slug = params.get("piece");
  if (select && slug && PIECES[slug]) {
    select.value = slug;
    if (note) {
      note.hidden = false;
      note.textContent = `Asking about: ${PIECES[slug]}`;
    }
  }

  const fields = {
    name: form.querySelector("[name='name']"),
    email: form.querySelector("[name='email']"),
    message: form.querySelector("[name='message']"),
  };

  const showError = (input, message) => {
    if (!input) return !message;
    const slot = form.querySelector(`[data-error='${input.name}']`);
    input.setAttribute("aria-invalid", message ? "true" : "false");
    if (slot) slot.textContent = message;
    return !message;
  };

  const validate = () => {
    const nameOk = showError(
      fields.name,
      fields.name.value.trim() ? "" : "We need a name."
    );
    const email = fields.email.value.trim();
    const emailOk = showError(
      fields.email,
      /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)
        ? ""
        : "That email doesn't look right."
    );
    const messageOk = showError(
      fields.message,
      fields.message.value.trim() ? "" : "Tell us what you're after."
    );
    return nameOk && emailOk && messageOk;
  };

  [fields.name, fields.email, fields.message].forEach((input) => {
    if (!input) return;
    input.addEventListener("input", () => {
      if (input.getAttribute("aria-invalid") === "true") validate();
    });
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!validate()) return;
    const status = form.querySelector("[data-form-status]");
    if (status) {
      status.hidden = false;
      status.textContent =
        "Thanks. For now, call or email us with the same details and we'll reply.";
    }
  });
}
