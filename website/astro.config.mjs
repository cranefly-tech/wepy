// @ts-check

import { defineConfig } from 'astro/config';

// Landing site only. Production URL is not set yet (docs stay on the Sphinx host).
export default defineConfig({
	trailingSlash: 'always',
});
