[WIZZHQ](../README.md) / MCP servers

# MCP servers

Choose one server for a task. [mcps.json](mcps.json) contains 11 optional configurations for T3 Code. All start disabled. Cloning the repo or editing the catalog leaves your running agents unchanged.

## Choose a server

The links open each provider's setup instructions.

| Server | Use it for | Setup |
| --- | --- | --- |
| [Context7](https://github.com/upstash/context7) | Look up library APIs and examples | Supply `CONTEXT7_API_KEY` in the environment running T3 Code. |
| [GitHub](https://github.com/github/github-mcp-server) | Inspect issues, pull requests and code | Check for an existing GitHub connection first. Use OAuth or a scoped token. |
| [Playwright](https://github.com/microsoft/playwright-mcp) | Test a browser workflow | Local. The example uses an isolated browser profile. |
| [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Diagnose slow pages and network errors | Local. Requires Chrome. Usage statistics are disabled. |
| [Exa](https://docs.exa.ai/reference/exa-mcp) | Search the web for sources | Connect your Exa account when prompted. |
| [Firecrawl](https://docs.firecrawl.dev/mcp-server) | Extract structured content from websites | Use the hosted OAuth endpoint. |
| [Supabase](https://supabase.com/docs/guides/getting-started/mcp) | Inspect a development database | Replace `YOUR_PROJECT_REF` locally. Keep read-only mode enabled. |
| [Figma](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) | Read design context from a Figma link | Sign in with an account that can view the design. |
| [shadcn](https://ui.shadcn.com/docs/mcp) | Find UI components in registries | Local. Run in the target project for project-specific registries. |
| [Cloudflare](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | Inspect Cloudflare resources | Limit access to the account and permissions you need. |
| [Sentry](https://docs.sentry.io/product/sentry-mcp/) | Investigate reported errors | Sign in and select the relevant organization and project. |

## Connect one project

Open the target project in T3 Code. Give the agent access to this checkout or paste one catalog entry. For example, send this request in chat.

> Read the Playwright entry in WIZZHQ's mcps/mcps.json. Check for an existing server first. Add it to this project only using T3 Code's MCP server tool. Enable it, keep the listed arguments, and leave other servers alone.

Each entry pairs a server name with a `server` object. The `docs` field is for reference. Use the name and server settings for the selected entry only. Set `enabled` to `true` on the live configuration. You can keep the shared file unchanged.

- **Local servers** run code through `npx` on the agent machine. Use Node.js 22.12+ on the 22.x line or Node.js 24 with npm. Review the package and arguments first. The first launch may download dependencies.
- **Hosted servers** receive requests over HTTPS. Complete the provider's sign-in flow if prompted. Keep credentials in the host's secret storage or environment. Never paste tokens into chat or commit them to your fork.

## Check the connection

Start a fresh chat in the same project. Ask the agent to use the selected server explicitly and report which tool ran.

> Use Playwright MCP to open https://example.com, report its page title, then close the tab.

Expect **Example Domain**. A missing tool means the connection still needs checking. Verify project scope, sign-in, and local prerequisites before adding another copy.

To undo the example, ask T3 Code to remove only the project-level Playwright server you added. Leave any shared server intact.
