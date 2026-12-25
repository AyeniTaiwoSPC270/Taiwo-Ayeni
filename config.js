/* Taiwo: change these once and every page picks them up. */
window.SITE = {
  whatsapp: "2348029061967",   // your number with country code and no plus sign, for example 2348012345678
  github: "https://github.com/AyeniTaiwoSPC270"
};
/* Any element with data-wa="message" becomes a WhatsApp button. */
window.wa = (el, text) => {
  /* The demo businesses are invented, so their buttons never message a real number. */
  const demo = location.pathname.includes("/demos/"), n = demo ? "" : window.SITE.whatsapp;
  if (n) { el.href = "https://wa.me/" + n + "?text=" + encodeURIComponent(text); el.target = "_blank"; el.rel = "noopener"; return; }
  el.href = "#contact";
  el.onclick = e => { e.preventDefault(); say(demo ? "This is a demo. On a real site, this opens WhatsApp with: “" + text + "”" : "WhatsApp is being set up. Please check back soon."); };
};
window.say = msg => {
  let t = document.getElementById("say");
  if (!t) { t = document.createElement("div"); t.id = "say"; t.setAttribute("role", "status");
    t.style.cssText = "position:fixed;left:16px;right:16px;bottom:16px;max-width:520px;margin:auto;padding:14px 18px;background:#17110e;color:#fff;font:500 15px/1.45 system-ui,sans-serif;border-radius:12px;z-index:999;box-shadow:0 10px 30px rgb(0 0 0/.3)";
    document.body.append(t); }
  t.textContent = msg; t.hidden = false; clearTimeout(t._); t._ = setTimeout(() => t.hidden = true, 6000);
};
document.addEventListener("DOMContentLoaded", () => document.querySelectorAll("[data-wa]").forEach(a => wa(a, a.dataset.wa)));
