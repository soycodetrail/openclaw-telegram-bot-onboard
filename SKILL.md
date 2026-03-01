---
name: telegram-bot-onboard
description: "一键配置新的 Telegram Bot - 自动完成注册、配对、绑定、创建 agent、设置别名、配置自动回复和轮询"
---

# Telegram Bot Onboarding Skill

使用此 skill 可以快速配置新的 Telegram Bot，使其加入 OpenClaw 多 Agent 系统。

## 完整流程

此 skill 自动执行以下步骤：

1. **注册 Bot** - 使用 `openclaw channels add` 命令注册 Telegram Bot
2. **配对批准** - 处理 `/start` 后的配对批准流程
3. **创建 Agent** - 在 `openclaw.json` 中添加 Agent 配置
4. **绑定 Bot** - 将 Bot 绑定到指定的 Agent
5. **设置别名** - 配置一个或多个中文别名
6. **配置轮询** - 设置自动回复和轮询响应
7. **创建工作区** - 创建 Agent 工作区和配置文件
8. **重启网关** - 自动重启 OpenClaw Gateway

## 快速使用

### 方式一：直接运行脚本

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token 123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id pm \
  --aliases 小智 AI 助手 \
  --role "智能助手，负责日常问答和任务协调"
```

### 方式二：让 OpenClaw 自动执行

直接在对话中说：

```
请帮我配置一个新的 Telegram Bot：
- Bot ID: u_pm_bot
- Token: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz
- 别名：小智、AI 助手
- 角色：智能助手，负责日常问答
- 模型：qwen3.5-plus
```

OpenClaw 会自动调用 onboarding 脚本完成配置。

## 参数说明

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `--bot-id` | ✓ | Telegram Bot 的用户名（不含@） | `u_soy_dev_bot` |
| `--token` | ✓ | Bot Token（从 @BotFather 获取） | `123456789:ABC...` |
| `--name` | ✗ | Bot 显示名称（默认使用 bot-id） | `小智助手` |
| `--agent-id` | ✓ | Agent ID（用于内部标识） | `pm`, `dev`, `test` |
| `--aliases` | ✓ | 别名列表（至少 1 个） | `小智 AI 助手` |
| `--role` | ✓ | 角色描述（帮助 AI 理解职责） | `智能助手，负责...` |
| `--model` | ✗ | AI 模型（默认：qwen3.5-plus） | `bailian/qwen3-coder-plus` |
| `--workspace` | ✗ | 工作区路径 | `~/.openclaw/workspace-pm` |
| `--skip-pairing` | ✗ | 跳过配对步骤（已配对时使用） | |

## 完整示例

### 示例 1：添加产品经理 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token 7123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id pm \
  --aliases 小王 产品经理 豆奶社长 \
  --role "产品经理，负责需求分析、项目规划和团队协调" \
  --model bailian/qwen3.5-plus
```

### 示例 2：添加开发工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --token 7123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id dev \
  --aliases 小李 码码 程序猫 \
  --role "资深软件开发工程师，擅长 Python、JavaScript 和系统架构设计" \
  --model bailian/qwen3-coder-plus
```

### 示例 3：添加测试工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --token 7123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id test \
  --aliases 小张 测试员 质检员 \
  --role "测试工程师，负责代码审查、测试用例设计和质量保障" \
  --model bailian/qwen3.5-plus
```

### 示例 4：添加 UI 设计师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --token 7123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id design \
  --aliases 小美 设计师 UI 达人 \
  --role "UI/UX设计师，负责界面设计、用户体验优化和视觉创意" \
  --model bailian/qwen3.5-plus
```

## 执行流程详解

### 步骤 1: 注册 Telegram Bot

使用 `openclaw channels add` 命令注册 Bot：

```bash
openclaw channels add \
  --channel telegram \
  --account @u_pm_bot \
  --name 小智助手 \
  --bot-token 123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

### 步骤 2: 获取配对码

检查待处理的配对请求：

```bash
openclaw pairing pending --channel telegram
```

输出示例：
```
Pending pairing requests:
  Telegram: P43VSYCA
```

### 步骤 3: 批准配对

在 Telegram 中给 Bot 发送 `/start`，然后执行：

```bash
openclaw pairing approve telegram P43VSYCA
```

脚本会自动检测配对码并提示你批准。

### 步骤 4: 配置 Agent 和绑定

自动更新 `~/.openclaw/openclaw.json`：

```json
{
  "agents": {
    "list": [
      {
        "id": "pm",
        "workspace": "/home/soycodetrail/.openclaw/workspace-pm",
        "agentDir": "/home/soycodetrail/.openclaw/agents/pm/agent"
      }
    ]
  },
  "bindings": [
    {
      "agentId": "pm",
      "match": {
        "channel": "telegram",
        "accountId": "u_pm_bot",
        "guildId": "-5210849423"
      }
    }
  ]
}
```

### 步骤 5: 设置别名

自动更新 `~/.openclaw/telegram/aliases.json`：

```json
{
  "aliases": {
    "小智": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答和任务协调"
    },
    "AI 助手": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答和任务协调"
    }
  }
}
```

### 步骤 6: 配置轮询状态

自动更新 `~/.openclaw/memory/telegram-state.json`：

```json
{
  "telegram": {
    "groupChat": {
      "-5210849423": {
        "lastResponder": null,
        "responseCount": {
          "pm": 0
        }
      }
    }
  }
}
```

### 步骤 7: 创建 Agent 工作区

创建以下文件：

- `~/.openclaw/workspace-pm/AGENTS.md`
- `~/.openclaw/workspace-pm/IDENTITY.md`
- `~/.openclaw/workspace-pm/SOUL.md`
- `~/.openclaw/workspace-pm/TOOLS.md`
- `~/.openclaw/workspace-pm/USER.md`
- `~/.openclaw/workspace-pm/MEMORY.md`
- `~/.openclaw/workspace-pm/HEARTBEAT.md`

### 步骤 8: 重启网关

自动执行：

```bash
systemctl --user restart openclaw-gateway
```

## 配置完成后

### 测试步骤

1. **在 Telegram 中启动 Bot**
   ```
   打开 @u_pm_bot
   发送 /start
   如果有配对提示，按提示操作
   ```

2. **将 Bot 拉入群聊**
   ```
   群组 → 添加成员 → @u_pm_bot
   ```

3. **测试别名响应**
   ```
   在群中发送：
   "小智，你好"

   Bot 应该回复
   ```

4. **测试轮询回复**
   ```
   在群中发送：
   "今天天气不错"

   Bot 应该轮流回复（不需要 @）
   ```

5. **测试多人讨论**
   ```
   在群中发送：
   "小智和小李，我们来讨论一下 XXX"

   两个 Bot 应该开始辩论
   ```

## 故障排除

### Bot 不回复消息

1. 检查 Bot 是否已配对
   ```bash
   openclaw channels status --channel telegram
   ```

2. 检查 Bot 隐私模式是否已关闭
   ```
   在 @BotFather 中发送：/setprivacy → 选择 Bot → Disable
   ```

3. 将 Bot 从群组移除并重新拉入

4. 检查网关状态
   ```bash
   openclaw gateway status
   ```

### 配对失败

1. 在 Telegram 中给 Bot 发送 `/start`
2. 查看提示的配对码
3. 手动执行批准命令
   ```bash
   openclaw pairing approve telegram <CODE>
   ```

### 别名不生效

1. 验证别名配置
   ```bash
   python3 -c "import json; print(json.load(open('~/.openclaw/telegram/aliases.json')))"
   ```

2. 重启网关
   ```bash
   systemctl --user restart openclaw-gateway
   ```

### 配置文件错误

运行验证脚本：
```bash
python3 -c "import json; json.load(open('~/.openclaw/openclaw.json'))"
python3 -c "import json; json.load(open('~/.openclaw/telegram/aliases.json'))"
python3 -c "import json; json.load(open('~/.openclaw/memory/telegram-state.json'))"
```

## 查看当前配置

### 查看所有 Bot
```bash
openclaw channels status --channel telegram
```

### 查看所有别名
```bash
python3 -c "
import json
config = json.load(open('~/.openclaw/telegram/aliases.json'))
for alias, info in config['aliases'].items():
    print(f'{alias} → {info[\"botId\"]} ({info[\"agentId\"]})')
"
```

### 查看轮询状态
```bash
python3 -c "
import json
state = json.load(open('~/.openclaw/memory/telegram-state.json'))
print(json.dumps(state, indent=2, ensure_ascii=False))
"
```

## 高级用法

### 跳过配对步骤

如果 Bot 已经配对，可以使用 `--skip-pairing`：

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token 123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id pm \
  --aliases 小智 \
  --role "智能助手" \
  --skip-pairing
```

### 批量配置多个 Bot

创建脚本 `setup-team.sh`：

```bash
#!/bin/bash

echo "正在搭建虚拟团队..."

# Bot 1 - 产品经理
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token <TOKEN1> \
  --agent-id pm \
  --aliases 小王 \
  --role "产品经理"

# Bot 2 - 开发工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --token <TOKEN2> \
  --agent-id dev \
  --aliases 小李 \
  --role "开发工程师"

# Bot 3 - 测试工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --token <TOKEN3> \
  --agent-id test \
  --aliases 小张 \
  --role "测试工程师"

echo "团队搭建完成!"
```

## 相关文件

- 脚本位置：`~/.openclaw/skills/telegram-bot-onboard/onboard.py`
- 主配置：`~/.openclaw/openclaw.json`
- 别名配置：`~/.openclaw/telegram/aliases.json`
- 轮询状态：`~/.openclaw/memory/telegram-state.json`
- Agent 工作区：`~/.openclaw/workspace-{agent_id}/`

## 命令参考

| 命令 | 用途 |
|------|------|
| `openclaw channels add --channel telegram ...` | 注册 Telegram Bot |
| `openclaw pairing pending --channel telegram` | 查看待处理的配对 |
| `openclaw pairing approve telegram <CODE>` | 批准配对 |
| `openclaw channels status --channel telegram` | 查看 Bot 状态 |
| `systemctl --user restart openclaw-gateway` | 重启网关 |

## 更新日志

- 2026-03-01: v1.1.0 - 添加完整的配对流程支持
- 2026-03-01: v1.0.0 - 初始版本发布

---

**作者**: soycodeTrail（豆奶与程序猫）
**版本**: 1.1.0
**许可证**: MIT
