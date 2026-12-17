# VueTweak playground

From the portfolio root, use a VueTweak checkout with its lockfile dependencies installed. The initial release uses VueTweak v0.6.0.

```sh
node scripts/vuetweak-demo/build.mjs /path/to/vuetweak
python3 scripts/build_site.py
python3 scripts/build_site.py --check
```

The build uses the extension’s Vue 3, Nuxt UI and Vite. Nuxt UI generates its templates in a temporary directory. The build writes play.js, play.css, licenses.txt and tokens.css in tools/vuetweak, and copies mark.svg and cover.png. Commit the results with the sources. The two Pages deployments serve these files independently.

Use the inspector theme in src/app/style.css as the palette source. Mint marks a selection or an edit. Iris marks pins and secondary details. Use monospace for paths and values. Keep native scrolling, keyboard focus and reduced motion functional. Test both languages at phone and desktop widths.

The live cart runs inside checkout.html and cart.html. Keep the two frames and the explicit CartItem setup bindings. With the production extension, find CartItem, change setup.quantity from 2 to 3, verify the third key and $36 subtotal, then undo in the extension. Also test color, backlight and undo using the demo controls alone. The two undo histories are independent.
