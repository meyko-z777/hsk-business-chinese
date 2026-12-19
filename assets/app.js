// Audio buttons, "play whole dialogue", and the hide / slow toggles (remembered between visits).
(function () {
  const player = new Audio();
  const root = document.querySelector('link[href$="assets/style.css"]').getAttribute("href").replace("assets/style.css", "");
  let queue = [], current = null;

  function rate() { return document.body.classList.contains("slow") ? 0.7 : 1; }
  function clearMarks() {
    document.querySelectorAll(".playing").forEach(b => b.classList.remove("playing"));
    document.querySelectorAll(".sent.current").forEach(s => s.classList.remove("current"));
  }
  function play(btn) {
    const src = btn.dataset.src;
    if (!src) return;
    clearMarks();
    current = btn;
    btn.classList.add("playing");
    const sent = btn.closest(".sent"); if (sent) sent.classList.add("current");
    player.src = root + src;
    player.playbackRate = rate();
    player.play().catch(() => { btn.classList.remove("playing"); });
  }
  player.addEventListener("ended", () => {
    clearMarks();
    if (queue.length) setTimeout(() => play(queue.shift()), 450);
  });

  document.addEventListener("click", e => {
    const b = e.target.closest("button.play");
    if (b) { queue = []; play(b); return; }
    const all = e.target.closest("button.playall");
    if (all) {
      const box = all.nextElementSibling;
      queue = [...box.querySelectorAll(".sent .btns .play:not(.en)")];
      if (queue.length) play(queue.shift());
      return;
    }
    const t = e.target.closest("[data-toggle]");
    if (t) {
      const cls = t.dataset.toggle;
      document.body.classList.toggle(cls);
      t.classList.toggle("on", document.body.classList.contains(cls));
      try { localStorage.setItem("bc-" + cls, document.body.classList.contains(cls) ? "1" : ""); } catch (_) {}
    }
  });

  // Everyday Chinese: "I practised today" ticks, remembered on this device.
  const isDone = d => { try { return localStorage.getItem("bc-done-" + d) === "1"; } catch (_) { return false; } };
  document.querySelectorAll("button.done").forEach(b => {
    const paint = () => { b.classList.toggle("on", isDone(b.dataset.day)); b.textContent = isDone(b.dataset.day) ? "✓ Done! See you tomorrow 明天见" : "✓ I practised today"; };
    paint();
    b.addEventListener("click", () => { try { localStorage.setItem("bc-done-" + b.dataset.day, isDone(b.dataset.day) ? "" : "1"); } catch (_) {} paint(); });
  });
  const tiles = document.querySelectorAll(".lesson.day");
  if (tiles.length) {
    let n = 0;
    tiles.forEach(t => { if (isDone(t.dataset.day)) { t.classList.add("done"); n++; } });
    const c = document.querySelector(".progress .count"); if (c) c.textContent = n;
    const bar = document.querySelector(".progress .bar i"); if (bar) bar.style.width = (n / tiles.length * 100) + "%";
  }

  const openAll = () => document.querySelectorAll("details").forEach(d => d.open = true);
  window.addEventListener("beforeprint", openAll);
  if (location.search.includes("print")) openAll();

  document.querySelectorAll("[data-toggle]").forEach(t => {
    let on = false;
    try { on = localStorage.getItem("bc-" + t.dataset.toggle) === "1"; } catch (_) {}
    if (on) { document.body.classList.add(t.dataset.toggle); t.classList.add("on"); }
  });
})();
