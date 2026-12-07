# One Small Forge plugins and skills

Use One Small Forge with an agent to create, edit, check and export CAD models. Forge runs the CAD tools and saves your projects. The plugin teaches your agent how to work with them.

## Install in Claude Code

```sh
claude plugin marketplace add mechaghost/onesmallforge-plugins
claude plugin install one-small-forge@onesmallforge-plugins
```

Start a new session and sign in to One Small Forge from `/mcp`. The plugin connects to `https://onesmallforge.com/mcp` and uses your Forge account and available build credits. Claude Code may use your manual Forge connection when both are configured. To try the plugin connection first, use a separate Claude Code profile. Keep your manual setup until you have a working plugin connection.

## Skill library

| Skill | Use it for |
| --- | --- |
| [One Small Forge CAD](skills/one-small-forge-cad/SKILL.md) | Build, preview, approve edits and export with the hosted connection. Included in the Claude plugin. |
| [One Small Forge modeling](skills/aimodeler/SKILL.md) | Use the local shape library, model features and verify fit. |
| [Model styling](skills/forge-style-model/SKILL.md) | Pick materials and render a model with Studio. |
| [Scan to CAD](skills/forge-scan-to-cad/SKILL.md) | Rebuild an editable model from photos or a scan and compare views. |
| [Video reference](skills/forge-video-reference/SKILL.md) | Pick views from a walkaround and model the object. |

The [skill guide](skills/README.md) shows what each skill needs and gives you a prompt to try. See the Forge Connections page for direct setup with other agents. [Connections](https://onesmallforge.com/connections)

Edit shared skill text under `skills/`. Run `python3 build-claude.py` to update the copy in the Claude package.

[Support](https://onesmallforge.com/support) · [Privacy](https://onesmallforge.com/privacy) · [Terms](https://onesmallforge.com/terms) · [License](LICENSE)
