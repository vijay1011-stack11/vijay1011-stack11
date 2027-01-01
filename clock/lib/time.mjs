// Turns the hands of the wall clock in the desk image to the current time in India.

const IST_OFFSET = 5.5 * 3600; // India has no daylight saving, so the offset never changes
const HALF_DAY = 12 * 3600;

/** Angles of the three hands, in degrees, for a moment given in milliseconds since 1970. */
export function handAngles(now) {
  const seconds = (Math.floor(now / 1000) + IST_OFFSET) % HALF_DAY;
  return { hour: seconds / 120, minute: (seconds % 3600) / 10, second: (seconds % 60) * 6 };
}

/** The same SVG with its hands at the real time and running. Throws if the clock isn't there. */
export function setClock(svg, now) {
  let out = svg;
  for (const [hand, angle] of Object.entries(handAngles(now))) {
    const pattern = new RegExp(`(<g id="${hand}" transform="rotate\\()[\\d.]+`);
    if (!pattern.test(out)) throw new Error(`no ${hand} hand in the image`);
    out = out.replace(pattern, `$1${Number(angle.toFixed(3))}`);
  }
  return out.replace('<g id="clock">', '<g id="clock" class="live">');
}
