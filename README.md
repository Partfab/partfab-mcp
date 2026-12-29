# PartFab for Claude and Codex

Request UK laser cutting quotes from flat drawings or plate dimensions. Check [service availability](https://partfab.co.uk/ai) first. No PartFab account is needed for anonymous quotes.

- **Claude** — Open Settings → Connectors → Add custom connector. Enter PartFab and `https://partfab.co.uk/mcp`. Enable the connector in the conversation.
- **Codex** — Run `codex mcp add partfab --url https://partfab.co.uk/mcp`, then check `codex mcp list`. This package also contains a portable plugin and a skill under skills/partfab.
- **HTTP clients** — See [API documentation](https://partfab.co.uk/developers) and [OpenAPI](https://partfab.co.uk/api/v1/openapi.json). Keep quote references in the Bearer header.

## Try a plate

> Quote 20 stainless steel 304 plates, 100 × 80 × 3 mm. Four Ø6.5 mm through holes, centres 10 mm from each adjacent edge. Check dimensions and minimum charges. Stop before checkout.

Run `python3 examples/plate.py` in an empty directory to create the sample DXF. For a solid model, run `python3 examples/cadquery_plate.py` with CadQuery installed. Check the result before ordering. Flat parts only. Contact [PartFab](https://partfab.co.uk/contact) for bending or STEP enquiries.

> Compare 20 and 50 of this part. Show the total before delivery for each quantity.

> Ask PartFab to add a delivery option. Show me the feedback before you send it.

Files and checkout information are sent to PartFab when you use those tools. Treat drawing links and references as private. Check the [privacy policy](https://partfab.co.uk/privacy) and [terms](https://partfab.co.uk/terms). Only the customer authorises payment on Stripe.
