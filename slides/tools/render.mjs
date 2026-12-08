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
  '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.webp': 'image/webp',
};
const formatFlag = process.argv[2];
const formats = formatFlag ? [formatFlag.replace(/^--|\-only$/g, '')] : ['html', 'pdf', 'pptx'];
for (const name of ['nmm', 'nmm.de']) {
  for (const format of formats) {
    if (!['html', 'pdf', 'pptx'].includes(format)) throw new Error('Unknown format: ' + format);
    const output = 'exports/' + name + '.' + format;
    const args = [marp, name + '.md', '--html', '-o', output];
    if (format !== 'html') args.push('--' + format, '--allow-local-files', '--browser-path',
      process.env.CHROME_PATH || '/usr/bin/chromium', '--browser-timeout', '120');
    execFileSync(process.execPath, args, { stdio: 'inherit', env: { ...process.env, CHROME_NO_SANDBOX: '1' } });
    if (format === 'html') {
      // Embed images so the presenter can take just the HTML file.
      const html = fs.readFileSync(output, 'utf8').replace(/src="([^"#]+)"/g, (attribute, source) => {
        if (/^(?:[a-z]+:|\/\/)/i.test(source)) return attribute;
        const file = decodeURIComponent(source);
        const mime = mimeTypes[path.extname(file).toLowerCase()];
        return mime ? 'src="data:' + mime + ';base64,' + fs.readFileSync(file).toString('base64') + '"' : attribute;
      });
      fs.writeFileSync(output, html);
    }
  }
}
