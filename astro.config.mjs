import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://qleaps.in',
  output: 'static',
  trailingSlash: 'always',
  build: { format: 'directory' },
  devToolbar: { enabled: false },
  // Never inline bundled scripts: the CSP in netlify.toml allows only external
  // same-origin scripts (no 'unsafe-inline').
  vite: { build: { assetsInlineLimit: 0 } },
  server: { host: '127.0.0.1', port: 4321 },
});
