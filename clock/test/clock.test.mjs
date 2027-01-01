import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { afterEach, test } from "node:test";
import { GET } from "../api/desk.mjs";
import { handAngles, setClock } from "../lib/time.mjs";

const svg = (theme) => readFileSync(new URL(`../../assets/desk-${theme}.svg`, import.meta.url), "utf8");
const realFetch = globalThis.fetch;
afterEach(() => { globalThis.fetch = realFetch; });

test("hands follow Indian time, 5:30 ahead of UTC", () => {
  assert.deepEqual(handAngles(Date.UTC(2027, 0, 1, 4, 40, 0)), { hour: 305, minute: 60, second: 0 });      // 10:10:00
  assert.deepEqual(handAngles(Date.UTC(2027, 0, 1, 18, 30, 0)), { hour: 0, minute: 0, second: 0 });        // midnight
  assert.deepEqual(handAngles(Date.UTC(2027, 5, 1, 9, 30, 15)), { hour: 90.125, minute: 1.5, second: 90 }); // 15:00:15, June
});

test("the clock is found and started in both themes", () => {
  for (const theme of ["dark", "light"]) {
    const out = setClock(svg(theme), Date.UTC(2027, 0, 1, 9, 30, 15));
    assert.match(out, /<g id="hour" transform="rotate\(90\.125 /);
    assert.match(out, /<g id="minute" transform="rotate\(1\.5 /);
    assert.match(out, /<g id="second" transform="rotate\(90 /);
    assert.match(out, /<g id="clock" class="live">/);
  }
});

test("an image without a clock is refused", () => {
  assert.throws(() => setClock("<svg></svg>", 0), /no hour hand/);
});

test("the live image is never stored", async () => {
  let asked;
  globalThis.fetch = async (url) => { asked = url; return new Response(svg("light")); };
  const reply = await GET(new Request("https://example.test/api/desk?theme=light"));
  assert.match(asked, /\/main\/assets\/desk-light\.svg$/);
  assert.equal(reply.status, 200);
  assert.match(reply.headers.get("content-type"), /^image\/svg\+xml/);
  assert.match(reply.headers.get("cache-control"), /no-store/);
});

test("any failure sends the visitor to the plain image", async () => {
  for (const broken of [async () => { throw new Error("offline"); }, async () => new Response("", { status: 500 }), async () => new Response("<svg/>")]) {
    globalThis.fetch = broken;
    const reply = await GET(new Request("https://example.test/api/desk?theme=nonsense"));
    assert.equal(reply.status, 302);
    assert.match(reply.headers.get("location"), /\/assets\/desk-dark\.svg$/);
  }
});
