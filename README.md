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
2. When you buy a domain, change `usetradefront.vercel.app` to it in `index.html`, so shared links show the picture.

## See it on your computer

```
npx serve .
```

## Online

Live at https://usetradefront.vercel.app. Every push to `main` updates it.

## Credits

Scroll engine: scroll-craft by Nate Herk (MIT, see `engine/LICENSE.txt`). Fonts: Manrope, Gabarito and Barlow (SIL Open Font License).
