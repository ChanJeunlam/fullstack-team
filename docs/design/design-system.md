# 设计系统 - 实验室管理系统

## 视觉风格定位

专业、简洁、高效。采用 B 端管理系统风格，强调信息密度和操作效率。

## 色彩系统

### 主色调
- **Primary**: `#2563EB` (Blue-600) - 主按钮、选中状态、强调元素
- **Primary Hover**: `#1D4ED8` (Blue-700)

### 语义色
- **Success**: `#10B981` (Emerald-500) - 可用设备、审批通过
- **Warning**: `#F59E0B` (Amber-500) - 待审批、维护中
- **Error**: `#EF4444` (Red-500) - 冲突、错误、拒绝
- **Info**: `#3B82F6` (Blue-500) - 信息提示

### 中性色
- **Background**: `#F9FAFB` (Gray-50)
- **Surface**: `#FFFFFF` (White)
- **Border**: `#E5E7EB` (Gray-200)
- **Text Primary**: `#111827` (Gray-900)
- **Text Secondary**: `#6B7280` (Gray-500)
- **Text Tertiary**: `#9CA3AF` (Gray-400)

## 排版

### 字体
- **主字体**: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif
- **等宽字体**: 'SF Mono', 'Fira Code', 'JetBrains Mono', Consolas, monospace

### 字号层级
- **H1**: 32px / 1.2 - 页面标题
- **H2**: 24px / 1.3 - 区块标题
- **H3**: 18px / 1.4 - 卡片标题
- **Body Large**: 16px / 1.5 - 正文大
- **Body**: 14px / 1.5 - 正文（默认）
- **Small**: 12px / 1.5 - 辅助信息
- **Tiny**: 11px / 1.5 - 标签、时间戳

## 间距系统

基础单位：**4px**

| Spacing | Value | Usage |
|---------|-------|-------|
| `xs`    | 4px   | 紧密元素间距 |
| `sm`    | 8px   | 图标与文字 |
| `md`    | 16px  | 区块间距（默认） |
| `lg`    | 24px  | 卡片内边距 |
| `xl`    | 32px  | 页面区块间距 |
| `2xl`   | 48px  | 页面边距 |

## 组件规范

### 设备状态标签
- **可用** (available): Success + 绿色圆点
- **使用中** (in_use): Warning + 橙色圆点
- **维护中** (maintenance): Error + 红色圆点

### 预约状态徽章
- **待审批** (pending): 灰色
- **已批准** (approved): 蓝色
- **已拒绝** (rejected): 红色
- **进行中** (in_progress): 绿色
- **已完成** (completed): 成功色
- **已取消** (cancelled): 次要色

### 按钮风格
- **主按钮**: Primary 色背景，白色文字，8px 圆角
- **次要按钮**: 白色背景，Primary 色边框，Primary 色文字
- **危险按钮**: Error 色背景，白色文字

## 响应式断点

- **Mobile**: < 640px
- **Tablet**: 640px - 1024px
- **Desktop**: > 1024px

---

*此文件由 design agent 维护*
