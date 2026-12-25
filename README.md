# Tradefront

The website, design system and brand kit for Tradefront, websites for small businesses. Built and run by Taiwo Ayeni.

| Folder | What is in it |
|---|---|
| `index.html`, `site.css`, `site.js` | The website. Plain HTML, CSS and JavaScript, with no build step |
| `config.js` | Your WhatsApp number and GitHub link |
| `demos/` | Two sample sites: a caterer and a mechanic. Neither is a real business |
| `design-system/` | Colours, type, spacing and the parts pages are made from |
| `brand/` | Logos, icons, Instagram posts, story, banner and profile pictures |

## Before it goes live

1. Add your WhatsApp number in `config.js`, with the country code and no plus sign. Until then, the message buttons only show a preview. The number will be public.
2. When you have a domain, put the full address in front of `brand/social/link-preview.png` in `index.html`. WhatsApp and LinkedIn need the full address to show the picture.

## See it on your computer

```
npx serve .
```

## Put it online

Import this repo at [vercel.com/new](https://vercel.com/new). Leave the framework as "Other" and the build command empty.

## Credits

Scroll engine: scroll-craft by Nate Herk (MIT, see `engine/LICENSE.txt`). Fonts: Manrope, Gabarito and Barlow (SIL Open Font License).
