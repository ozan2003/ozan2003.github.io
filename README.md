# ozan2003.github.io

My personal website and portfolio.

I started in May 2023 as one of my college assignments. I have kept improving it since then.

The site lives in `public/`. It has pages for Home, About, Projects, and Contact, plus English and Turkish CVs and a PGP key. The repository also includes `public/llms.txt`, a plain-text summary of the site and
its author.

The site is deliberately small. It has no JavaScript, frameworks, build step, or `node_modules`. Every page loads only local files. There are no third-party requests, cookies, external fonts, or analytics.
`public/css/style.css` is the baseline for old browsers such as IE 5.5, and `public/css/modern.css` adds enhancements for current browsers. The HTML includes fallbacks for browsers that ignore CSS, such as
`bgcolor` for the dark theme and `<nobr>` for the navigation. The site has been tested in Netscape Navigator 3.04 Gold, Internet Explorer 5.50, and Firefox 2.0.0.20; It also works in terminal browsers such as
Lynx. `docs/legacy_browser_compat_guide.md` contains the compatibility notes for the browsers.

`.github/workflows/static.yml` deploys `public/` to GitHub Pages on every push to `main`. To preview the site
locally, open `public/index.html` in a browser; there is no build step.
