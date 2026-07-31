# mcp-install-command-reproducibility-locker-20260731

Turn MCP server install snippets into reproducibility warnings and lock suggestions.

## 解决的痛点
MCP setup guides often use floating npm, uvx, pipx, or docker tags, making agent environments hard to reproduce and audit.

## 为什么现在值得做
MCP marketplaces and terminal agents are mainstream, so install snippets are copied into production workflows faster than security review can keep up.

## 安装与运行
无需第三方依赖，Python 3.10+ 即可。

```bash
python -m mcp_install_command_reproducibility_locker samples/install-commands.txt
python -m unittest discover -s tests
```

## 示例

```bash
python -m mcp_install_command_reproducibility_locker samples/install-commands.txt
```

## 路线图
- Resolve latest versions from registries
- Generate Renovate rules
- Add Docker digest lookup

## License
MIT
