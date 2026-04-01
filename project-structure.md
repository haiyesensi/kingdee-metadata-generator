# 金蝶云苍穹元数据自动生成器 - 项目结构

```
AutoMetaGen/
│
├── 📘 SKILL.md                           # 【核心】技能核心文档（700+ 行元数据规则）⭐
├── 📄 README.md                          # 项目主文档（当前版本 v1.0）
├── 📄 requirements.txt                   # Python 依赖包
├── 📄 LICENSE                            # 开源协议
│
├── 📁 case/                              # 【重要】标准 DYM 输出案例库
│   ├── imsc-kdcd_case-dm/               # 标品模板案例集（12 个案例）
│   ├── kdcd_impclearance/               # 进口清关任务单（真实业务）
│   └── kdcd_pcs_costadjustme_ext/       # 成本调整扩展
│
├── 📁 docs/                              # 技术文档库
│   ├── platform-specifications.md       # 平台设计器规范（7 项）
│   ├── form-entity-relationship.md      # 表单与实体元数据关系深度分析
│   ├── form-entity-quick-guide.md       # 表单与实体快速理解指南
│   ├── template-analysis-report.md      # 标品模板分析报告
│   └── discovery-report.md              # 数据库发现报告
│
├── 📁 src/                               # 源代码目录（待创建）
│   ├── __init__.py
│   ├── generator.py                     # 元数据生成器核心类
│   ├── validator.py                     # 平台规范验证器
│   ├── template_selector.py             # 智能模板选择器
│   └── utils/                           # 工具函数
│       ├── db_utils.py                  # 数据库工具
│       └── xml_utils.py                 # XML 处理工具
│
├── 📁 tests/                             # 测试用例（待创建）
│   ├── test_generator.py
│   ├── test_validator.py
│   └── test_template_selector.py
│
├── 📁 config/                            # 配置文件（待创建）
│   ├── database.py                      # 数据库连接配置
│   └── templates.json                   # 模板配置信息
│
├── 📁 output/                            # 生成的 DYM 文件输出目录
│   └── .gitkeep
│
├── 📄 quick-start.md                      # 5 分钟快速上手
├── 📄 template-selection-guide.md         # 18 种标品模板选择指南
├── 📄 dym-output-format.md                # DYM/DYMx文件格式标准
├── 📄 document-navigation.md              # 文档索引导航
├── 📄 SKILL.md                           # 技能核心文档
└── 📄 project-structure.md               # 本文件
```

---

## 📋 目录说明

### 根目录文件

| 文件 | 用途 | 状态 |
|------|------|------|
| **`SKILL.md`** | **技能核心文档（716 行，23KB）⭐** | ✅ **最核心文档** |
| `README.md` | 项目主文档（功能介绍、计划） | ✅ 已完成 |
| `quick-start.md` | 5 分钟快速上手指南 | ✅ 已完成 |
| `template-selection-guide.md` | 18 种标品模板选择指南 | ✅ 已完成 |
| `dym-output-format.md` | DYM/DYMx文件格式标准 | ✅ 已完成 |
| `document-navigation.md` | 文档索引导航 | ✅ 已完成 |
| `project-structure.md` | 项目文件结构说明 | ✅ 已完成 |
| `requirements.txt` | Python 依赖清单 | ✅ 已创建 |
| `.gitignore` | Git 忽略配置 | ✅ 已创建 |

### case/ - 案例库

**重要性**: ⭐⭐⭐⭐⭐

**内容**:
- 标品模板案例集（12 个标准案例）
- 真实业务案例（进口清关任务单）
- 扩展示例（成本调整）

**用途**:
- ✅ 作为 DYM 文件生成的参考标准
- ✅ 学习标品模板的实际应用
- ✅ 验证生成器的输出质量

### docs/ - 技术文档

**重要性**: ⭐⭐⭐⭐

**核心文档**:
1. **PLATFORM_SPECIFICATIONS.md**
   - M1-M6强制规范和R1推荐规范
   - 每项规范的详细说明、正例反例
   - PlatformValidator 类使用指南

2. **FORM_ENTITY_RELATIONSHIP.md** (737 行)
   - 表单元数据 vs 实体元数据深度分析
   - 职责分工、关联方式、从属关系
   - 完整 XML 示例和实际案例

3. **FORM_ENTITY_QUICK_GUIDE.md** (419 行)
   - 快速理解指南
   - 生活化类比、对比表格
   - 理解检查清单

4. **TEMPLATE_ANALYSIS_REPORT.md**
   - 9 种标品模板的案例分析
   - 继承关系验证
   - XML 结构规则总结

5. **DISCOVERY_REPORT.md**
   - PostgreSQL 数据库表结构分析
   - t_meta_bizapp等表的详细解读

### src/ - 源代码（待创建）

**核心模块**:

#### 1. `generator.py` - 元数据生成器
```python
class MetadataGenerator:
    """核心生成器类"""
    
    def select_template(self, template_name):
        """选择标品模板"""
        
    def set_metadata_info(self, key, name, isv):
        """设置元数据基本信息"""
        
    def add_field(self, key, name, type, **kwargs):
        """添加字段"""
        
    def apply_platform_rules(self):
        """应用平台规范"""
        
    def full_validation(self):
        """完整验证"""
        
    def generate(self, output_path):
        """生成 DYM 文件"""
```

#### 2. `validator.py` - 平台规范验证器
```python
class PlatformValidator:
    """平台规范验证器"""
    
    def validate_business_object_key(self, key, isv_prefix):
        """M1: 验证业务对象编码"""
        
    def validate_field_keys(self, field_keys):
        """M2: 验证字段标识唯一性"""
        
    def validate_table_name(self, table_name, isv_prefix):
        """M3/M6: 验证表名规范"""
        
    def check_view_definition(self, xml_root):
        """M4: 检查是否使用视图"""
        
    def validate_primary_key(self, entity_def, table_schema):
        """M5: 验证主键一致性"""
```

#### 3. `template_selector.py` - 模板选择器
```python
class TemplateSelector:
    """智能模板选择器"""
    
    def select_by_type(self, biz_type, has_org=False, 
                       has_group=False, is_tree=False):
        """根据业务类型选择模板"""
        
    def get_template_info(self, template_name):
        """获取模板详细信息"""
```

### tests/ - 测试用例（待创建）

**测试覆盖**:
- ✅ 生成器功能测试
- ✅ 验证器规则测试
- ✅ 模板选择逻辑测试
- ✅ XML 格式正确性测试
- ✅ 集成测试（生成完整的 DYM 文件）

### config/ - 配置文件（待创建）

**配置内容**:
- 数据库连接配置
- 模板元数据配置
- ISV 前缀配置
- 默认值配置

### output/ - 输出目录

**用途**:
- 存放生成的 DYM 文件
- 便于批量管理和测试

---

## 🗂️ 文件分类

### 必需文件（生产环境）

```
✅ README.md
✅ requirements.txt
✅ case/ (案例库)
✅ src/ (源代码)
    ├── generator.py
    ├── validator.py
    └── template_selector.py
```

### 开发辅助文件

```
📝 docs/ (技术文档)
📝 tests/ (测试用例)
📝 config/ (配置文件)
```

### 临时文件（可删除）

以下文件在 `.qoder/skills/kingdee-metadata-generator/` 目录中，可以归档或删除：

- ❌ DELIVERY_SUMMARY.md (交付总结，已整合到 README)
- ❌ UPDATE_SUMMARY.md (更新总结，已整合到 CHANGELOG)
- ❌ INDEX.md (索引，功能同 README)
- ❌ PROJECT_OVERVIEW.md (项目概览，已整合到 README)
- ❌ examples.md (示例，已整合到 README 和 QUICKSTART)
- ❌ reference.md (参考，内容已分散到各文档)

### 脚本文件（移动到 tools/或归档）

以下脚本在开发阶段有用，但生产环境不需要：

- 📦 `scripts/explore_db.py` → 移到 `tools/` 目录
- 📦 `scripts/find_template_cases.py` → 移到 `tools/` 目录
- 📦 `scripts/quick_explore.py` → 移到 `tools/` 目录
- 📦 `scripts/xml_analyzer.py` → 移到 `tools/` 目录
- 📦 `scripts/platform_validator.py` → 功能已整合到 `src/validator.py`
- 📦 `scripts/requirements.txt` → 合并到根目录 `requirements.txt`

---

## 🎯 下一步行动

### 立即可做

1. ✅ **创建 src/ 目录结构**
   ```bash
   mkdir -p src/utils tests config output
   ```

2. ✅ **创建 requirements.txt**
   ```txt
   psycopg2-binary>=2.9.0
   lxml>=4.8.0
   ```

3. ✅ **移动脚本到 tools/**
   ```bash
   mkdir tools
   mv scripts/*.py tools/
   ```

4. ✅ **清理冗余文档**
   - 删除 .qoder/skills/kingdee-metadata-generator/ 下的冗余 MD 文件
   - 保留 SKILL.md 作为技能核心文档

### 第二阶段任务

- [ ] 实现 `src/generator.py` 核心功能
- [ ] 实现 `src/validator.py` 验证逻辑
- [ ] 实现 `src/template_selector.py` 模板选择
- [ ] 编写单元测试
- [ ] 完善文档注释

---

## 📊 文件统计

| 类别 | 数量 | 总大小 |
|------|------|--------|
| 核心文档 | 6 | ~50KB |
| 分析报告 | 4 | ~45KB |
| 案例文件 | 27 | ~300KB |
| 脚本文件 | 6 | ~60KB |
| **总计** | **43** | **~455KB** |

---

*文档版本：v1.0*  
*最后更新：2026-04-01*  
*用途：定义项目文件结构和组织方式*
