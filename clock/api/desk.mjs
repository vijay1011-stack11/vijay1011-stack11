// GET /api/desk?theme=dark|light: the desk scene from this repo, with the wall clock at the current time in India.
import { setClock } from "../lib/time.mjs";

// Vercel sets this to the branch it deployed, so a branch shows its own image.
const branch = process.env.VERCEL_GIT_COMMIT_REF || "main";
const ASSETS = `https://raw.githubusercontent.com/vijay1011-stack11/vijay1011-stack11/${encodeURIComponent(branch)}/assets`;

export async function GET(request) {
  const theme = new URL(request.url).searchParams.get("theme") === "light" ? "light" : "dark";
  const image = await fetch(`${ASSETS}/desk-${theme}.svg`);
  return new Response(setClock(await image.text(), Date.now()), {
    headers: { "Content-Type": "image/svg+xml; charset=utf-8" },
  });
}
