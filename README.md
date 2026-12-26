## What I'm working on

Mostly tooling around AI coding agents, plus the infrastructure they run on. The code is private for now; this is a summary.

### Agents and tooling

- **copilot-config**: A GitHub Copilot CLI plugin with a command guard, a lint hook and a few skills. A skill is added only if Copilot does worse without it in a side-by-side test. *(Python)*
- **copilot-harness**: Drives interactive Copilot CLI sessions headlessly, so a config can be tested end to end without a person at the keyboard. *(Python)*
- **claude-config**: One source of instructions for Claude across apps and machines, plus the coding standards my repos share. *(Python)*

### MCP servers

- **garmin-connect-mcp**: Gives Claude my running data for coaching and analysis, with opt-in workout scheduling. Unofficial. *(Python)*

### Infrastructure

- **homelab-config**: Ansible and Terraform for small home Linux machines that run agent sessions, MCP servers and CI runners, with backups and monitoring. *(Ansible, Terraform)*
- **mac-config**: Reproducible macOS setup with a weekly drift check. *(Shell, Ansible)*

### Learning

- **tiny-llm**: A minimal GPT-style language model in PyTorch, small enough to train on a Raspberry Pi. *(Python)*
- **ai-platform-lab**: Prototypes for an AI platform: Terraform, Copilot skills and test fixtures.
