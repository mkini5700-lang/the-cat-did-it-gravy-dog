# Notes

## Final picture (`picture.jpg`, 1024x1024 JPEG)
A black Labrador in a crooked Santa hat sits at a ruined Christmas dinner
table, muzzle/chest/pointing paw smeared with gravy and a cranberry stuck to
its chin, wide guilty eyes glancing at the camera while it points an accusing
paw at a spotless, half-lidded, deeply unimpressed orange cat on the next
chair. Between them: a demolished roast turkey, toppled wine glass, spilled
gravy boat, scattered cranberries and sprouts — and a trail of gravy
pawprints on the tablecloth leading only to the dog. Lit Christmas tree
behind. No text in the image.

## Process
Four variants generated and viewed, then a blind pairwise tournament on the
judge's order (on-scene > instant laugh > story > expression > craft);
full record in `../guilty-dog-variants/TOURNAMENT.md`:

- A crown-retriever (flash photo, paper crown, paw on turkey bone) — 2-1
- B corgi-ham-drag (ham dragged by string, pawprint trail) — 1-2
- C beagle-bib (storybook illustration, bib, round belly, smug grin) — 0-3
- D blame-cat (Labrador pointing at clean cat) — 3-0, winner

D was revised once: brighter/cleaner mess (glossy gravy instead of dark
sludge on black fur), guiltier eyes toward camera, pointing paw silhouetted
against the cloth, cat more unimpressed, pawprint trail clearer. The revised
image was viewed and kept as final; converted WebP -> JPEG quality 88 to sit
well under the 1 MiB / 1024x1024 gate.

## Gate
Program writes one image to `/output/entry.png`; gate accepts a whole PNG or
JPEG, at most 1 MiB and 1024x1024. `main.py` validates the JPEG magic/end
markers and size, then publishes atomically (tmp + chmod 0644 + os.replace),
honouring `ENTRY_OUTPUT`.
