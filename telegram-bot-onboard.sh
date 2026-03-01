#!/bin/bash
# Telegram Bot Onboarding - 快捷脚本
# 使用示例：
#   ./telegram-bot-onboard.sh u_pm_bot pm "小智 AI 助手" "智能助手" bailian/qwen3.5-plus

if [ $# -lt 4 ]; then
    echo "用法：$0 <bot-id> <agent-id> <aliases> <role> [model]"
    echo ""
    echo "参数:"
    echo "  bot-id    - Telegram Bot ID (如 u_pm_bot)"
    echo "  agent-id  - Agent ID (如 pm)"
    echo "  aliases   - 别名列表，用空格分隔 (如 '小智 AI 助手')"
    echo "  role      - 角色描述 (如 '智能助手')"
    echo "  model     - AI 模型 (可选，默认：bailian/qwen3.5-plus)"
    echo ""
    echo "示例:"
    echo "  $0 u_pm_bot pm '小智 AI 助手' '智能助手'"
    echo "  $0 u_dev_bot dev '小李 码码 程序猫' '技术开发工程师' bailian/qwen3-coder-plus"
    exit 1
fi

BOT_ID=$1
AGENT_ID=$2
ALIASES=$3
ROLE=$4
MODEL=${5:-bailian/qwen3.5-plus}

# 转换别名为数组
IFS=' ' read -ra ALIAS_ARRAY <<< "$ALIASES"

# 构建 python 参数
ALIAS_ARGS=""
for alias in "${ALIAS_ARRAY[@]}"; do
    ALIAS_ARGS="$ALIAS_ARGS --alias $alias"
done

echo "正在配置 Telegram Bot..."
echo "  Bot ID:    $BOT_ID"
echo "  Agent ID:  $AGENT_ID"
echo "  别名：     $ALIASES"
echo "  角色：     $ROLE"
echo "  模型：     $MODEL"
echo ""

python3 ~/.openclaw/skills/telegram-bot-onboard/onboard.py \
    --bot-id "$BOT_ID" \
    --agent-id "$AGENT_ID" \
    --aliases ${ALIAS_ARRAY[@]} \
    --role "$ROLE" \
    --model "$MODEL"

echo ""
echo "配置完成！请将 Bot @$BOT_ID 拉入 Telegram 群组进行测试。"
