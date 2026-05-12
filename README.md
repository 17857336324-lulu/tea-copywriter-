# 小红书茶文化文案生成器

输入茶文化主题，自动生成小红书风格文案。

## 快速开始

### 1. 获取通义千问 API Key

访问 [https://dashscope.console.aliyun.com/](https://dashscope.console.aliyun.com/)
注册阿里云账号 → 创建 API Key（免费额度够用）

### 2. 配置

```bash
cp .env.example .env
# 编辑 .env，填入你的 DASHSCOPE_API_KEY
```

### 3. 运行

```bash
python3 main.py
```

输入你的需求，例如：
```
写一篇关于西湖龙井的小红书文案，要吸引年轻人
```
