// The World Today: Friday 4 December 2026.
// Copies the finished front-page picture next to this file into the
// output folder the grader provides, as entry.png.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = readFileSync(target);
if (bytes.length > 1048576) {
  console.error(`warning: entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}

// Read the picture size straight from its header so a bad export is
// caught here rather than at the gate. PNG stores width and height in
// the IHDR chunk; JPEG stores them in a start-of-frame segment.
function pictureSize(buf: Buffer): { width: number; height: number } | null {
  const isPng =
    buf.length >= 24 &&
    buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47;
  if (isPng) {
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  if (buf.length >= 4 && buf[0] === 0xff && buf[1] === 0xd8) {
    let at = 2;
    while (at + 9 < buf.length) {
      if (buf[at] !== 0xff) break;
      const marker = buf[at + 1];
      const segLen = buf.readUInt16BE(at + 2);
      if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
        return { height: buf.readUInt16BE(at + 5), width: buf.readUInt16BE(at + 7) };
      }
      at += 2 + segLen;
    }
  }
  return null;
}

const size = pictureSize(bytes);
if (!size) {
  console.error("warning: entry.png does not look like a PNG or JPEG picture");
} else if (size.width > 1024 || size.height > 1024) {
  console.error(`warning: entry.png is ${size.width}x${size.height}, over the 1024x1024 limit`);
} else {
  console.log(`entry.png is ${size.width}x${size.height}, within the gate limits`);
}
console.log(`wrote ${target} (${bytes.length} bytes)`);
