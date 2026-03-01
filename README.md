# Telegram Bot Onboarding - 快速入门

> 5 步完成 Telegram Bot 配置，无需手动编辑配置文件！

---

## 🚀 完整流程（5 分钟搞定）

### 步骤 1：创建 Telegram Bot

在 Telegram 中打开 **@BotFather**：

```
/newbot
输入 Bot 名称：小智助手
输入 Bot 用户名：u_pm_bot
复制 Bot Token：123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

### 步骤 2：关闭隐私模式

在 @BotFather 中：

```
/setprivacy
选择 Bot：@u_pm_bot
发送：Disable
```

### 步骤 3：运行 Onboarding 脚本

```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_pm_bot \
  --token 123456789:ABCdefGHIjklMNOpqrsTUVwxyz \
  --agent-id pm \
  --aliases 小智 AI 助手 \
  --role "智能助手，负责日常问答和任务协调"
```

### 步骤 4：配对 Bot

脚本会提示你进行配对：

1. 在 Telegram 中打开 `@u_pm_bot`
2. 发送 `/start`
3. 如果显示配对码，按提示执行命令批准
4. 配对完成后，在终端按回车继续

### 步骤 5：拉 Bot 进群

在 Telegram 群组中：
```
添加成员 → 选择 @u_pm_bot
```

---

## ✨ 配置完成！

现在你可以在群里：

### 指定 Bot 回复
```
小智，今天天气怎么样？
AI 助手，帮我查一下...
```

### 自由聊天（轮询回复）
```
今天天气不错
```

### 多人讨论
```
小智和小李，我们来讨论一下...
```

---

## 📋 常用配置示例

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
  --role "资深软件开发工程师，擅长 Python 和系统架构" \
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

### UI 设计师 Bot
```bash
python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
  --bot-id u_designer_bot \
  --token <TOKEN> \
  --agent-id design \
  --aliases 小美 设计师 UI 达人 \
  --role "UI 设计师，负责界面和用户体验"
```

---

## 🔧 故障排除

### Q: Bot 不回复怎么办？

1. 检查 Bot 是否已配对
   ```bash
   openclaw channels status --channel telegram
   ```

2. 检查隐私模式是否关闭（@BotFather → `/setprivacy` → `Disable`）

3. 重启网关
   ```bash
   systemctl --user restart openclaw-gateway
   ```

### Q: 配对失败怎么办？

1. 在 Telegram 中给 Bot 发送 `/start`
2. 查看提示的配对码
3. 手动执行批准命令
   ```bash
   openclaw pairing approve telegram <CODE>
   ```

### Q: 如何查看配置状态？

```bash
# 查看所有 Bot
openclaw channels status --channel telegram

# 查看所有别名
python3 -c "
import json
config = json.load(open('~/.openclaw/telegram/aliases.json'))
for alias, info in config['aliases'].items():
    print(f'{alias} → {info[\"botId\"]}')
"
```

---

## 📝 你需要准备的信息

运行脚本前，准备好以下信息：

| 信息 | 说明 | 示例 |
|------|------|------|
| **Bot ID** | Telegram Bot 用户名（不含@） | `u_pm_bot` |
| **Bot Token** | BotFather 给的 Token | `123456789:ABC...` |
| **Agent ID** | 内部标识符（英文） | `pm`, `dev`, `test` |
| **别名** | 群里叫的名字（中文优先） | `小智 AI 助手` |
| **角色** | 职责描述（帮助 AI 理解） | `智能助手，负责...` |
| **模型** | AI 模型（可选） | `bailian/qwen3.5-plus` |

---

## 🎯 脚本自动完成的事情

运行一次脚本，自动完成：

- ✅ 使用 `openclaw channels add` 注册 Bot
- ✅ 处理配对批准流程
- ✅ 创建 Agent 配置
- ✅ 绑定 Bot 到 Agent
- ✅ 设置多个别名
- ✅ 配置自动回复（无需@）
- ✅ 配置轮询响应（轮流回复）
- ✅ 配置辩论模式
- ✅ 创建 Agent 工作区
- ✅ 重启网关服务

---

## 📚 详细文档

- [SKILL.md](./SKILL.md) - 完整技能文档
- [EXAMPLES.md](./EXAMPLES.md) - 使用示例大全
- [USAGE.md](./USAGE.md) - 详细用法说明
- [QUICKREF.md](./QUICKREF.md) - 快速参考卡片

---

**最后更新**: 2026-03-01
**版本**: 1.1.0
**作者**: soycodeTrail（豆奶与程序猫）
