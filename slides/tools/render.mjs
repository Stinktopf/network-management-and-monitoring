import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { checkTranslation, prepareFigures } from './translation.mjs';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
process.chdir(root);
fs.mkdirSync('exports', { recursive: true });
await import('./sync-theme.mjs');
checkTranslation();
prepareFigures();

const marp = path.join(root, 'node_modules/@marp-team/marp-cli/marp-cli.js');
const mimeTypes = {
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.webp': 'image/webp', '.ttf': 'font/ttf',
};
const formatFlag = process.argv[2];
const formats = formatFlag ? [formatFlag.replace(/^--|\-only$/g, '')] : ['html', 'pdf', 'pptx'];
for (const name of ['nmm', 'nmm.de']) {
  for (const format of formats) {
    if (!['html', 'pdf', 'pptx'].includes(format)) throw new Error('Unknown format: ' + format);
    const output = 'exports/' + name + '.' + format;
    const args = [marp, '--no-stdin', name + '.md', '--html', '-o', output];
    if (format !== 'html') args.push('--' + format, '--allow-local-files', '--browser-path',
      process.env.CHROME_PATH || '/usr/bin/chromium', '--browser-timeout', '120');
    execFileSync(process.execPath, args, { stdio: 'inherit', env: { ...process.env, CHROME_NO_SANDBOX: '1' } });
    if (format === 'html') {
      // Embed images, fonts and the theme's graphics so the presenter can take just the HTML file.
      const embed = (source) => {
        if (/^(?:[a-z]+:|\/\/)/i.test(source)) return null;
        const file = decodeURIComponent(source);
        const mime = mimeTypes[path.extname(file).toLowerCase()];
        return mime && fs.existsSync(file) ? 'data:' + mime + ';base64,' + fs.readFileSync(file).toString('base64') : null;
      };
      // Marp repeats the theme for every slide: keep one copy of the fonts and the leaf, in the head.
      let html = fs.readFileSync(output, 'utf8');
      const fonts = [...new Set(html.match(/@font-face\s*\{[^}]*\}/g) || [])].join('');
      html = html.replace(/@font-face\s*\{[^}]*\}/g, '')
        .replace(/url\((['"]?)theme\/hs-fulda-leaf\.svg\1\)/g, 'var(--hfd-leaf)')
        .replace('</head>', '<style>' + fonts + ":root{--hfd-leaf:url('theme/hs-fulda-leaf.svg')}</style></head>");
      html = html
        .replace(/src="([^"#]+)"/g, (attribute, source) => { const data = embed(source); return data ? 'src="' + data + '"' : attribute; })
        .replace(/url\((['"]?)([^'")]+)\1\)/g, (attribute, quote, source) => { const data = embed(source); return data ? 'url("' + data + '")' : attribute; });
      fs.writeFileSync(output, html);
    }
  }
}
