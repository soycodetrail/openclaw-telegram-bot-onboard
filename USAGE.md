# Telegram Bot 自动化配置 Skill - 完整文档

> 只需一条命令，自动完成 Telegram Bot 的所有配置！

---

## 📖 概述

这个 Skill 用于自动化配置新的 Telegram Bot，使其加入 OpenClaw 多 Agent 系统。

### 解决的问题

以前配置一个新 Bot 需要：
1. ✅ 手动编辑 `openclaw.json` 添加 Agent
2. ✅ 手动编辑 `openclaw.json` 添加绑定
3. ✅ 手动编辑 `aliases.json` 添加别名
4. ✅ 手动编辑 `telegram-state.json` 更新轮询
5. ✅ 创建 Agent 工作区目录和文件
6. ✅ 编写 `AGENTS.md` 配置别名规则
7. ✅ 重启网关服务

现在只需要：
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小智 AI 助手 \
  --role "智能助手"
```

**一条命令，全部搞定！**

---

## 🚀 快速开始

### 前提条件

1. 已安装 OpenClaw
2. 已创建 Telegram Bot（通过 @BotFather）
3. 已关闭 Bot 隐私模式（`/setprivacy` → `Disable`）

### 基本用法

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id <Bot ID> \
  --agent-id <Agent ID> \
  --aliases <别名 1> <别名 2> ... \
  --role "<角色描述>" \
  --model <AI 模型（可选）>
```

### 参数说明

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `--bot-id` | ✓ | Telegram Bot 用户名（不含@） | `u_pm_bot` |
| `--agent-id` | ✓ | Agent 内部标识符 | `pm`, `dev`, `test` |
| `--aliases` | ✓ | 别名列表（至少 1 个） | `小智 AI 助手` |
| `--role` | ✓ | 角色描述 | `智能助手，负责...` |
| `--model` | ✗ | AI 模型 | `bailian/qwen3.5-plus` |
| `--workspace` | ✗ | 工作区路径 | `~/.openclaw/workspace-pm` |

---

## 📋 配置示例

### 示例 1：产品经理 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小王 产品经理 豆奶社长 \
  --role "产品经理，负责需求分析、项目规划和团队协调" \
  --model bailian/qwen3.5-plus
```

### 示例 2：开发工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --agent-id dev \
  --aliases 小李 码码 程序猫 \
  --role "资深软件开发工程师，擅长 Python、JavaScript 和系统架构" \
  --model bailian/qwen3-coder-plus
```

### 示例 3：测试工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --agent-id test \
  --aliases 小张 测试员 质检员 \
  --role "测试工程师，负责代码审查、测试用例设计和质量保障" \
  --model bailian/qwen3.5-plus
```

### 示例 4：UI 设计师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --agent-id design \
  --aliases 小美 设计师 UI 达人 \
  --role "UI/UX设计师，负责界面设计、用户体验优化" \
  --model bailian/qwen3.5-plus
```

---

## 🎯 自动化配置内容

运行 onboarding 脚本后，会自动完成以下配置：

### 1. 更新 openclaw.json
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
  ],
  "messages": {
    "ackReactionScope": "group-all"
  },
  "channels": {
    "telegram": {
      "groups": {
        "-5210849423": {
          "requireMention": false
        }
      }
    }
  }
}
```

### 2. 更新 aliases.json
```json
{
  "aliases": {
    "小智": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答、需求分析和任务协调"
    },
    "AI 助手": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答、需求分析和任务协调"
    }
  },
  "debateMode": {
    "enabled": true,
    "participants": ["小智", "AI 助手"],
    "maxRounds": 5
  }
}
```

### 3. 更新 telegram-state.json
```json
{
  "telegram": {
    "groupChat": {
      "-5210849423": {
        "lastResponder": null,
        "lastResponseAt": null,
        "responseCount": {
          "pm": 0
        }
      }
    }
  },
  "aliasSystem": {
    "aliases": {
      "小智": "pm",
      "AI 助手": "pm"
    }
  }
}
```

### 4. 创建 Agent 工作区

创建以下文件：
- `AGENTS.md` - Agent 配置（别名规则、轮询逻辑）
- `IDENTITY.md` - AI 身份定义
- `SOUL.md` - 核心职责
- `TOOLS.md` - 工具说明
- `USER.md` - 用户信息
- `MEMORY.md` - 长期记忆
- `HEARTBEAT.md` - 心跳任务

---

## 🧪 测试

### 步骤 1：将 Bot 拉入群聊

在 Telegram 中：
1. 打开群组
2. 点击群组信息
3. 添加成员
4. 搜索 `@<bot_id>`
5. 完成

### 步骤 2：测试别名响应

```
小智，你好
```

### 步骤 3：测试轮询回复

```
今天天气不错
```

### 步骤 4：测试多人讨论

```
小智和小李，我们来讨论一下这个功能
```

---

## 🔧 故障排除

### Bot 不回复

1. 检查隐私模式是否关闭
   ```
   @BotFather → /setprivacy → 选择 Bot → Disable
   ```

2. 将 Bot 从群组移除并重新拉入

3. 检查网关状态
   ```bash
   openclaw gateway status
   ```

4. 重启网关
   ```bash
   systemctl --user restart openclaw-gateway
   ```

### 别名不生效

1. 验证配置
   ```bash
   python3 -c "import json; print(json.load(open('~/.openclaw/telegram/aliases.json')))"
   ```

2. 重启网关

### 配置文件错误

```bash
# 验证 openclaw.json
python3 -c "import json; json.load(open('~/.openclaw/openclaw.json'))"

# 验证 aliases.json
python3 -c "import json; json.load(open('~/.openclaw/telegram/aliases.json'))"

# 验证 telegram-state.json
python3 -c "import json; json.load(open('~/.openclaw/memory/telegram-state.json'))"
```

---

## 📁 文件结构

```
~/.openclaw/skills/telegram-bot-onboard/
├── onboard.py                              # 主脚本
├── telegram-bot-onboard.sh                 # 快捷脚本
├── SKILL.md                                # Skill 文档
├── README.md                               # 快速入门
├── EXAMPLES.md                             # 使用示例
├── USAGE.md                                # 本文档
└── _meta.json                              # 元数据
```

---

## 🎓 高级用法

### 自定义工作区路径

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小智 \
  --role "智能助手" \
  --workspace /custom/path/workspace-pm
```

### 使用快捷脚本

```bash
# 添加执行权限
chmod +x ~/.openclaw/skills/telegram-bot-onboard/telegram-bot-onboard.sh

# 使用脚本
~/.openclaw/skills/telegram-bot-onboard/telegram-bot-onboard.sh \
  u_pm_bot pm "小智 AI 助手" "智能助手"
```

### 批量配置

创建 `setup-team.sh`：
```bash
#!/bin/bash

# 产品经理
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小王 \
  --role "产品经理"

# 开发工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --agent-id dev \
  --aliases 小李 \
  --role "开发工程师"

# 测试工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --agent-id test \
  --aliases 小张 \
  --role "测试工程师"

echo "团队搭建完成！"
```

---

## 📊 配置检查清单

运行以下命令检查配置：

```bash
# 查看所有 Bot
python3 -c "
import json
config = json.load(open('~/.openclaw/openclaw.json'))
for b in config['channels']['telegram']['accounts'].keys():
    print(f'  - {b}')
"

# 查看所有别名
python3 -c "
import json
config = json.load(open('~/.openclaw/telegram/aliases.json'))
for alias, info in config['aliases'].items():
    print(f'{alias} → {info[\"botId\"]} ({info[\"agentId\"]})')
"

# 查看轮询状态
python3 -c "
import json
state = json.load(open('~/.openclaw/memory/telegram-state.json'))
print(json.dumps(state, indent=2, ensure_ascii=False))
"
```

---

## 🔄 更新日志

### v1.0.0 (2026-03-01)
- ✅ 初始版本发布
- ✅ 支持自动创建 Agent
- ✅ 支持多别名配置
- ✅ 支持轮询响应模式
- ✅ 自动重启网关
- ✅ 自动生成 Agent 工作区

---

## 📚 相关文档

- [README.md](./README.md) - 快速入门
- [EXAMPLES.md](./EXAMPLES.md) - 使用示例
- [SKILL.md](./SKILL.md) - Skill 详细文档
- [SHARE_GUIDE.md](../../telegram/SHARE_GUIDE.md) - 分享文章
- [CONFIG_GUIDE.md](../../telegram/CONFIG_GUIDE.md) - 配置指南

---

## 💬 反馈与建议

如有问题或建议，欢迎反馈！

---

**作者**: soycodeTrail（豆奶与程序猫）
**版本**: 1.0.0
**许可证**: MIT
**最后更新**: 2026-03-01
