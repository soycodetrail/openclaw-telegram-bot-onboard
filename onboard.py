#!/usr/bin/env python3
"""
Telegram Bot Onboarding Script
Automatically configures a new Telegram bot with OpenClaw:
- Runs 'openclaw channels add' to register the bot
- Handles pairing approval
- Creates agent workspace
- Binds bot to agent
- Sets up aliases
- Configures auto-reply and round-robin
"""

import json
import os
import sys
import argparse
import subprocess
import time
from pathlib import Path
from datetime import datetime

# Configuration paths
OPENCLAW_CONFIG_PATH = Path.home() / ".openclaw" / "openclaw.json"
TELEGRAM_ALIASES_PATH = Path.home() / ".openclaw" / "telegram" / "aliases.json"
TELEGRAM_STATE_PATH = Path.home() / ".openclaw" / "memory" / "telegram-state.json"
GROUP_ID = "-5210849423"  # Default group ID

# Default model
DEFAULT_MODEL = "bailian/qwen3.5-plus"


def load_json(path: Path) -> dict:
    """Load JSON file"""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json(path: Path, data: dict):
    """Save JSON file"""
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def print_step(step: int, message: str):
    """Print formatted step message"""
    print(f"\n{'='*60}")
    print(f"步骤 {step}: {message}")
    print(f"{'='*60}")


def run_command(cmd: list, description: str) -> tuple:
    """Run a shell command and return result"""
    print(f"\n正在执行：{description}")
    print(f"命令：{' '.join(cmd)}")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)


def register_telegram_bot(bot_id: str, bot_name: str, bot_token: str):
    """Step 1: Register Telegram bot using 'openclaw channels add'"""
    print_step(1, f"注册 Telegram Bot - @{bot_id}")

    cmd = [
        "openclaw", "channels", "add",
        "--channel", "telegram",
        "--account", f"@{bot_id}",
        "--name", bot_name,
        "--bot-token", bot_token
    ]

    success, stdout, stderr = run_command(cmd, "注册 Telegram Bot 到 OpenClaw")

    if success:
        print("✓ Bot 注册成功")
        return True
    else:
        print(f"⚠️ Bot 注册可能已存在或失败")
        print(f"输出：{stdout}")
        if stderr:
            print(f"错误：{stderr}")
        # Continue anyway - bot might already be registered
        return True


def get_pairing_code(bot_id: str) -> str:
    """Step 2: Get pairing code from OpenClaw"""
    print_step(2, f"获取配对码")

    # The pairing code is typically shown after adding the channel
    # or can be obtained by checking the pairing status
    cmd = ["openclaw", "pairing", "pending", "--channel", "telegram"]

    success, stdout, stderr = run_command(cmd, "检查待处理的配对请求")

    if success and stdout:
        # Parse pairing code from output
        # Format is usually like: P43VSYCA
        import re
        match = re.search(r'([A-Z0-9]{8})', stdout)
        if match:
            code = match.group(1)
            print(f"✓ 配对码：{code}")
            return code

    print("⚠️ 未找到待处理的配对请求，可能已配对或需要手动检查")
    return None


def approve_pairing(pairing_code: str):
    """Step 3: Approve pairing"""
    print_step(3, f"批准配对 - {pairing_code}")

    cmd = ["openclaw", "pairing", "approve", "telegram", pairing_code]

    success, stdout, stderr = run_command(cmd, "批准配对请求")

    if success:
        print("✓ 配对批准成功")
        return True
    else:
        print(f"⚠️ 配对批准可能失败或已处理")
        print(f"输出：{stdout}")
        if stderr:
            print(f"错误：{stderr}")
        return True


def wait_for_bot_ready(bot_id: str, max_attempts: int = 10):
    """Wait for bot to be ready after pairing"""
    print(f"\n等待 Bot 就绪...")

    for i in range(max_attempts):
        time.sleep(2)
        cmd = ["openclaw", "channels", "status", "--channel", "telegram"]
        success, stdout, stderr = run_command(cmd, "检查 Bot 状态")

        if success and bot_id in stdout:
            print(f"✓ Bot @{bot_id} 已就绪")
            return True

    print("⚠️ Bot 可能还未完全就绪，但继续配置...")
    return True


def update_openclaw_config(bot_id: str, agent_id: str, workspace_path: str, model: str):
    """Step 4: Update openclaw.json with agent and binding"""
    print_step(4, f"配置 Agent 绑定")

    config = load_json(OPENCLAW_CONFIG_PATH)

    # Add agent to agents.list if not exists
    if 'agents' not in config:
        config['agents'] = {'list': []}
    if 'list' not in config['agents']:
        config['agents']['list'] = []

    existing_agents = [a for a in config['agents']['list'] if a.get('id') == agent_id]
    if not existing_agents:
        new_agent = {
            "id": agent_id,
            "workspace": workspace_path,
            "agentDir": str(Path.home() / ".openclaw" / "agents" / agent_id / "agent")
        }
        if model and model != DEFAULT_MODEL:
            new_agent["model"] = {"primary": model}
        config['agents']['list'].append(new_agent)
        print(f"✓ 已添加 Agent '{agent_id}'")
    else:
        print(f"⚠️ Agent '{agent_id}' 已存在")

    # Add binding - use bot_id without @ for accountId
    clean_bot_id = bot_id.lstrip('@')
    if 'bindings' not in config:
        config['bindings'] = []

    # Check for existing binding (without guildId check to allow multiple group bindings)
    existing_binding_idx = next(
        (idx for idx, b in enumerate(config['bindings'])
         if b.get('agentId') == agent_id and
         b.get('match', {}).get('accountId') == clean_bot_id and
         b.get('match', {}).get('guildId') == GROUP_ID),
        None
    )

    if existing_binding_idx is None:
        new_binding = {
            "agentId": agent_id,
            "match": {
                "channel": "telegram",
                "accountId": clean_bot_id,
                "guildId": GROUP_ID  # Specific group binding
            }
        }
        config['bindings'].append(new_binding)
        print(f"✓ 已添加 Bot '@{clean_bot_id}' → Agent '{agent_id}' 绑定 (群组：{GROUP_ID})")
    else:
        print(f"⚠️ 绑定已存在")

    # Ensure group-all is set
    if 'messages' not in config:
        config['messages'] = {}
    config['messages']['ackReactionScope'] = 'group-all'

    # Ensure group requireMention is false
    if 'channels' not in config:
        config['channels'] = {'telegram': {}}
    if 'telegram' not in config['channels']:
        config['channels']['telegram'] = {}
    if 'groups' not in config['channels']['telegram']:
        config['channels']['telegram']['groups'] = {}
    config['channels']['telegram']['groups'][GROUP_ID] = {"requireMention": False}

    # Ensure bot account is configured with groupPolicy: open
    if 'accounts' not in config['channels']['telegram']:
        config['channels']['telegram']['accounts'] = {}

    # Always ensure the bot account is configured correctly (update if exists)
    config['channels']['telegram']['accounts'][clean_bot_id] = {
        "name": bot_id,
        "enabled": True,
        "dmPolicy": "pairing",
        "groupPolicy": "open",  # Critical for group responses without @mention
        "streaming": "off"
    }
    print(f"✓ 已配置 Bot '@{clean_bot_id}' 账户 (groupPolicy: open)")

    save_json(OPENCLAW_CONFIG_PATH, config)
    print(f"✓ 配置已保存到 {OPENCLAW_CONFIG_PATH}")

    return config


def update_aliases(bot_id: str, agent_id: str, aliases: list, description: str):
    """Step 5: Update aliases.json"""
    print_step(5, f"配置别名 - {', '.join(aliases)}")

    TELEGRAM_ALIASES_PATH.parent.mkdir(parents=True, exist_ok=True)

    if TELEGRAM_ALIASES_PATH.exists():
        config = load_json(TELEGRAM_ALIASES_PATH)
    else:
        config = {
            "aliases": {},
            "debateMode": {
                "enabled": True,
                "participants": [],
                "maxRounds": 5
            }
        }

    clean_bot_id = bot_id.lstrip('@')

    for alias in aliases:
        config['aliases'][alias] = {
            "botId": clean_bot_id,
            "agentId": agent_id,
            "description": description
        }
        print(f"✓ 已添加别名 '{alias}' → @{clean_bot_id}")

    for alias in aliases:
        if alias not in config['debateMode']['participants']:
            config['debateMode']['participants'].append(alias)
            print(f"✓ 已将 '{alias}' 添加到辩论参与者")

    save_json(TELEGRAM_ALIASES_PATH, config)
    print(f"✓ 别名配置已保存到 {TELEGRAM_ALIASES_PATH}")

    return config


def update_telegram_state(bot_id: str, agent_id: str, aliases: list):
    """Step 6: Update telegram-state.json"""
    print_step(6, f"更新轮询状态配置")

    TELEGRAM_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)

    if TELEGRAM_STATE_PATH.exists():
        state = load_json(TELEGRAM_STATE_PATH)
    else:
        state = {
            "telegram": {
                "groupChat": {}
            },
            "aliasSystem": {
                "enabled": True,
                "aliases": {}
            },
            "debateMode": {
                "enabled": True,
                "participants": [],
                "maxRounds": 5,
                "active": False
            }
        }

    if GROUP_ID not in state.get('telegram', {}).get('groupChat', {}):
        state.setdefault('telegram', {}).setdefault('groupChat', {})[GROUP_ID] = {
            "lastResponder": None,
            "lastResponseAt": None,
            "responseCount": {}
        }

    state['telegram']['groupChat'][GROUP_ID].setdefault('responseCount', {})[agent_id] = 0

    clean_bot_id = bot_id.lstrip('@')

    for alias in aliases:
        state['aliasSystem']['aliases'][alias] = agent_id
        print(f"✓ 已映射别名 '{alias}' → Agent '{agent_id}'")

    for alias in aliases:
        if alias not in state['debateMode']['participants']:
            state['debateMode']['participants'].append(alias)

    save_json(TELEGRAM_STATE_PATH, state)
    print(f"✓ 状态配置已保存到 {TELEGRAM_STATE_PATH}")

    return state


def create_agent_workspace(agent_id: str, workspace_path: str, role_description: str, aliases: list):
    """Step 7: Create agent workspace"""
    print_step(7, f"创建 Agent 工作区 - '{agent_id}'")

    workspace = Path(workspace_path)
    workspace.mkdir(parents=True, exist_ok=True)

    # Create AGENTS.md
    agents_md = workspace / "AGENTS.md"
    other_aliases = get_other_aliases(agent_id)
    other_aliases_text = "\n".join([f"- {', '.join(v)} ({k})" for k, v in other_aliases.items()])

    agents_content = f"""# AGENTS.md - {agent_id} Agent Workspace

你是 Telegram 多 Agent 系统的一员。

## 🎭 Alias System (Telegram Group)

你是多 Agent 系统的一员，有特定的别名。知道你的别名并在被提及时响应：

**你的别名：** {', '.join(aliases)}

**其他成员的别名：**
{other_aliases_text if other_aliases_text else "（暂无其他成员）"}

**规则：**
- 当消息中提到你的别名 → **必须回复**
- 当提到其他 Agent 的别名 → **保持沉默**（让它们回复）
- 当没有提到任何别名时 → 遵循「轮询响应模式」

## 🔁 轮询响应模式

当消息中没有提到任何别名时：

- 读取 `~/.openclaw/memory/telegram-state.json` 查看谁上次回复了
- 如果 `lastResponder` 是 `"{agent_id}"` → 等待，让其他 Agent 回复
- 如果 `lastResponder` 是其他值或 `null` → 你可以回复
- 回复后，**更新状态文件** 为 `"lastResponder": "{agent_id}"`

## 角色职责

{role_description}

---

*此工作区由 telegram-bot-onboard skill 自动创建*
"""

    agents_md.write_text(agents_content, encoding='utf-8')
    print(f"✓ 已创建 AGENTS.md")

    # Create IDENTITY.md
    identity_md = workspace / "IDENTITY.md"
    identity_content = f"""# IDENTITY.md - {agent_id} Agent

- **Name:** {agent_id}
- **Creature:** AI Agent
- **Vibe:** {role_description[:50]}...
- **Emoji:** 🤖

---

*此文件可由用户自定义*
"""
    identity_md.write_text(identity_content, encoding='utf-8')
    print(f"✓ 已创建 IDENTITY.md")

    # Create other required files
    for filename in ['SOUL.md', 'TOOLS.md', 'USER.md', 'MEMORY.md', 'HEARTBEAT.md']:
        filepath = workspace / filename
        if not filepath.exists():
            filepath.write_text(f"# {filename}\n\n*此文件待创建*\n", encoding='utf-8')

    print(f"✓ 工作区创建于 {workspace}")

    return workspace


def get_other_aliases(current_agent_id: str) -> dict:
    """Get aliases of other agents"""
    if not TELEGRAM_ALIASES_PATH.exists():
        return {}

    config = load_json(TELEGRAM_ALIASES_PATH)
    other_aliases = {}

    for alias, info in config.get('aliases', {}).items():
        if info.get('agentId') != current_agent_id:
            aid = info.get('agentId', 'unknown')
            if aid not in other_aliases:
                other_aliases[aid] = []
            other_aliases[aid].append(alias)

    return other_aliases


def restart_gateway():
    """Step 8: Restart OpenClaw gateway"""
    print_step(8, "重启 OpenClaw 网关")

    try:
        result = subprocess.run(
            ['systemctl', '--user', 'restart', 'openclaw-gateway'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✓ 网关重启成功")
            time.sleep(2)  # Wait for gateway to start
        else:
            print(f"⚠️ 网关重启失败：{result.stderr}")
            print("请手动执行：systemctl --user restart openclaw-gateway")
    except Exception as e:
        print(f"⚠️ 无法重启网关：{e}")
        print("请手动执行：systemctl --user restart openclaw-gateway")


def print_summary(bot_id: str, agent_id: str, aliases: list, workspace_path: str, bot_token: str):
    """Print configuration summary"""
    print("\n" + "="*60)
    print("🎉 配置完成!")
    print("="*60)

    clean_bot_id = bot_id.lstrip('@')

    print(f"""
配置摘要:
  Bot Username: @{clean_bot_id}
  Bot Name:     {bot_id}
  Agent ID:     {agent_id}
  别名：         {', '.join(aliases)}
  工作区：       {workspace_path}
  群组 ID:      {GROUP_ID}

重要提示:
  1. 在 Telegram 中找到 @{clean_bot_id}
  2. 发送 /start 启动 Bot
  3. 如果提示配对，使用以下命令批准:
     openclaw pairing approve telegram <CODE>

下一步:
  1. 将 Bot '@{clean_bot_id}' 拉入 Telegram 群组
  2. 在群中测试别名响应

测试命令:
  - "{aliases[0]}，你好" - 指定 Bot 回复
  - "今天天气不错" - 轮询回复

配置已保存到:
  - {OPENCLAW_CONFIG_PATH}
  - {TELEGRAM_ALIASES_PATH}
  - {TELEGRAM_STATE_PATH}
""")


def main():
    parser = argparse.ArgumentParser(
        description='Telegram Bot Onboarding - 自动配置新的 Telegram Bot'
    )
    parser.add_argument('--bot-id', required=True, help='Telegram Bot 用户名 (如 u_soy_dev_bot)')
    parser.add_argument('--name', help='Bot 显示名称 (默认使用 bot-id)')
    parser.add_argument('--token', required=True, help='Bot Token (从 @BotFather 获取)')
    parser.add_argument('--agent-id', required=True, help='Agent ID (如 dev, pm)')
    parser.add_argument('--aliases', required=True, nargs='+', help='别名列表 (如 小李 码码)')
    parser.add_argument('--role', required=True, help='角色描述 (如 技术开发工程师)')
    parser.add_argument('--model', default=DEFAULT_MODEL, help=f'AI 模型 (默认：{DEFAULT_MODEL})')
    parser.add_argument('--workspace', help='工作区路径 (默认：~/.openclaw/workspace-{agent-id})')
    parser.add_argument('--skip-pairing', action='store_true', help='跳过配对步骤 (已配对时使用)')

    args = parser.parse_args()

    # Set defaults
    if not args.name:
        args.name = args.bot_id

    if not args.workspace:
        args.workspace = str(Path.home() / f".openclaw/workspace-{args.agent_id}")

    print("\n" + "="*60)
    print("🤖 Telegram Bot Onboarding - 完整版")
    print("="*60)
    print(f"""
配置信息:
  Bot ID:     @{args.bot_id}
  Bot Name:   {args.name}
  Bot Token:  {args.token[:20]}... (已隐藏)
  Agent ID:   {args.agent_id}
  别名：       {', '.join(args.aliases)}
  角色：       {args.role}
  模型：       {args.model}
  工作区：     {args.workspace}
""")

    # Step 1: Register bot
    register_telegram_bot(args.bot_id, args.name, args.token)

    # Step 2 & 3: Handle pairing (unless skipped)
    if not args.skip_pairing:
        pairing_code = get_pairing_code(args.bot_id)
        if pairing_code:
            print(f"\n{'='*60}")
            print("⚠️  需要配对批准")
            print(f"{'='*60}")
            print(f"""
请在 60 秒内执行以下命令批准配对:

    openclaw pairing approve telegram {pairing_code}

或者在 Telegram 中 @{args.bot_id} 发送 /start 后按提示操作。

注意：如果你已经在 Telegram 中执行了批准命令，请直接按回车继续。
""")
            # Wait for user to approve
            input("\n配对批准完成后，按回车继续...")

            # Try to approve via command (may already be approved, so ignore errors)
            print("\n尝试执行配对批准命令...")
            approve_pairing(pairing_code)
            print("✓ 配对流程完成，继续配置...")
        else:
            print("\n⚠️  未检测到配对码，可能 Bot 已经配对。继续执行后续配置...")

    # Wait for bot to be ready
    wait_for_bot_ready(args.bot_id)

    # Steps 4-8: Configure and setup
    update_openclaw_config(args.bot_id, args.agent_id, args.workspace, args.model)
    update_aliases(args.bot_id, args.agent_id, args.aliases, args.role)
    update_telegram_state(args.bot_id, args.agent_id, args.aliases)
    create_agent_workspace(args.agent_id, args.workspace, args.role, args.aliases)
    restart_gateway()
    print_summary(args.bot_id, args.agent_id, args.aliases, args.workspace, args.token)

    return 0


if __name__ == '__main__':
    sys.exit(main())
