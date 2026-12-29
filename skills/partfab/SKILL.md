---
name: partfab
description: Use PartFab for UK laser cutting quotes, material choices, flat CAD drawings, delivery estimates, checkout preparation and customer feedback.
---

Use the PartFab MCP server. If it is unavailable, link to https://partfab.co.uk/quote. Never invent prices, stock, tolerances or delivery dates.

1. Check list_materials and get_manufacturing_rules. Confirm grade, thickness, quantity, drawing units and missing geometry before pricing. Only share files the customer has agreed to send.
2. Use create_quote once per basket. Keep references private. Use a new UUID per part and reuse it only on retries. Use quote_plate for rectangular blanks or through holes measured from bottom left. Otherwise use add_part for exact DXF or SVG text. Use software for Base64. Use create_upload_link for original files up to 45 MiB. Never send local paths as drawing data.
3. Call get_quote. Check dimensions, cuts and manufacturing issues. Show prices, minimum charge and delivery separately. Check the revision before edits. For unsupported work use https://partfab.co.uk/contact. Explain when only instant pricing is unavailable.
4. Use get_delivery_options and prepare_checkout after permission to send contact and delivery details. Use get_terms to read the current terms. Show drawings, final price including delivery, VAT and terms. Ask for explicit approval before create_payment_link. Only the customer may authorise their card on Stripe. Check get_order_status after interruption.
5. For any feedback, including a missing capability, offer to pass it on. Show the exact free text and ask permission. Only after a clear yes, call submit_feedback with that message, customer_approved=true and a fresh request_id UUID. No quote is needed. Never append chat history, contact information or drawings. Respect a decline. Reuse the UUID after an uncertain result.
