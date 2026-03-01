# Telegram Bot Onboarding Skill for OpenClaw

[![Version](https://img.shields.io/badge/version-1.1.0-blue.svg)](https://github.com/soycodetrail/openclaw-telegram-bot-onboard)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-2026.2.26-orange.svg)](https://github.com/openclaw-ai/openclaw)

> 一键配置 Telegram Bot，自动完成注册、配对、绑定、创建 Agent、设置别名、配置自动回复和轮询！

---

## ✨ 特性

- 🚀 **一键配置** - 一条命令完成所有配置
- 🔗 **自动配对** - 处理 Telegram Bot 配对批准流程
- 🎭 **多别名支持** - 每个 Bot 可以有多个中文别名
- 🔄 **轮询响应** - Bot 们轮流回复，避免同时说话
- 📝 **辩论模式** - Bot 们可以互相讨论/辩论
- 🤖 **自动创建工作区** - 生成 AGENTS.md、IDENTITY.md 等配置文件
- 🔧 **无需手动编辑** - 所有配置文件自动更新

---

## 🚀 快速开始

### 前提条件

1. 已安装 [OpenClaw](https://github.com/openclaw-ai/openclaw)
2. 已创建 Telegram Bot（通过 [@BotFather](https://t.me/BotFather)）
3. 已关闭 Bot 隐私模式（`/setprivacy` → `Disable`）

### 安装

克隆或下载此 skill 到 OpenClaw skills 目录：

```bash
mkdir -p ~/.openclaw/skills
cd ~/.openclaw/skills
# 方式一：直接克隆
git clone https://github.com/soycodetrail/openclaw-telegram-bot-onboard.git telegram-bot-onboard

# 方式二：下载单个文件
wget https://raw.githubusercontent.com/soycodetrail/openclaw-telegram-bot-onboard/main/onboard.py -O ~/.openclaw/skills/telegram-bot-onboard/onboard.py
```

### 使用

运行 onboarding 脚本：

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token 123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id pm \
  --aliases 小智 AI 助手 \
  --role "智能助手，负责日常问答和任务协调"
```

按照提示完成配对，然后将 Bot 拉入 Telegram 群组即可！

---

## 📋 参数说明

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `--bot-id` | ✓ | Telegram Bot 用户名 | `u_pm_bot` |
| `--token` | ✓ | Bot Token | `123456789:ABC...` |
| `--name` | ✗ | Bot 显示名称 | `小智助手` |
| `--agent-id` | ✓ | Agent ID | `pm`, `dev`, `test` |
| `--aliases` | ✓ | 别名列表 | `小智 AI 助手` |
| `--role` | ✓ | 角色描述 | `智能助手，负责...` |
| `--model` | ✗ | AI 模型 | `bailian/qwen3.5-plus` |
| `--skip-pairing` | ✗ | 跳过配对步骤 | |

---

## 🎯 配置示例

### 产品经理 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token <TOKEN> \
  --agent-id pm \
  --aliases 小王 产品经理 豆奶社长 \
  --role "产品经理，负责需求分析和项目规划"
```

### 开发工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --token <TOKEN> \
  --agent-id dev \
  --aliases 小李 码码 程序猫 \
  --role "资深软件开发工程师" \
  --model bailian/qwen3-coder-plus
```

### 测试工程师 Bot

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --token <TOKEN> \
  --agent-id test \
  --aliases 小张 测试员 质检员 \
  --role "测试工程师，负责代码审查和测试"
```

---

## 📊 自动完成的配置

运行脚本后，自动完成以下配置：

| 步骤 | 操作 | 配置文件 |
|------|------|----------|
| 1 | 注册 Bot | `openclaw channels add` |
| 2 | 获取配对码 | `openclaw pairing pending` |
| 3 | 批准配对 | `openclaw pairing approve` |
| 4 | 添加 Agent | `openclaw.json` |
| 5 | 绑定 Bot→Agent | `openclaw.json` |
| 6 | 设置别名 | `aliases.json` |
| 7 | 配置轮询 | `telegram-state.json` |
| 8 | 创建工作区 | `workspace-{id}/` |
| 9 | 重启网关 | `systemctl` |

---

## 🧪 测试

配置完成后，在 Telegram 群组中测试：

### 指定 Bot 回复
```
小智，你好
```

### 自由聊天（轮询回复）
```
今天天气不错
```

### 多人讨论
```
小智和小李，我们来讨论一下这个项目
```

---

## 📁 文件结构

```
telegram-bot-onboard/
├── onboard.py                   # 主脚本
├── SKILL.md                     # Skill 详细文档
├── README.md                    # 快速入门
├── EXAMPLES.md                  # 使用示例
├── USAGE.md                     # 完整用法说明
├── FLOW.md                      # 配置流程图
├── QUICKREF.md                  # 快速参考卡片
└── _meta.json                   # 元数据
```

---

## 🔧 故障排除

### Bot 不回复

1. 检查 Bot 是否已配对
   ```bash
   openclaw channels status --channel telegram
   ```

2. 检查隐私模式是否关闭
   ```
   @BotFather → /setprivacy → 选择 Bot → Disable
   ```

3. 重启网关
   ```bash
   systemctl --user restart openclaw-gateway
   ```

### 配对失败

1. 在 Telegram 中给 Bot 发送 `/start`
2. 查看提示的配对码
3. 手动执行批准命令
   ```bash
   openclaw pairing approve telegram <CODE>
   ```

### 配置文件验证

```bash
python3 -c "import json; json.load(open('~/.openclaw/openclaw.json'))"
python3 -c "import json; json.load(open('~/.openclaw/telegram/aliases.json'))"
python3 -c "import json; json.load(open('~/.openclaw/memory/telegram-state.json'))"
```

---

## 📚 文档

| 文档 | 说明 |
|------|------|
| [README.md](README.md) | 快速入门 |
| [SKILL.md](SKILL.md) | 完整技能文档 |
| [EXAMPLES.md](EXAMPLES.md) | 使用示例大全 |
| [USAGE.md](USAGE.md) | 详细用法说明 |
| [FLOW.md](FLOW.md) | 配置流程图 |
| [QUICKREF.md](QUICKREF.md) | 快速参考卡片 |

---

## 🎓 高级用法

### 批量配置多个 Bot

创建 `setup-team.sh`：

```bash
#!/bin/bash

# 产品经理
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot --token <TOKEN1> \
  --agent-id pm --aliases 小王 --role "产品经理"

# 开发工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot --token <TOKEN2> \
  --agent-id dev --aliases 小李 --role "开发工程师"

# 测试工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot --token <TOKEN3> \
  --agent-id test --aliases 小张 --role "测试工程师"

echo "团队搭建完成!"
```

### 跳过配对步骤

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot --token <TOKEN> \
  --agent-id pm --aliases 小智 --role "智能助手" \
  --skip-pairing
```

---

## 📊 配置对比

| Bot | Agent ID | 别名 | 模型 | 角色 |
|-----|----------|------|------|------|
| @u_pm_bot | pm | 小王、豆奶社长 | qwen3.5-plus | 产品经理 |
| @u_dev_bot | dev | 小李、码码、程序猫 | qwen3-coder-plus | 开发工程师 |
| @u_tester_bot | test | 小张、测试员 | qwen3.5-plus | 测试工程师 |
| @u_designer_bot | design | 小美、设计师 | qwen3.5-plus | UI 设计师 |

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [OpenClaw](https://github.com/openclaw-ai/openclaw) - AI Agent 管理平台
- [Telegram Bot API](https://core.telegram.org/bots/api) - Telegram Bot 接口

---

**作者**: soycodeTrail（豆奶与程序猫）
**版本**: 1.1.0
**最后更新**: 2026-03-01
