// @ts-check

import { defineConfig } from 'astro/config';

// Landing site only. Sphinx docs stay on their current host until they move.
// Custom domain wepy.dev is bound in GitHub Pages settings (no Astro `base`).
export default defineConfig({
	site: 'https://wepy.dev',
	trailingSlash: 'always',
});
