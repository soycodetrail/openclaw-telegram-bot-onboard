# Telegram Bot Onboarding Skill - 完整总结

> 这是用于 GitHub 开源发布的完整 skill 总结文档

---

## 📦 项目概述

**项目名称**: Telegram Bot Onboarding Skill for OpenClaw

**版本**: 1.1.0

**用途**: 一键配置 Telegram Bot，自动完成注册、配对、绑定、创建 Agent、设置别名、配置自动回复和轮询

---

## 🎯 解决的问题

### 以前配置一个新 Bot 需要：

1. 手动执行 `openclaw channels add` 注册 Bot
2. 手动执行 `openclaw pairing pending` 获取配对码
3. 手动执行 `openclaw pairing approve` 批准配对
4. 手动编辑 `openclaw.json` 添加 Agent 配置
5. 手动编辑 `openclaw.json` 添加 Bot→Agent 绑定
6. 手动编辑 `aliases.json` 添加别名
7. 手动编辑 `telegram-state.json` 更新轮询状态
8. 手动创建 Agent 工作区目录和文件
9. 手动编写 `AGENTS.md` 配置别名规则
10. 手动重启网关服务

**总共需要 10+ 个步骤，容易出错！**

### 现在只需要：

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token <TOKEN> \
  --agent-id pm \
  --aliases 小智 AI 助手 \
  --role "智能助手"
```

**一条命令，全部搞定！**

---

## 📁 完整文件列表

```
telegram-bot-onboard/
├── onboard.py                      # 主脚本（自动化配置）
├── _meta.json                      # Skill 元数据
├── SKILL.md                        # Skill 详细文档
├── README.md                       # 快速入门指南
├── EXAMPLES.md                     # 使用示例大全
├── USAGE.md                        # 完整用法说明
├── FLOW.md                         # 配置流程图
├── QUICKREF.md                     # 快速参考卡片
├── GITHUB_README.md                # GitHub 发布文档
└── TELEGRAM_BOT_ONBOARDING_SUMMARY.md  # 本文档
```

---

## 🚀 核心功能

### 1. 自动注册 Bot

执行 `openclaw channels add` 命令：

```bash
openclaw channels add \
  --channel telegram \
  --account @u_pm_bot \
  --name 小智助手 \
  --bot-token <TOKEN>
```

### 2. 自动处理配对

- 获取配对码：`openclaw pairing pending`
- 提示用户配对
- 自动批准：`openclaw pairing approve telegram <CODE>`

### 3. 自动配置 Agent

更新 `openclaw.json`：
- 添加 Agent 到 `agents.list`
- 添加 Bot→Agent 绑定到 `bindings`
- 配置 `ackReactionScope: "group-all"`
- 配置群组 `requireMention: false`
- 配置 Bot 账户 `groupPolicy: "open"`

### 4. 自动设置别名

更新 `aliases.json`：
- 添加多个别名映射
- 更新辩论参与者列表

### 5. 自动配置轮询

更新 `telegram-state.json`：
- 初始化轮询计数
- 映射别名到 Agent ID
- 更新辩论模式配置

### 6. 自动创建工作区

创建以下文件：
- `AGENTS.md` - 别名规则和轮询逻辑
- `IDENTITY.md` - AI 身份定义
- `SOUL.md`, `TOOLS.md`, `USER.md`, `MEMORY.md`, `HEARTBEAT.md`

### 7. 自动重启网关

执行 `systemctl --user restart openclaw-gateway`

---

## 📊 配置文件变更示例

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
  },
  "debateMode": {
    "enabled": true,
    "participants": ["小智", "AI 助手"],
    "maxRounds": 5,
    "active": false
  }
}
```

---

## 🎯 使用场景

### 场景 1：添加单个 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token <TOKEN> \
  --agent-id pm \
  --aliases 小智 \
  --role "智能助手"
```

### 场景 2：批量添加团队

```bash
#!/bin/bash
# setup-team.sh

python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot --token <TOKEN1> \
  --agent-id pm --aliases 小王 --role "产品经理"

python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot --token <TOKEN2> \
  --agent-id dev --aliases 小李 --role "开发工程师"

python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot --token <TOKEN3> \
  --agent-id test --aliases 小张 --role "测试工程师"

echo "团队搭建完成!"
```

### 场景 3：让 OpenClaw 自动执行

直接对 OpenClaw 说：

```
请帮我配置一个新的 Telegram Bot：
- Bot ID: u_pm_bot
- Token: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz
- 别名：小智、AI 助手
- 角色：智能助手，负责日常问答
- 模型：qwen3.5-plus
```

---

## 🧪 测试验证

### 1. 检查配置

```bash
# 查看 Bot 状态
openclaw channels status --channel telegram

# 查看别名配置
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

### 2. Telegram 测试

在群组中发送：

```
小智，你好              # 指定 Bot 回复
今天天气不错            # 轮询回复
小智和小李，讨论一下    # 多人讨论
停止辩论               # 停止讨论
```

---

## 🔧 故障排除命令

```bash
# 验证配置文件
python3 -c "import json; json.load(open('~/.openclaw/openclaw.json'))"
python3 -c "import json; json.load(open('~/.openclaw/telegram/aliases.json'))"
python3 -c "import json; json.load(open('~/.openclaw/memory/telegram-state.json'))"

# 检查网关状态
openclaw gateway status

# 重启网关
systemctl --user restart openclaw-gateway

# 查看日志
tail -f /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log
```

---

## 📚 文档导航

| 文档 | 用途 | 适合人群 |
|------|------|----------|
| [README.md](./README.md) | 3 分钟快速入门 | 新手用户 |
| [SKILL.md](./SKILL.md) | 完整技能文档 | 所有用户 |
| [EXAMPLES.md](./EXAMPLES.md) | 6 个实际场景示例 | 参考用例 |
| [USAGE.md](./USAGE.md) | 详细用法说明 | 高级用户 |
| [FLOW.md](./FLOW.md) | 配置流程图 | 理解原理 |
| [QUICKREF.md](./QUICKREF.md) | 快速参考卡片 | 日常查询 |
| [GITHUB_README.md](./GITHUB_README.md) | GitHub 发布文档 | 开源贡献 |

---

## 🎉 总结

### 核心价值

- ✅ **节省时间** - 从 30 分钟手工操作缩短到 3 分钟一键完成
- ✅ **减少错误** - 自动化避免手动编辑配置文件的错误
- ✅ **易于复用** - 可以无限次配置新的 Bot
- ✅ **文档完善** - 8 份文档覆盖所有使用场景

### 适合开源

- ✅ 代码结构清晰
- ✅ 文档完整详细
- ✅ 注释充分
- ✅ 有完整的错误处理
- ✅ 有完善的故障排除指南

---

## 🚀 下一步

1. 将 skill 发布到 GitHub
2. 添加到 OpenClaw 官方 skill 列表
3. 收集用户反馈持续改进
4. 添加更多功能（如批量配置 GUI）

---

**版本**: 1.1.0
**最后更新**: 2026-03-01
**作者**: soycodeTrail（豆奶与程序猫）
**许可证**: MIT
