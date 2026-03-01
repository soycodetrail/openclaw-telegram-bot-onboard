# Telegram Bot Onboarding Flow

> 完整的 Bot 配置流程图和说明

---

## 📊 完整流程图

```
开始
 │
 ├─────────────────────────────────────────────────────────────┐
 │  步骤 1: 创建 Telegram Bot (用户在 @BotFather 操作)           │
 │  - /newbot                                                  │
 │  - 设置 Bot 名称和用户名                                      │
 │  - 获取 Bot Token                                            │
 └─────────────────────────────────────────────────────────────┘
 │
 ├─────────────────────────────────────────────────────────────┐
 │  步骤 2: 关闭隐私模式 (用户在 @BotFather 操作)                │
 │  - /setprivacy                                              │
 │  - 选择 Bot → Disable                                       │
 └─────────────────────────────────────────────────────────────┘
 │
 ├─────────────────────────────────────────────────────────────┐
 │  步骤 3: 运行 Onboarding 脚本                                │
 │  python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py │
 └─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 1: 注册 Bot                                   │
│  openclaw channels add \                                    │
│    --channel telegram \                                     │
│    --account @bot_id \                                      │
│    --name bot_name \                                        │
│    --bot-token TOKEN                                        │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 2: 获取配对码                                │
│  openclaw pairing pending --channel telegram                │
│  输出：P43VSYCA                                             │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 3: 提示用户配对                              │
│  - 在 Telegram 中给 Bot 发送 /start                           │
│  - 显示配对码                                               │
│  - 等待用户批准                                             │
└─────────────────────────────────────────────────────────────┘
 │
 ▼ (用户操作)
┌─────────────────────────────────────────────────────────────┐
│  用户配对批准                                                │
│  openclaw pairing approve telegram P43VSYCA                 │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 4: 更新 openclaw.json                        │
│  - 添加 Agent 配置                                           │
│  - 添加 Bot→Agent 绑定                                        │
│  - 配置 group-all                                           │
│  - 配置 requireMention: false                              │
│  - 配置 groupPolicy: open                                  │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 5: 更新 aliases.json                        │
│  - 添加别名映射                                             │
│  - 更新辩论参与者                                           │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 6: 更新 telegram-state.json                  │
│  - 初始化轮询计数                                           │
│  - 映射别名到 Agent                                          │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 7: 创建 Agent 工作区                          │
│  - AGENTS.md (别名规则、轮询逻辑)                            │
│  - IDENTITY.md (AI 身份)                                     │
│  - SOUL.md, TOOLS.md, 等                                    │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  脚本执行 - 步骤 8: 重启网关                                 │
│  systemctl --user restart openclaw-gateway                  │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  配置完成!                                                   │
│  - Bot 已注册并配对                                          │
│  - Agent 已创建并绑定                                        │
│  - 别名已配置                                               │
│  - 轮询已设置                                               │
└─────────────────────────────────────────────────────────────┘
 │
 ▼ (用户操作)
┌─────────────────────────────────────────────────────────────┐
│  用户操作 - 拉 Bot 进群                                       │
│  群组 → 添加成员 → @bot_id                                  │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
┌─────────────────────────────────────────────────────────────┐
│  测试                                                        │
│  - "小智，你好" - 指定 Bot 回复                               │
│  - "今天天气不错" - 轮询回复                                 │
│  - "小智和小李，讨论一下" - 多人讨论                         │
└─────────────────────────────────────────────────────────────┘
 │
 ▼
结束
```

---

## 📋 详细步骤说明

### 用户准备阶段

| 步骤 | 操作 | 位置 | 输出 |
|------|------|------|------|
| 1 | 创建 Bot | @BotFather | Bot Token |
| 2 | 关闭隐私模式 | @BotFather | Privacy: Disabled |

### 脚本执行阶段

| 步骤 | 操作 | 命令 | 配置文件 |
|------|------|------|----------|
| 1 | 注册 Bot | `openclaw channels add` | openclaw.json |
| 2 | 获取配对码 | `openclaw pairing pending` | - |
| 3 | 提示配对 | 等待用户操作 | - |
| 4 | 更新配置 | 自动 | openclaw.json |
| 5 | 设置别名 | 自动 | aliases.json |
| 6 | 配置轮询 | 自动 | telegram-state.json |
| 7 | 创建工作区 | 自动 | workspace-{id}/ |
| 8 | 重启网关 | systemctl | - |

### 用户测试阶段

| 步骤 | 操作 | 位置 |
|------|------|------|
| 1 | 启动 Bot | Telegram (@bot_id) |
| 2 | 配对批准 | 终端或 Telegram |
| 3 | 拉 Bot 进群 | Telegram 群组 |
| 4 | 测试功能 | Telegram 群组 |

---

## 🔧 配置文件变更

### openclaw.json

```json
{
  "agents": {
    "list": [
      {
        "id": "pm",
        "workspace": "~/.openclaw/workspace-pm",
        "agentDir": "~/.openclaw/agents/pm/agent"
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
      },
      "accounts": {
        "u_pm_bot": {
          "name": "u_pm_bot",
          "enabled": true,
          "groupPolicy": "open"
        }
      }
    }
  }
}
```

### aliases.json

```json
{
  "aliases": {
    "小智": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答"
    },
    "AI 助手": {
      "botId": "u_pm_bot",
      "agentId": "pm",
      "description": "智能助手，负责日常问答"
    }
  },
  "debateMode": {
    "enabled": true,
    "participants": ["小智", "AI 助手"],
    "maxRounds": 5
  }
}
```

### telegram-state.json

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
    "enabled": true,
    "aliases": {
      "小智": "pm",
      "AI 助手": "pm"
    }
  }
}
```

---

## ✅ 检查清单

### 运行脚本前

- [ ] 已创建 Telegram Bot
- [ ] 已获取 Bot Token
- [ ] 已关闭隐私模式
- [ ] 已确定 Agent ID
- [ ] 已确定别名列表
- [ ] 已确定角色描述

### 运行脚本后

- [ ] Bot 已成功注册
- [ ] Bot 已完成配对
- [ ] Agent 已创建
- [ ] 绑定已配置
- [ ] 别名已设置
- [ ] 工作区已创建
- [ ] 网关已重启

### 测试前

- [ ] Bot 已启动（发送 /start）
- [ ] Bot 已拉入群组
- [ ] 群组 ID 已配置

---

## 🎯 关键命令

```bash
# 注册 Bot
openclaw channels add --channel telegram --account @bot_id --token TOKEN

# 查看待处理配对
openclaw pairing pending --channel telegram

# 批准配对
openclaw pairing approve telegram CODE

# 查看 Bot 状态
openclaw channels status --channel telegram

# 重启网关
systemctl --user restart openclaw-gateway
```

---

## 📁 生成的文件

```
~/.openclaw/
├── openclaw.json                        # ✓ 已更新
├── telegram/
│   └── aliases.json                     # ✓ 已更新
├── memory/
│   └── telegram-state.json              # ✓ 已更新
├── workspace-pm/                        # ✓ 已创建
│   ├── AGENTS.md
│   ├── IDENTITY.md
│   ├── SOUL.md
│   ├── TOOLS.md
│   ├── USER.md
│   ├── MEMORY.md
│   └── HEARTBEAT.md
└── skills/
    └── telegram-bot-onboard/
        ├── onboard.py                   # 主脚本
        ├── SKILL.md                     # 技能文档
        ├── README.md                    # 快速入门
        └── ...
```

---

*文档版本：1.1.0*
*最后更新：2026-03-01*
*作者：soycodeTrail（豆奶与程序猫）*
