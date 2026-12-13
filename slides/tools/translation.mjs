// The English slides define the order and content of both editions.
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { DOMParser, XMLSerializer } from '@xmldom/xmldom';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = name => fs.readFileSync(path.join(root, name), 'utf8');
const separator = '\n---\n';
const stamp = /^\[en-source\]: #[a-f0-9]{16}$/m;
const fingerprint = text => createHash('sha256').update(text.trim()).digest('hex').slice(0, 16);

export function checkTranslation(reviewed = 0) {
  const [, ...en] = read('nmm.md').split(separator);
  const [header, ...de] = read('nmm.de.md').split(separator);
  if (en.length !== de.length) throw new Error('Match the English and German slide counts first.');
  if (!Number.isInteger(reviewed) || reviewed < 0 || reviewed > en.length) throw new Error('Invalid slide number.');
  const stale = [];
  for (const [i, slide] of en.entries()) {
    const expected = '[en-source]: #' + fingerprint(slide);
    if (i + 1 === reviewed) {
      de[i] = stamp.test(de[i]) ? de[i].replace(stamp, expected) : '\n' + expected + '\n\n' + de[i].trimStart();
    }
    if (!de[i].includes(expected)) stale.push(i + 1);
  }
  if (reviewed) fs.writeFileSync(path.join(root, 'nmm.de.md'), [header, ...de].join(separator));
  if (stale.length) throw new Error('Review the German translation of slide(s): ' + stale.join(', '));
}

export function prepareFigures() {
  const labels = JSON.parse(read('assets/labels.de.json'));
  const names = new Set([...read('nmm.de.md').matchAll(/assets\/de\/([\w-]+\.svg)/g)].map(match => match[1]));
  const output = path.join(root, 'assets/de');
  fs.mkdirSync(output, { recursive: true });
  for (const name of names) {
    const svg = new DOMParser().parseFromString(read('assets/diagrams/' + name), 'image/svg+xml');
    for (const tag of ['text', 'tspan', 'title', 'desc']) {
      for (const element of Array.from(svg.getElementsByTagName(tag))) {
        for (const node of Array.from(element.childNodes)) {
          if (node.nodeType !== 3) continue;
          const key = node.data.trim();
          if (Object.hasOwn(labels, key)) node.data = node.data.replace(key, labels[key]);
          else if ((tag === 'text' || tag === 'tspan') && /[A-Za-z]{2}/.test(key))
            throw new Error(name + ': add German figure label for ' + JSON.stringify(key));
        }
      }
    }
    fs.writeFileSync(path.join(output, name), new XMLSerializer().serializeToString(svg));
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  if (args.length && (args.length !== 2 || args[0] !== '--reviewed' || !/^[1-9]\d*$/.test(args[1]))) {
    throw new Error('Usage: node tools/translation.mjs [--reviewed SLIDE]');
  }
  checkTranslation(args.length ? Number(args[1]) : 0);
  prepareFigures();
}
