# 🔒 安全说明 - Axon Reporting API Skill

## 重要声明

**您的API密钥是绝对安全的！**

本技能包**不包含**任何用户的API密钥。所有代码和配置文件中都只使用占位符或从环境变量读取。

## 安全措施

### 1. ✅ 无硬编码密钥
- 所有代码中都没有硬编码的API密钥
- 配置文件只包含示例占位符
- 安装脚本会提示用户输入自己的API密钥

### 2. ✅ 环境变量优先
技能设计为从环境变量读取API密钥：
```bash
export AXON_API_KEY="your_api_key_here"
```

### 3. ✅ 安全的配置示例
`config.example.py` 文件只包含占位符：
```python
AXON_API_KEY = "your_reporting_key_here"  # 这只是示例，不是真实密钥
```

### 4. ✅ 安装脚本安全
安装脚本会：
- 询问用户输入API密钥
- 将密钥添加到用户的环境变量文件
- **不会**将密钥写入任何代码文件

### 5. ✅ 代码审查
所有发布的代码都经过审查，确保：
- 无敏感信息泄露
- 使用安全的API调用方式
- 遵循最佳安全实践

## 已删除的文件

在技能开发过程中，我们创建了一些测试文件。**所有包含真实API密钥的测试文件都已被永久删除**：

```
已删除的文件列表：
- axon_analysis_45days.py
- axon_real_query.py  
- direct_axon_query.py
- execute_axon_query.py
- final_axon_analysis.py
- final_working_query.py
- simple_axon_query.py
- simplified_axon_query.py
- test_api_key.py
- test_axon_api.py
- test_axon_api_v2.py
- test_axon_simple.py
- test_with_correct_params.py
- simple_excel_converter.py
- convert_to_excel.py
```

## 如何安全使用

### 1. 设置环境变量（推荐）
```bash
# 临时设置（当前会话有效）
export AXON_API_KEY="your_api_key_here"

# 永久设置（添加到shell配置文件）
echo 'export AXON_API_KEY="your_api_key_here"' >> ~/.zshrc
source ~/.zshrc
```

### 2. 使用配置文件（可选）
```bash
# 复制示例配置
cp config.example.py config.py

# 编辑config.py，填入您的真实密钥
# 注意：确保config.py不被提交到版本控制
```

### 3. 安全注意事项
1. **不要**将真实API密钥提交到git
2. **不要**在公共代码中硬编码密钥
3. **定期**轮换API密钥
4. **使用**只读权限的API密钥
5. **监控**API使用情况

## 验证方法

您可以验证技能包的安全性：

### 1. 检查所有文件
```bash
# 检查是否包含真实API密钥
cd ~/.openclaw/workspace/skills/axon-reporting-api
# 检查真实密钥模式（示例，替换为您的密钥模式）
# grep -r "YOUR_API_KEY_PATTERN" .  # 应该无结果
grep -r "your_reporting_key_here" .  # 应该只显示占位符
```

### 2. 查看配置文件
```bash
# 查看config.example.py
cat config.example.py | grep -A2 -B2 "API_KEY"
# 应该只显示占位符 "your_reporting_key_here"
```

### 3. 检查安装脚本
```bash
# 查看安装脚本如何处理API密钥
grep -n "API_KEY" install.sh
# 应该显示环境变量设置，而不是硬编码密钥
```

## 如果发现安全问题

如果您发现任何安全问题：

1. **立即**联系技能作者
2. **不要**在公开渠道讨论
3. **提供**详细的问题描述
4. **等待**安全修复

## 联系方式

如有安全问题，请联系：
- **作者**: Master Karl
- **邮箱**: your-email@example.com
- **紧急**: 通过安全渠道联系

## 最后确认

**再次确认**：本技能包发布版本（v1.0.0）中不包含任何用户的真实API密钥。所有密钥管理都遵循最佳安全实践。

---

*安全第一，数据保护是我们的首要任务。* 🔒