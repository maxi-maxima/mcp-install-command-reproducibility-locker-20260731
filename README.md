# mcp-install-command-reproducibility-locker-20260731

Turn MCP server install snippets into reproducibility warnings and lock suggestions.

## Pain Point
MCP setup guides often use floating npm, uvx, pipx, or docker tags, making agent environments hard to reproduce and audit.

## Why Now
MCP marketplaces and terminal agents are mainstream, so install snippets are copied into production workflows faster than security review can keep up.

## Install and Run
No third-party dependencies are required. Use Python 3.10+.

```bash
python -m mcp_install_command_reproducibility_locker samples/install-commands.txt
python -m unittest discover -s tests
```

## Example

```bash
python -m mcp_install_command_reproducibility_locker samples/install-commands.txt
```

## Example Output
Run the command above to generate a Markdown or JSON report from the included sample.

## Roadmap
- Resolve latest versions from registries
- Generate Renovate rules
- Add Docker digest lookup

## License
MIT
