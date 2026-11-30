# Coach Sawsan

Website for Coach Sawsan: life coaching online and Tibetan singing bowl sound healing near Tyler, Texas.

Static site (no WordPress, no framework). Design is built from the brand logo: ink, warm paper and sealing-wax red, the open "C" ring and the motto "Life is 10% what you take, 90% how you take it."

## Edit content

1. All page text lives in `tools/build.py`.
2. Run `python3 tools/build.py` to regenerate the pages in `public/`.
3. Commit and push to `main`. Vercel deploys automatically.

Styles: `public/assets/css/site.css`. Script: `public/assets/js/site.js`. Images: `public/assets/img` (WebP; sizes in `tools/image-sizes.json`).

## Going live on coachsawsan.com

While the site runs on a `*.vercel.app` address it sends `X-Robots-Tag: noindex` (see `vercel.json`), so it does not compete with the current site in Google. When coachsawsan.com points to Vercel, the rule no longer applies. Old WordPress addresses redirect to the matching new pages.
