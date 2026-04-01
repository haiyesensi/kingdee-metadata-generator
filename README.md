# 金蝶云苍穹元数据自动生成器 v1.0 🚀

> **只需一句话，自动生成金蝶云苍穹元数据（DYM 文件）**  
> 基于标品模板继承机制，智能生成符合平台规范的元数据

---

## 🎯 快速开始

### 第一步：告诉智能体你的需求

**示例 1：生成基础资料**
```
你好，我需要一个"员工档案"的元数据，属于基础资料类型，
开发商是 kdcd，包含以下字段：
- 员工编号（必填，文本，36 位）
- 员工姓名（必填，文本，100 位）
- 所属部门（引用基础资料）
- 入职日期（日期时间）
```

**示例 2：生成业务单据**
```
帮我生成一个"采购订单"的元数据，需要带组织架构，
包含：
- 订单编号（自动生成）
- 供应商（基础资料引用）
- 订单明细（单据体，包含物料、数量、单价）
- 总金额（自动计算）
```

### 第二步：智能体自动生成

智能体会自动：
1. ✅ **选择最佳模板** - 基础资料→`bos_baseorgtpl`，单据→`bos_billorgtpl`
2. ✅ **继承标准结构** - 自动继承标品模板的标准布局
3. ✅ **应用平台规范** - 自动验证命名、标识符等 7 项规范
4. ✅ **生成 DYM 文件** - 完整的表单元数据和实体元数据

### 第三步：查看和使用

生成的 DYM 文件结构完整、符合规范，可以直接导入苍穹平台使用。

---

## ✨ 核心特性

### 🎨 智能模板选择

| 模板类型 | 适用场景 | 推荐度 |
|---------|---------|--------|
| `bos_basetpl` | 简单档案（员工、部门） | ⭐⭐⭐ |
| `bos_baseorgtpl` | 分组织档案（客户、供应商） | ⭐⭐⭐⭐⭐ |
| `bos_basegrouporgtpl` | 分组档案（科目分类） | ⭐⭐⭐⭐ |
| `bos_billorgtpl` | 分组织单据（订单、合同） | ⭐⭐⭐⭐⭐ |
| `bos_billtpl` | 普通单据 | ⭐⭐⭐ |
| `bos_rpttpl` | 统计分析报表 | ⭐⭐⭐ |

### 📐 平台规范保障

完整实现 7 项平台设计器规范：
- ✅ **M1**: 业务对象编码格式（ISV_模块_对象名，≤36 位）
- ✅ **M2**: 控件标识唯一性
- ✅ **M3**: 定制化开发命名前缀（tk_, fk_）
- ✅ **M4**: 禁止使用视图
- ✅ **M5**: 主键一致性
- ✅ **M6**: 名称长度限制（≤24 位）
- ✅ **R1**: 字段标识推荐格式（4-24 位，字母开头）

### 📚 丰富案例库

提供 3 类真实案例参考（`case/` 目录）：
- 📁 **标品模板案例集** - 12 个标准案例
- 📁 **进口清关任务单** - 5029 行复杂业务
- 📁 **成本调整扩展** - 扩展示范

---

## 📊 已实现功能

### ✅ 第一阶段：规则体系（已完成）

- ✅ 完整的元数据结构规则（FormMetadata / EntityMetadata）
- ✅ 继承机制规则（ParentId / InheritPath）
- ✅ 标识符规则（Id / Key / EntityId）
- ✅ XML Schema 规范
- ✅ 9 种核心标品模板集成
- ✅ 7 项平台规范验证
- ✅ 表单元数据与实体元数据关系定义

### 🔄 第二阶段：字段完善（进行中）

- [ ] 字段类型完整映射
- [ ] 字段属性自动生成
- [ ] 数据库表结构同步生成

### 📅 后续计划

- [ ] **第三阶段**：根据需求智能生成字段
- [ ] **第四阶段**：插件自动绑定、界面智能推荐

---

## 📚 文档导航

### 新手入门
- 📘 **[SKILL.md](SKILL.md)** - 完整的元数据生成规则（716 行，核心文档）
- 🚀 **[quick-start.md](quick-start.md)** - 5 分钟快速上手
- 📖 **[template-selection-guide.md](template-selection-guide.md)** - 模板选择指南
- 📄 **[dym-output-format.md](dym-output-format.md)** - DYM 输出格式标准

### 技术参考
- 📐 **[platform-specifications.md](docs/platform-specifications.md)** - 平台规范详解
- 🔗 **[form-entity-relationship.md](docs/form-entity-relationship.md)** - 表单与实体关系
- 💡 **[form-entity-quick-guide.md](docs/form-entity-quick-guide.md)** - 快速理解指南

### 项目信息
- 📁 **[project-structure.md](project-structure.md)** - 项目文件结构
- 🗺️ **[document-navigation.md](document-navigation.md)** - 完整文档索引

---

## 🤝 参与贡献

我们欢迎各种形式的贡献：
- 💡 提供业务场景需求
- 📝 完善元数据规则
- 🧪 测试验证生成的 DYM 文件
- 📚 补充文档和案例
- 💻 参与核心代码开发

### 开发流程

```bash
# 1. Fork 仓库
# 2. Clone 到本地
git clone git@github.com:your-username/AutoMetaGen.git

# 3. 创建开发分支
git checkout -b feature/your-feature-name

# 4. 安装依赖
pip install -r requirements.txt

# 5. 运行测试
pytest tests/
```

### 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
feat: 新增字段类型映射功能
fix: 修复 ParentId 设置错误
docs: 更新快速开始文档
test: 添加单据模板测试用例
refactor: 重构验证逻辑
```

---

## 📞 获取帮助

- 📧 Email: your-email@example.com
- 💬 微信群：扫码加入"金蝶云苍穹元数据生成交流群"
- 🐛 Issue: [GitHub Issues](https://github.com/your-repo/AutoMetaGen/issues)

---

**版本**: v1.0.0  
**许可**: MIT  
**最后更新**: 2026-04-01


