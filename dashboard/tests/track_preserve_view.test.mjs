// SPDX-License-Identifier: GPL-3.0-or-later
// Paridade com o Desktop (achado #22): a atualização automática de Acompanhar não volta ao topo
// nem troca a página pelo indicador de carregamento a cada consulta.
import assert from "node:assert/strict";
import test from "node:test";

function element(tagName = "div") {
  return {
    tagName: tagName.toUpperCase(), attributes: new Map(), children: [], events: {}, dataset: {}, style: {},
    className: "", textContent: "", replaced: [],
    setAttribute(name, value) { this.attributes.set(name, String(value)); },
    getAttribute(name) { return this.attributes.get(name) || null; },
    removeAttribute(name) { this.attributes.delete(name); },
    addEventListener(name, listener) { this.events[name] = listener; },
    append(...children) { this.children.push(...children); },
    replaceChildren(...children) { this.children = children; this.replaced.push(children); },
    querySelector() { return null; }, querySelectorAll() { return []; }, focus() { this.focused = (this.focused || 0) + 1; },
  };
}

test("tracking refresh keeps the current view and scroll position", async (t) => {
  const ids = new Map();
  const timers = [];
  const scrolls = [];
  const storage = new Map([["genein.activeJob.v1", JSON.stringify({ id: "job-ficticio", status: "running", startedAt: "2026-12-10T00:00:00Z" })]]);
  globalThis.sessionStorage = { getItem: key => storage.get(key) ?? null, setItem: (key, value) => storage.set(key, value), removeItem: key => storage.delete(key) };
  globalThis.document = {
    title: "",
    createElement: element,
    createTextNode: value => ({ nodeType: 3, textContent: String(value) }),
    getElementById(id) { if (!ids.has(id)) ids.set(id, element()); return ids.get(id); },
    querySelector() { return element("a"); }, querySelectorAll() { return []; }, addEventListener() {},
  };
  globalThis.location = { hash: "#/track?job=job-ficticio" };
  globalThis.window = {
    location: globalThis.location, scrollX: 0, scrollY: 640,
    addEventListener() {}, removeEventListener() {},
    setTimeout(callback) { timers.push(callback); return timers.length; },
    scrollTo(options) { scrolls.push(options); },
  };
  t.mock.method(globalThis, "fetch", async (url) => {
    if (String(url).startsWith("/api/job/")) return Response.json({ id: "job-ficticio", status: "running", action: "pipeline", output: "linha de log fictícia\n" });
    return Response.json({ ok: true });
  });
  const main = await import("../js/main.js");
  const root = document.getElementById("route-view");
  // Primeira abertura da rota (navegação): pode mostrar carregamento e ir ao topo.
  // O temporizador é agendado antes de a rota concluir a renderização e ajustar a rolagem.
  for (let attempt = 0; attempt < 50 && !scrolls.length; attempt += 1) await new Promise(resolve => setImmediate(resolve));
  assert.ok(timers.length, "Acompanhar não agendou a atualização");
  assert.deepEqual(scrolls.at(-1), { top: 0, behavior: "instant" });
  const replacedBefore = root.replaced.length;
  const focusBefore = document.getElementById("app-main").focused || 0;
  const scrollsBefore = scrolls.length;
  window.scrollY = 640;
  await timers.shift()();
  for (let attempt = 0; attempt < 50 && scrolls.length === scrollsBefore; attempt += 1) await new Promise(resolve => setImmediate(resolve));
  const newViews = root.replaced.slice(replacedBefore);
  assert.equal(newViews.length, 1, "a atualização trocou a página pelo carregamento antes da nova vista");
  assert.deepEqual(scrolls.at(-1), { top: 640, left: 0, behavior: "instant" });
  assert.equal(document.getElementById("app-main").focused || 0, focusBefore);
  assert.equal(typeof main.renderRoute, "function");
});
