# Website Access Types

Every way an AI agent can reach a website, ranked most tokens to least tokens.

![Cost cliff: browser clicking at the top, cached files at the bottom](images/cost-cliff.png)

Cost here means Muse token cost. It does not mean the price a website charges.

## How to read the ranking

Rank 1 costs the most tokens. Rank 33 costs nothing. Start at the bottom. Move up only when the cheaper option cannot do the job.

Each bracket gives three results: what Git-FED uses, the access type, and the cost.

## The ranking

| Rank | What Git-FED uses | Access type | Cost | Plain explanation | Token saver tip |
|---|---|---|---|---|---|
| 1 | Instagram viewer pulls, Studio titling | Browser clicking with screenshots | Highest | A real browser. Look at a screenshot, click, look again, click again. Every step costs a picture plus thinking. | Never start here. Find an API, feed, or file first. If clicking is required, do the whole job in one visit. |
| 2 | None yet | Browser clicking with page tree | Very high | Clicking guided by a list of every button and link on the page. No pictures, but the list comes back after every click. | Use only the clickable items on screen right now, one short line each. |
| 3 | None yet | Raw HTML scraping | Very high | Reading the full page code: menus, scripts, ads, and markup around the small part needed. | Never read raw HTML. Strip it to visible text with a script first. |
| 4 | News checks | Browser reading page text | High | Open one page and read its clean text. No clicking around. | Read one page, not ten. Take the exact fact, not the whole page back into chat. |
| 5 | Podcast and document work | PDF, image, or scan reading | High | A whole document or picture enters context, often with layout noise. | Extract the needed lines with a script first. Read pages, not whole files. |
| 6 | Connector tool servers | MCP tool server | High | A tool server for AI agents. Every tool name and input shape loads before any work starts. That schema tax is paid every turn. | Load fewer tools. A plain script doing the same job can cost many times less. |
| 7 | Agent relays | Agent to agent protocol | High | One AI agent asking another. Tool shapes plus another agent answering in prose. | Send short structured messages. No prose where a code or a count will do. |
| 8 | Relay checks, lane checks | Polling API | High | Asking the same API again and again: anything new yet. Most answers are no. | Poll in a script. Wake Muse only when something changed. |
| 9 | None yet | Long polling | Medium high | Ask once and wait. The service answers when something happens or time runs out. Fewer empty checks. | Better than polling, worse than a webhook. Set a long wait. |
| 10 | Gmail checks | Email inbox reading | Medium high | Threads carry quoted history, signatures, and HTML. Heavy to read whole. | Search first, read snippets, open the full message last. |
| 11 | Discord poller | WebSocket | Medium high | One live line stays open. New messages push in as they happen. No repeated asking. | Filter the stream in a script. Only real messages wake Muse, never heartbeats. |
| 12 | None yet | Server Sent Events | Medium | A one way live stream over plain web requests. Simpler than a WebSocket. | Same rule: filter locally before Muse reads anything. |
| 13 | None yet | Message queue or pub/sub | Medium | Events land in a queue or topic. Nobody polls, but volume is the cost. | Count, dedupe, and summarize in a script. Muse reads the summary. |
| 14 | None | SOAP API | Medium | An older, heavy API style. Answers come wrapped in long XML text. | Ask for only the fields needed. Never paste full XML into chat. |
| 15 | None yet | OData or tRPC typed API | Medium low | Typed and predictable, but metadata and nested objects can bloat answers. | Limit fields and page size on every call. |
| 16 | None yet | JSON-RPC API | Medium low | Small envelope, action style calls. Cost depends on what the method returns. | Pick methods that return small answers. |
| 17 | FreeBuff, video rendering, follow lanes | Terminal program | Medium low | A program on the computer does the work itself. Muse starts it and reads short results. | Let the script run the loop. Print a short summary, not every line. |
| 18 | Scripts and lanes | SDK or library in a script | Medium low | A ready made library inside a script. Cleaner output than raw calls. | Muse reads the script result, not the API traffic. |
| 19 | Supabase work | Direct database query | Low | One query returns exactly the rows and columns needed. | Never dump whole tables. Select columns, add limits. |
| 20 | GitHub connector | GraphQL API | Low | Ask for exact fields by name, get only those fields back. | Name only the fields needed. Do not load the whole schema. |
| 21 | None yet | gRPC API | Low | Binary format, tiny on the wire. A script decodes it, Muse reads the printout. | Keep the printout small and filtered. |
| 22 | Bluesky, Cloudflare, GitLab, Slack, Drive, Fanvue | REST API | Very low | One clean request to one address, one clean answer back. The default for most services. | Filter and limit on the server side, not after downloading everything. |
| 23 | Web search | Search API with snippets | Very low | The server does the searching. Muse reads titles and short snippets only. | Often cheaper than opening pages. Open only what the snippet proves matters. |
| 24 | Site maps and specs | Sitemap, robots, llms.txt, OpenAPI | Very low | One small file maps a whole site or API. | Grep the spec for the part needed. Do not dump it whole. |
| 25 | Repo copies | Git clone or pull, then local search | Very low | Download the repo once, then searching is local and free. | Clone once. Muse reads only matched lines. |
| 26 | Drive files | File sync, WebDAV, SFTP, FTP | Very low | Files move without Muse. Cost starts only when a file gets opened. | Sync in the background. Open only the file needed. |
| 27 | Calendar and contacts | CalDAV and CardDAV sync | Very low | Small structured records syncing in the background. | Read the one event or contact, not the whole calendar. |
| 28 | FED-Social posts | Webhook | Near free | The service sends a message only when something happens. Nobody asks, nobody waits. | Fire only for events that matter. Ignore the rest before Muse sees them. |
| 29 | Phone alerts | Push notification | Near free | A tiny alert payload. Cost is only what happens after the alert. | Keep alerts tiny. No full content in the push. |
| 30 | News feeds | RSS or Atom feed | Near free | One small file of headlines and links, checked in one download. | Read headlines first. Open the article only if it matters. |
| 31 | Domain checks | DNS lookup | Near free | One tiny record answers the question. No page, no body. | Use it for existence and routing checks instead of opening sites. |
| 32 | Repo zips, backups | Static file download | Cheapest | Download one finished file. No clicking, no asking, no live line. | Download once, keep the local copy, process it with a script. |
| 33 | Local copies and backups | Local cache, no network | Free | Already on disk. Search it, diff it, reuse it. The cheapest access is the one already paid for. | Always check the local copy before any network call. |

![Decision ladder: file, feed, webhook, API, script, browser last](images/decision-ladder.png)

## The simple rule

Pick the lowest rank that can do the job.

If a local copy exists, use it. If a file exists, download the file. If a feed exists, read the feed. If an API exists, use the API. Open the browser only when nothing cheaper works.

## What actually sets the bill

The access type alone does not set the token bill. Four things multiply together: how big each look is, how many looks, how much old history gets resent, and how much of the data Muse actually needs.

- One screenshot is priced by pixels. Browser clicking means look, click, look again, so the pictures stack up and old ones get resent.
- Raw HTML is the most expensive text form. Visible text only is many times smaller on the same page.
- An API is cheap only when the answer is small and filtered. A huge JSON dump can cost more than several screenshots.
- Polling pays for empty checks. A script polling quietly and waking Muse on change costs near zero.
- Streaming is cheap only with a local filter. An unfiltered stream floods context fast.
- Downloading a static file costs zero tokens by itself. Cost starts when Muse reads it, so a script should hand over only the needed lines.

![Three token rules: filter locally, push over polling, cache static](images/token-rules.png)

## Quick decision guide

1. Is there a local copy? Use rank 33.
2. Is there a file to download? Use rank 32.
3. Is there a feed? Use rank 30.
4. Can the service send a webhook? Use rank 28.
5. Is there a REST or GraphQL API? Use rank 22 or 20.
6. Can a terminal program do it alone? Use rank 17.
7. Must updates arrive live? Use rank 11, filtered by a script.
8. Must a program keep asking? Use rank 8, in a script, as rarely as possible.
9. Is the answer only on a web page? Use rank 4.
10. Must someone click through a logged in screen? Use rank 1, and only then.

## Not access types

- OAuth is not an access type. It is the login key used by REST, GraphQL, MCP, and others.
- Iframe embeds and oEmbed are display types, not data access. Muse still cannot read inside them cheaply.

## Common mistakes that waste tokens

- Opening the browser to check something an API already knows.
- Polling every minute when checking every hour would work.
- Reading full pages when headlines would answer the question.
- Downloading the same file again instead of using the local copy.
- Asking an API for everything, then sorting it out in chat.
- Printing long logs when a short summary would prove the job worked.
- Loading many MCP tools when one script would do the job.

## Glossary

- API: a clean way for programs to talk to a service without a browser.
- Browser clicking: using a real browser screen by screen, like a person would.
- Polling: asking the same question over and over on a timer.
- WebSocket: one live line that stays open so updates arrive on their own.
- Webhook: the service sends a message when something happens.
- RSS feed: a simple list of new headlines and links.
- Static file: a finished file sitting ready to download.
- MCP: a tool server standard for AI agents. Tools load before work starts.
- Token: the unit Muse reads and writes in. More text in and out means more tokens spent.

## Notes on cost

These ranks are relative, not exact numbers. A short browser job can cost less than a huge API answer. The ranking shows the normal case for the same job done each way.

Live page: index.html in this repo, served by GitHub Pages.

