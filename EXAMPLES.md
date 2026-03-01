# Telegram Bot Onboarding - 使用示例

本文档展示如何使用 `telegram-bot-onboard` skill 快速配置新的 Telegram Bot。

---

## 🎬 场景一：添加一个新的产品经理 Bot

### 背景
你创建了一个新的 Telegram Bot `@u_pm_bot`，想让它成为你的"产品经理"，在群里负责需求分析和项目规划。

### 操作步骤

#### 1. 准备信息
- **Bot ID**: `u_pm_bot`
- **Bot Token**: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`（从 @BotFather 获取）
- **Agent ID**: `pm`（自定义，代表产品经理）
- **别名**: `小智`、`AI 助手`、`产品经理`（群里叫的名字）
- **角色**: `智能助手，负责日常问答、需求分析和任务协调`
- **模型**: `bailian/qwen3.5-plus`（默认模型）

#### 2. 运行 Onboarding 脚本

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小智 AI 助手 产品经理 \
  --role "智能助手，负责日常问答、需求分析和任务协调" \
  --model bailian/qwen3.5-plus
```

#### 3. 查看输出

```
============================================================
🤖 Telegram Bot Onboarding
============================================================

配置信息:
  Bot ID:     u_pm_bot
  Agent ID:   pm
  别名：       小智，AI 助手，产品经理
  角色：       智能助手，负责日常问答、需求分析和任务协调
  模型：       bailian/qwen3.5-plus
  工作区：     /home/soycodetrail/.openclaw/workspace-pm

============================================================
步骤 1: 更新 OpenClaw 主配置 - 添加 Agent 'pm'
============================================================
✓ 已添加 Agent 'pm' 到配置
✓ 已添加 Bot 'u_pm_bot' → Agent 'pm' 绑定
✓ 配置已保存到 /home/soycodetrail/.openclaw/openclaw.json

============================================================
步骤 2: 配置别名 - 为 Bot 'u_pm_bot' 设置别名
============================================================
✓ 已添加别名 '小智' → u_pm_bot
✓ 已添加别名 'AI 助手' → u_pm_bot
✓ 已添加别名 '产品经理' → u_pm_bot
✓ 已将 '小智' 添加到辩论参与者
✓ 已将 'AI 助手' 添加到辩论参与者
✓ 已将 '产品经理' 添加到辩论参与者
✓ 别名配置已保存到 /home/soycodetrail/.openclaw/telegram/aliases.json

============================================================
步骤 3: 更新轮询状态配置
============================================================
✓ 已映射别名 '小智' → Agent 'pm'
✓ 已映射别名 'AI 助手' → Agent 'pm'
✓ 已映射别名 '产品经理' → Agent 'pm'
✓ 状态配置已保存到 /home/soycodetrail/.openclaw/memory/telegram-state.json

============================================================
步骤 4: 创建 Agent 工作区 - 'pm'
============================================================
✓ 已创建 AGENTS.md
✓ 已创建 IDENTITY.md
✓ 已创建 SOUL.md
✓ 已创建 TOOLS.md
✓ 已创建 USER.md
✓ 已创建 MEMORY.md
✓ 已创建 HEARTBEAT.md

============================================================
步骤 5: 重启 OpenClaw 网关
============================================================
✓ 网关重启成功

============================================================
🎉 配置完成!
============================================================

配置摘要:
  Bot ID:      u_pm_bot
  Agent ID:    pm
  别名：        小智，AI 助手，产品经理
  工作区：      /home/soycodetrail/.openclaw/workspace-pm
  群组 ID:     -5210849423

下一步:
  1. 将 Bot '@u_pm_bot' 拉入 Telegram 群组
  2. 在群中测试别名响应

测试命令:
  - "小智，你好" - 指定 Bot 回复
  - "今天天气不错" - 轮询回复
```

#### 4. 拉 Bot 进群

在 Telegram 群组中：
1. 点击群组信息
2. 添加成员
3. 搜索 `@u_pm_bot`
4. 完成

#### 5. 测试

在群里发送：
```
小智，介绍一下你自己
```

Bot 应该回复：
```
你好！我是小智，你的智能助手。我负责日常问答、需求分析和任务协调...
```

---

## 🎬 场景二：添加一个开发工程师 Bot

### 背景
你想添加一个专门负责编程的 Bot，帮你写代码、审查代码。

### 命令

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --agent-id dev \
  --aliases 小李 码码 程序猫 \
  --role "资深软件开发工程师，擅长 Python、JavaScript、Go 和系统架构设计" \
  --model bailian/qwen3-coder-plus
```

### 特点
- 使用 `qwen3-coder-plus` 模型（专为编程优化）
- 三个别名：`小李`（亲切）、`码码`（可爱）、`程序猫`（专业）

---

## 🎬 场景三：添加一个测试工程师 Bot

### 背景
你需要一个 Bot 帮你写测试用例、审查代码质量。

### 命令

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --agent-id test \
  --aliases 小张 测试员 质检员 \
  --role "测试工程师，负责代码审查、测试用例设计和质量保障" \
  --model bailian/qwen3.5-plus
```

---

## 🎬 场景四：添加一个 UI 设计师 Bot

### 背景
你想有一个 Bot 帮你设计界面、提供 UI 建议。

### 命令

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --agent-id design \
  --aliases 小美 设计师 UI 达人 \
  --role "UI/UX设计师，负责界面设计、用户体验优化和视觉创意" \
  --model bailian/qwen3.5-plus
```

---

## 🎬 场景五：批量添加多个 Bot

### 背景
你想一次性搭建完整的"虚拟团队"。

### 创建脚本 `setup-team.sh`

```bash
#!/bin/bash

echo "正在搭建虚拟团队..."

# 1. 产品经理
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小王 产品经理 豆奶社长 \
  --role "产品经理，负责需求分析、项目规划和团队协调" \
  --model bailian/qwen3.5-plus

# 2. 开发工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --agent-id dev \
  --aliases 小李 码码 程序猫 \
  --role "资深软件开发工程师，擅长 Python、JavaScript 和系统架构" \
  --model bailian/qwen3-coder-plus

# 3. 测试工程师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --agent-id test \
  --aliases 小张 测试员 质检员 \
  --role "测试工程师，负责代码审查、测试用例设计和质量保障" \
  --model bailian/qwen3.5-plus

# 4. UI 设计师
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --agent-id design \
  --aliases 小美 设计师 UI 达人 \
  --role "UI/UX设计师，负责界面设计、用户体验优化" \
  --model bailian/qwen3.5-plus

echo ""
echo "=========================================="
echo "🎉 虚拟团队搭建完成！"
echo "=========================================="
echo ""
echo "团队成员:"
echo "  - 小王 (产品经理) - @u_pm_bot"
echo "  - 小李 (开发工程师) - @u_dev_bot"
echo "  - 小张 (测试工程师) - @u_tester_bot"
echo "  - 小美 (UI 设计师) - @u_designer_bot"
echo ""
echo "下一步："
echo "  1. 将所有 Bot 拉入 Telegram 群组"
echo "  2. 在群中测试：'小王，介绍一下我们的团队'"
```

### 运行

```bash
chmod +x setup-team.sh
./setup-team.sh
```

---

## 🎬 场景六：让 OpenClaw 自动执行

你可以直接对 OpenClaw 说：

```
请帮我配置一个新的 Telegram Bot：
- Bot ID: u_pm_bot
- Token: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz
- 别名：小智、AI 助手
- 角色：智能助手，负责日常问答
- 模型：qwen3.5-plus
```

OpenClaw 会自动调用 onboarding 脚本完成配置。

---

## 📊 配置对比

| Bot | Agent ID | 别名 | 模型 | 角色 |
|-----|----------|------|------|------|
| @u_pm_bot | pm | 小智、AI 助手、产品经理 | qwen3.5-plus | 智能助手 |
| @u_dev_bot | dev | 小李、码码、程序猫 | qwen3-coder-plus | 开发工程师 |
| @u_tester_bot | test | 小张、测试员、质检员 | qwen3.5-plus | 测试工程师 |
| @u_designer_bot | design | 小美、设计师、UI 达人 | qwen3.5-plus | UI 设计师 |

---

## 🧪 测试命令

配置完成后，在群里测试：

### 指定某人回复
```
小智，介绍一下你自己
小李，写个 Python 函数
小张，帮我设计一个测试用例
小美，这个按钮什么颜色好看？
```

### 自由聊天（轮询回复）
```
今天天气不错
```

### 多人讨论
```
小智和小李，我们来讨论一下这个功能怎么做
```

### 停止讨论
```
停止辩论
```

---

## 📁 生成的文件

每次运行 onboarding 脚本后，会生成以下文件：

```
~/.openclaw/
├── openclaw.json                        # 主配置（已更新）
├── telegram/
│   └── aliases.json                     # 别名配置（已更新）
├── memory/
│   └── telegram-state.json              # 轮询状态（已更新）
├── workspace-pm/                        # 新工作区（以 pm 为例）
│   ├── AGENTS.md
│   ├── IDENTITY.md
│   ├── SOUL.md
│   ├── TOOLS.md
│   ├── USER.md
│   ├── MEMORY.md
│   └── HEARTBEAT.md
└── skills/
    └── telegram-bot-onboard/            # Skill 目录
        ├── onboard.py                   # 主脚本
        ├── SKILL.md                     # Skill 文档
        ├── README.md                    # 快速入门
        └── telegram-bot-onboard.sh      # 快捷脚本
```

---

**最后更新**: 2026-03-01
**作者**: soycodeTrail（豆奶与程序猫）
