import { copyFile, cp, mkdtemp, readFile, rm, symlink, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

if (!process.argv[2]) {
  throw new Error('Usage: node scripts/vuetweak-demo/build.mjs <VueTweak checkout>');
}

const checkout = resolve(process.argv[2]);
const modules = join(checkout, 'node_modules');
const output = resolve('tools/vuetweak');
const theme = await readFile(join(checkout, 'src/app/style.css'), 'utf8');
const palette = {
  bg: 'ui-bg', panel: 'ui-bg-muted', raised: 'ui-bg-elevated', ink: 'ui-text',
  text: 'ui-text-toned', muted: 'ui-text-muted', line: 'ui-border', mint: 'ui-primary',
  dark: 'ui-text-inverted', iris: 'vt-iris', mono: 'vt-mono',
};
const tokens = Object.entries(palette).map(([role, name]) => {
  const value = theme.match(new RegExp('--' + name + ':([^;]+);'))?.[1].trim();
  if (!value) throw new Error('Missing VueTweak token --' + name);
  return '  --vt-' + role + ': ' + value + ';';
});
const require = createRequire(join(modules, '../package.json'));
const wxt = createRequire(require.resolve('@wxt-dev/module-vue'));
const { build } = await import(pathToFileURL(require.resolve('vite')));
const { default: vue } = await import(pathToFileURL(wxt.resolve('@vitejs/plugin-vue')));
const { default: ui } = await import(pathToFileURL(join(modules, '@nuxt/ui/dist/vite.mjs')));

// Nuxt UI generates theme files in root/node_modules. Keep those writes isolated.
const stage = await mkdtemp(join(tmpdir(), 'vuetweak-demo-'));
const root = join(stage, 'app');
try {
  await symlink(modules, join(stage, 'node_modules'), 'junction');
  await cp(import.meta.dirname, root, { recursive: true });
  await build({
    root,
    configFile: false,
    publicDir: false,
    define: { 'import.meta.dev': false, 'process.env.NODE_ENV': '"production"' },
    cacheDir: join(stage, 'cache'),
    resolve: { alias: { '#build/ui': join(root, 'node_modules/.nuxt-ui/ui') } },
    plugins: [
      vue(),
      // Buttons and switches import an optional icon renderer even in a text-only UI.
      {
        name: 'omit-optional-icons',
        enforce: 'pre',
        resolveId(id, importer) {
          if (id === './Icon.vue' && importer?.includes('/@nuxt/ui/')) return '\0no-icon';
        },
        load(id) {
          if (id === '\0no-icon') return 'export default () => null';
        },
      },
      ui({
        root,
        router: false,
        colorMode: false,
        autoImport: false,
        components: false,
        dts: false,
        theme: { unstyled: true },
        icon: { clientBundle: false },
      }),
    ],
    build: {
      license: { fileName: 'licenses.md' },
      lib: {
        entry: join(root, 'main.ts'),
        name: 'VueTweakDemo',
        formats: ['iife'],
        fileName: () => 'play.js',
        cssFileName: 'play',
      },
    },
  });
  for (const file of ['play.js', 'play.css']) {
    await copyFile(join(root, 'dist', file), join(output, file));
  }
  const licenses = await readFile(join(root, 'dist/licenses.md'), 'utf8');
  await writeFile(join(output, 'licenses.txt'), licenses.trimEnd().replace(/[ \t]+$/gm, '') + '\n');
  await writeFile(join(output, 'tokens.css'), [':root {', ...tokens, '}', ''].join('\n'));
  await copyFile(join(checkout, 'public/icons/mark.svg'), join(output, 'mark.svg'));
  await copyFile(join(checkout, 'branding/cover.png'), join(output, 'cover.png'));
} finally {
  await rm(stage, { recursive: true, force: true });
}
