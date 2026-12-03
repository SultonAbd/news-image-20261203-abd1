// News-image entry (Node 22, standard library only): the image is entry.png
// beside this file, drawn by draw.py in this repository. The program copies
// it to /output/entry.png. Outside the grader's container, MAKEFUN_OUTPUT_DIR
// stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dst = join(outDir, 'entry.png');

// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024x1024 pixels.
// Refuse to hand over a file that is past those limits instead of copying it.
const bytes = statSync(src).size;
const head = readFileSync(src).subarray(0, 32);
const isPng = head.length >= 24 && head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
if (!isPng) throw new Error('entry.png is not a PNG');
if (bytes > 1048576) throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);

if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${dst}`);
