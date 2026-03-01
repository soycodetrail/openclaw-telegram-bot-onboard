# Telegram Bot Onboarding - 快速参考卡

> 一张纸搞定所有配置！

---

## 🚀 一行命令

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py --bot-id <BotID> --agent-id <AgentID> --aliases <别名 1> <别名 2> --role "<角色>" --model <模型>
```

---

## 📋 常用模板

### 产品经理
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --agent-id pm \
  --aliases 小王 产品经理 \
  --role "产品经理，负责需求分析和项目规划"
```

### 开发工程师
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_dev_bot \
  --agent-id dev \
  --aliases 小李 码码 \
  --role "开发工程师，擅长 Python 和系统架构" \
  --model bailian/qwen3-coder-plus
```

### 测试工程师
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_tester_bot \
  --agent-id test \
  --aliases 小张 测试员 \
  --role "测试工程师，负责代码审查和测试"
```

### UI 设计师
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --agent-id design \
  --aliases 小美 设计师 \
  --role "UI 设计师，负责界面和用户体验"
```

---

## ✅ 配置后测试

```bash
# 1. 拉 Bot 进群（Telegram 手动操作）

# 2. 测试别名
在群里发送：<别名>，你好

# 3. 测试轮询
在群里发送：今天天气不错

# 4. 测试讨论
在群里发送：<别名 1> 和 <别名 2>，讨论一下 XXX
```

---

## 🔧 故障排除

```bash
# 检查配置
python3 -c "import json; json.load(open('~/.openclaw/openclaw.json'))"
python3 -c "import json; json.load(open('~/.openclaw/telegram/aliases.json'))"

# 重启网关
systemctl --user restart openclaw-gateway

# 查看状态
openclaw gateway status
```

---

## 📁 文件位置

| 文件 | 位置 |
|------|------|
| 脚本 | `~/.openclaw/skills/telegram-bot-onboard/onboard.py` |
| 主配置 | `~/.openclaw/openclaw.json` |
| 别名 | `~/.openclaw/telegram/aliases.json` |
| 轮询 | `~/.openclaw/memory/telegram-state.json` |
| 工作区 | `~/.openclaw/workspace-<agent_id>/` |

---

## 💡 提示

1. **Bot Token** 从 @BotFather 获取
2. **隐私模式** 必须关闭（`/setprivacy` → `Disable`）
3. **别名** 可以是中文，支持多个
4. **模型** 不指定默认用 `qwen3.5-plus`
5. **配置后** 记得拉 Bot 进群

---

**作者**: soycodeTrail（豆奶与程序猫）
**打印这张纸，贴在电脑旁边！** 📌
