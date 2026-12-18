---
# Made by scripts/harvest-readmes.py from README.md in tula at main (492e516). Change the README, not this page.
layout: default.liquid
title: Tula
---

# Tula

{% include "app-icon.liquid" %}

Tula is a native [ERPNext](https://erpnext.com) client for the Mac, iPad, iPhone, and Apple Vision Pro. Like Desk, ERPNext's web interface, it draws every screen from the server's own metadata, so custom fields, custom document types, and new reports appear without an app update. There is no web view anywhere. The name is Sanskrit for a balance scale.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/tula/Tula-macOS-View-dark.avif">
  <img src="/tula/Tula-macOS-View.avif" alt="A sales invoice in Tula on macOS">
</picture>

Tula is in development and not yet on the App Store. Everything below works today.

## Read-only until you unlock it

Tula opens read-only: its reading client can send only GET requests, to a fixed list of Frappe's read APIs. Writes go through a separate client that exists only while the lock in a list's or document's toolbar is open. The lock is closed at launch, closes again whenever the connection settings change, and isn't offered in demo mode. Even open, it allows only the Frappe methods Desk itself calls. For defense in depth, connect as an ERPNext user with read and report permissions only.

## Financial statements

Profit and Loss, Balance Sheet, Cash Flow, Trial Balance, and the General Ledger head the sidebar, on ⌘1 to ⌘5 on the Mac.

- Desk's filters in an inspector beside the report, or a sheet on iPhone: company, fiscal year (or a span of years) or date range, periodicity, finance book, presentation currency, cost center, project, accumulated values, default finance book entries, and sort order. The current selection is the subtitle.
- Summary tiles and a chart from the report's own result, either of which can be hidden per report
- Indented accounts, bold groups, and totals drawn as totals, as in Desk
- Click an amount for the General Ledger behind it, over that column's period, with the statement's cost center, project, finance book, and currency filled in. Receivable and payable rows open the ageing reports, and Trial Balance rows open the ledger for the fiscal year.
- Hover over a voucher on the Mac, or press and hold on iPad and iPhone, for a quick view without leaving the report
- Sort by any column, and export the grid as a paginated vector PDF

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/tula/Tula-macOS-Report-dark.avif">
  <img src="/tula/Tula-macOS-Report.avif" alt="The cash flow statement by quarter, with the filter inspector open">
</picture>

## Every other report

All Reports (⌘0) lists the server's reports by module, and runs any of them through the same renderer.

- Filters come from each report's Desk definition as native controls, and apply once a value is settled, not on every keystroke
- Charts are drawn with Swift Charts; links, alignment, bold rows, and messages appear as in Desk
- Desk wires some drill-downs in JavaScript that Tula doesn't run, so Tula declares them for the standard reports: receivable and payable summaries open the detail by party, Stock Balance the Stock Ledger, and Trial Balance for Party and Budget Variance the General Ledger

## Lists, documents, and trees

- Lists use Desk's saved columns, sort, and quick filters, and offer its saved filters as presets. The filter editor has Desk's operators for each field type, with type-ahead for links.
- Search, with more rows loaded as you scroll
- Documents are laid out from their own definition, in tabs, sections, and columns, and show and hide fields on Desk's conditions
- Every link is followable: a report row opens the ledger entry, which opens the voucher, which opens the customer
- Child tables show Desk's grid columns, with a sheet for each row
- A Dashboard tab of connected documents and party figures, with attachments in Quick Look, comments, and activity
- Print formats rendered to PDF by the server; Copy Link, Copy ID, Email, and Open in Desk, which carries the current filters
- The chart of accounts as a tree, with Desk's tree filters

## Workspaces and search

The sidebar lists the server's own workspaces, with their shortcuts, links, number cards, and charts. ⌘K or ⌘F opens a search bar like Desk's, for document types, reports, and documents. ⌘[ and ⌘] go back and forward, and the Go menu keeps a history.

## Editing

With the lock open, Tula does what Desk does, through the same server methods:

- **Collaboration**: comments, assignments, tags, shares, likes, following, attachments, and reminders
- **Lifecycle**: submit, cancel, workflow transitions, rename, duplicate, and delete. Submit, cancel, and delete ask first.
- **Fields**: drafts, and the fields a submitted document allows to change, each with its own editor and Desk's rules. Child tables edit in place. If someone else saved first, Tula says so and offers a reload rather than overwrite their change, though your edit is lost.
- **Creation**: Quick Entry from a list's +, with the full form a click away, and amending a cancelled document in place
- **Lists**: sort, columns, and filter presets saved to Desk, and a selection assigned to you, tagged, submitted, cancelled, or deleted at once

Taxes, pricing rules, and totals are the server's to compute, and Tula shows its figures once the document saves. Nothing is written offline. On iPhone, a tap marks the lock opening or closing, and each write as it completes or fails.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/tula/Tula-macOS-Edit-dark.avif">
  <img src="/tula/Tula-macOS-Edit.avif" alt="Amending a cancelled sales invoice, with the save bar above the form">
</picture>

## Staying current

- ⌘R refreshes reports, lists, and documents, as does pulling down on a list or document on iPad and iPhone. What is on screen stays until the new result arrives.
- An open statement checks every 45 seconds whether the ledger has changed, and reruns only if it has. Lists and documents watch their document type the same way.
- Each report's last result is kept on disk, so it opens at once and can be read offline

## Demo mode

Tula starts in demo mode, on bundled sample books with no network access. To connect, turn demo mode off in Settings and enter the server's address with an API key and secret, which ERPNext issues under User → Settings → API Access. The address follows you to your other devices through iCloud; the key and secret stay in each device's Keychain. Tula talks to no other host.

## How it is built

- One Swift package holds the API clients, the metadata models, the layout parser, and the report engine. The app is SwiftUI throughout, with the same code on every platform.
- Each of Frappe's field types maps to a native view and editor, and a type Tula doesn't know falls back to text
- A server-rendered table in a field, such as a tax breakup, becomes a native grid. JavaScriptCore evaluates Desk's show-and-hide conditions and reads report filters from their scripts, in a sandbox with no web content.
- Reports arrive in several shapes and are normalized into one model before anything is drawn
- `tula-mcp`, from the same package, lets Claude query your server through the same GET-only client. See [MCP.md](https://github.com/twarge/tula/blob/main/docs/MCP.md).

## Requirements

macOS, iOS, iPadOS, or visionOS 27 or later. An ERPNext server, over HTTPS (plain HTTP is allowed on the local network, for development servers), and an API key and secret for a user on it.

## Support

Tula is free and open source under the Apache 2.0 licence. Please discuss and register issues on [GitHub](https://github.com/twarge/tula/issues).

To build Tula or work on it, see [docs/development.md](https://github.com/twarge/tula/blob/main/docs/development.md).
