// GET /api/desk?theme=dark|light: the desk scene from this repo, with the wall clock at the current time in India.
import { setClock } from "../lib/time.mjs";

// Vercel sets this to the branch it deployed, so a branch shows its own image.
const branch = process.env.VERCEL_GIT_COMMIT_REF || "main";
const ASSETS = `https://raw.githubusercontent.com/vijay1011-stack11/vijay1011-stack11/${encodeURIComponent(branch)}/assets`;

// GitHub shows README images through its own proxy and would keep a copy; a stored clock is a wrong clock.
const NEVER_STORE = "no-cache, no-store, must-revalidate, max-age=0, s-maxage=0";

export async function GET(request) {
  const theme = new URL(request.url).searchParams.get("theme") === "light" ? "light" : "dark";
  const plain = `${ASSETS}/desk-${theme}.svg`;
  try {
    const image = await fetch(plain, { signal: AbortSignal.timeout(3000) });
    if (!image.ok) throw new Error(`GitHub answered ${image.status}`);
    return new Response(setClock(await image.text(), Date.now()), {
      headers: { "Content-Type": "image/svg+xml; charset=utf-8", "Cache-Control": NEVER_STORE },
    });
  } catch (error) {
    // Send the visitor to the plain image, where the clock stands at 10:10.
    console.error("clock:", error.message);
    return new Response(null, { status: 302, headers: { Location: plain, "Cache-Control": NEVER_STORE } });
  }
}
