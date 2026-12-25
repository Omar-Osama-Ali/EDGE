# EDGE Men's Wear – website

Static store: 48 products, one page and one share preview per product, WhatsApp ordering. No server, database, admin panel or online payment.

## Publish (GitHub Pages)
Live at https://omar-osama-ali.github.io/EDGE/ . Every push to `main` rebuilds the site and publishes it to the `gh-pages` branch through `.github/workflows/deploy.yml`
(repository Settings → Pages → Source: **Deploy from a branch**, `gh-pages`, `/`). Do not edit `gh-pages` by hand.

For another address, change the `--url` value in the workflow. Asset paths follow it automatically.
`robots.txt` is only read from a domain root, so on this address submit `sitemap.xml` in Google Search Console.

## Preview on your computer
`python3 build.py && python3 -m http.server -d dist 8000` then open http://localhost:8000 (no `--url`, so paths are at the root)

## Edit products (`data/products.json`)
- Price, sizes, colors, description: edit the field, rebuild.
- `status`: `available`, `reservation`, `preorder`, `out`, `soon`.
- Add: copy a record, give it a new `id` and `slug`, then `python3 tools/add_images.py <slug> photos...`
- Remove: delete the record.
- New brand: add it to `brands` in `data/store.json`. New category: add to `categories` there.
- Phone, links, social accounts: `data/store.json`.

Cart and wishlist are saved in each visitor's own browser. Orders arrive as WhatsApp messages; always confirm price and availability there.

Created by [Omar Osama](https://omar-osama-ali.github.io/).
