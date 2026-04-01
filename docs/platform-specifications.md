# 金蝶云苍穹平台设计器规范完全指南

## 📋 规范概述

金蝶云苍穹平台设计器规范包含**6 项强制规范**和**1 项推荐规范**，所有元数据开发必须遵循。

---

## 🔴 强制规范（必须遵守）

### M1: 业务对象编码格式

**规范内容**:
```
格式：{开发商标识}_{模块}_{业务对象名}[_后缀]
长度：不超过 36 位
唯一性：整个系统中不允许重复
字符：只允许字符、下划线、数字（必须以字母开头）
```

**正例**:
```
✓ kdcd_hr_bonus           (14 位) - ISV: kdcd, 模块：hr, 对象：bonus
✓ kdcd_finance_voucher    (20 位) - ISV: kdcd, 模块：finance, 对象：voucher
✓ kingdee_base_currency   (20 位) - ISV: kingdee, 模块：base, 对象：currency
✓ isv_gl_voucher_entry    (19 位) - ISV: isv, 模块：gl, 对象：voucher, 后缀：entry
```

**反例**:
```
✗ voucher                  - 缺少开发商标识和模块
✗ kdcd-bonus              - 使用了连字符（-）
✗ kdcd_hr_very_long_name_exceeds_limit  - 超过 36 位
✗ 1kdcd_hr_bonus          - 以数字开头
✗ kdcd_bonus              - 缺少模块名（只有 2 部分）
```

**验证方法**:
```python
from platform_validator import PlatformValidator

validator = PlatformValidator(isv_prefix='kdcd')
valid, msg = validator.validate_business_object_key('kdcd_hr_bonus')
# 输出：✓ 业务对象编码 'kdcd_hr_bonus' 符合规范
```

---

### M2: 控件标识唯一性

**规范内容**:
```
业务对象中控件的 Key 在当前对象中不允许重复
包括：对象唯一标识、单据体标识、字段标识、控件标识
```

**正例**:
```xml
<Field key="id" />
<Field key="number" />
<Field key="name" />
<Entry key="entryentity" />
<Entry key="materialentry" />
```

**反例**:
```xml
<!-- 错误：两个字段都使用 name -->
<Field key="name" />
<Field key="name" />

<!-- 错误：字段标识与控件标识重复 -->
<Field key="staffid" />
<Control key="staffid" />
```

**验证方法**:
```python
field_keys = ['id', 'number', 'name', 'name']  # 有重复
results = validator.validate_field_keys(field_keys)

# 输出：✗ [M2] 字段标识 'name' 在当前对象中重复
```

---

### M3: 定制化开发命名规范

**规范内容**:
```
表名格式：tk_{开发商标识}_{业务名称}
字段名前缀：fk_{开发商标识}_{字段名}
要求：必须与数据模型一致
```

**正例**:
```sql
-- 表名
CREATE TABLE tk_kdcd_bonus_sum (      -- ✓ 正确前缀
    fk_kdcd_staff_id INT,             -- ✓ 正确前缀
    fk_kdcd_amount DECIMAL(18,2),     -- ✓ 正确前缀
    fk_kdcd_create_time DATETIME      -- ✓ 正确前缀
);

-- 元数据中的表名引用
<tableName>tk_kdcd_bonus_sum</tableName>
```

**反例**:
```sql
-- 错误示例
CREATE TABLE t_kdcd_bonus (           -- ✗ 前缀应为 tk_
    F_StaffId INT,                    -- ✗ 应为 fk_kdcd_staff_id
    F_Amount DECIMAL(18,2)            -- ✗ 应为 fk_kdcd_amount
);
```

**验证方法**:
```python
# 验证表名
valid, msg = validator.validate_table_name('tk_kdcd_bonus')
# 输出：✓ 表名 'tk_kdcd_bonus' 符合规范

# 验证字段名
field_names = ['fk_kdcd_staff_id', 'fk_kdcd_amount']
valid, errors = validator.validate_field_names(field_names)
# 输出：✓ 通过验证
```

---

### M4: 禁止使用视图

**规范内容**:
```
业务对象不允许使用视图
必须使用物理表
```

**实现方式**:
在 XML 元数据中检查是否有 `ViewDefinition` 元素：

```xml
<!-- 错误：使用了视图 -->
<FormMetadata>
  <ViewDefinition>
    <ViewSQL>SELECT * FROM v_some_view</ViewSQL>
  </ViewDefinition>
</FormMetadata>

<!-- 正确：使用物理表 -->
<FormMetadata>
  <TableName>tk_kdcd_bonus</TableName>
  <Entity>
    <!-- 实体定义映射到物理表 -->
  </Entity>
</FormMetadata>
```

**验证方法**:
```python
xml_content = """
<FormMetadata>
  <ViewDefinition>...</ViewDefinition>
</FormMetadata>
"""

valid, msg = validator.check_view_definition(xml_content)
# 输出：✗ [M4] 检测到 1 个视图定义，业务对象必须使用物理表
```

---

### M5: 主键一致性

**规范内容**:
```
设计器业务对象主键属性必须和表定义主键一致
主键字段类型、长度完全匹配
```

**正例**:
```sql
-- 数据库表定义
CREATE TABLE tk_kdcd_bonus (
    fk_kdcd_id VARCHAR(36) PRIMARY KEY,  -- 主键
    ...
);
```

```xml
<!-- 元数据中的 Entity 定义 -->
<Entity key="fk_kdcd_id">
  <Field key="F_Id" name="fk_kdcd_id" type="String" length="36">
    <IsPrimaryKey>true</IsPrimaryKey>
  </Field>
</Entity>
```

**反例**:
```
数据库主键：fk_kdcd_id (VARCHAR(36))
设计器主键：F_Id (不匹配)

或

数据库主键：pk_id
设计器主键：fk_kdcd_id (不一致)
```

**验证方法**:
```python
entity_pk = "fk_kdcd_id"
table_pk = "fk_kdcd_id"

valid, msg = validator.validate_primary_key_consistency(entity_pk, table_pk)
# 输出：✓ 主键一致 ('fk_kdcd_id')
```

---

### M6: 名称长度限制

**规范内容**:
```
表名：不超过 24 位
字段名：不超过 24 位
键名：不超过 24 位
约束名：不超过 24 位
缺省值名：不超过 24 位
```

**正例**:
```
✓ tk_kdcd_bonus           (14 位)
✓ fk_kdcd_staff_id        (17 位)
✓ FK_BONUS_PK             (12 位)
✓ DF_BONUS_CREATE_TIME    (20 位)
```

**反例**:
```
✗ tk_isv_very_long_table_name_exceeds_limit  (38 位)
✗ fk_kdcd_very_long_field_name_exceeds_limit (42 位)
✗ Constraint_Very_Long_Constraint_Name       (36 位)
```

**验证方法**:
```python
# 验证表名
valid, msg = validator.validate_name_length('tk_kdcd_bonus', '表名')
# 输出：✓ 表名 'tk_kdcd_bonus' 长度符合要求

# 验证字段名
valid, msg = validator.validate_name_length(
    'fk_kdcd_very_long_field_name_exceeds_limit', 
    '字段名'
)
# 输出：✗ [M6] 字段名长度为 42，超过 24 位限制
```

---

## 🟡 推荐规范（建议遵守）

### R1: 字段标识格式

**规范内容**:
```
格式：由字符、数字和下划线组成
长度：4-24 位
建议：使用有意义的英文单词或缩写
命名风格：驼峰命名或下划线分隔
```

**正例**:
```
✓ F_StaffName      (11 位) - 清晰有意义
✓ F_CreateTime     (13 位) - 标准命名
✓ F_Amount         (9 位)  - 简洁明了
✓ F_DepartmentId   (14 位) - 语义清晰
```

**反例**:
```
✗ F1               (2 位)  - 太短，无意义
✗ F2               (2 位)  - 无法理解含义
✗ F_VeryLongFieldNameThatExceedsLimit  (超过 24 位)
✗ F_员工姓名       - 包含中文字符
```

**注意**: R1 是推荐规范，违反不会导致验证失败，但会影响代码可读性和维护性。

---

## 🔧 完整验证流程

### 使用验证工具

```python
from platform_validator import PlatformValidator

# 创建验证器（指定 ISV 标识）
validator = PlatformValidator(isv_prefix='kdcd')

# 准备元数据
metadata = {
    'key': 'kdcd_hr_bonus',  # 业务对象编码
    'table_name': 'tk_kdcd_bonus',  # 表名
    'fields': [
        {'key': 'F_Id', 'name': 'fk_kdcd_id'},
        {'key': 'F_StaffName', 'name': 'fk_kdcd_staff_name'},
        {'key': 'F_Amount', 'name': 'fk_kdcd_amount'},
        {'key': 'F_CreateTime', 'name': 'fk_kdcd_create_time'}
    ]
}

# 执行完整验证
results = validator.full_validation(metadata)

# 检查结果
if results['valid']:
    print("✓ 验证通过")
else:
    print("✗ 验证失败")
    for error in results['errors']:
        print(f"  错误：{error}")
    for warning in results['warnings']:
        print(f"  警告：{warning}")
```

### 验证输出示例

```
======================================================================
金蝶云苍穹平台设计器规范验证
======================================================================
ISV 标识：kdcd
业务对象：kdcd_hr_bonus
======================================================================

【M1】业务对象编码验证...
  ✓ 业务对象编码 'kdcd_hr_bonus' 符合规范

【M2/R1】字段标识验证...
  ✓ 通过验证（共 4 个字段）

【M3/M6】表名验证...
  ✓ 表名 'tk_kdcd_bonus' 符合规范

【M3/M6】字段名验证...
  ✓ 通过验证（共 4 个字段）

======================================================================
验证结果汇总
======================================================================
错误数：0
警告数：0
总体评估：✓ 通过
======================================================================
```

---

## 📊 常见错误及修正

### 错误 1: 缺少 ISV 前缀

```
✗ 错误：bonus
✓ 修正：kdcd_hr_bonus
```

### 错误 2: 表名前缀错误

```
✗ 错误：t_kdcd_bonus
✓ 修正：tk_kdcd_bonus
```

### 错误 3: 字段未使用 fk_前缀

```
✗ 错误：F_StaffId
✓ 修正：fk_kdcd_staff_id
```

### 错误 4: 名称超长

```
✗ 错误：tk_kdcd_very_long_table_name (28 位)
✓ 修正：tk_kdcd_bonus_tbl (18 位)
```

### 错误 5: 字段标识重复

```xml
<!-- ✗ 错误 -->
<Field key="F_Name" />
<Field key="F_Name" />

<!-- ✓ 修正 -->
<Field key="F_StaffName" />
<Field key="F_DeptName" />
```

---

## 🎯 最佳实践

### 1. 命名约定

```python
# ISV 标识统一
ISV_PREFIX = 'kdcd'

# 模块分类
MODULES = {
    'hr': '人力资源',
    'finance': '财务',
    'crm': '客户管理',
    'scm': '供应链'
}

# 业务对象命名模式
def create_object_key(module, name, suffix=None):
    key = f"{ISV_PREFIX}_{module}_{name}"
    if suffix:
        key += f"_{suffix}"
    
    # 验证长度
    assert len(key) <= 36, f"对象键 '{key}' 超过 36 位"
    return key

# 使用示例
object_key = create_object_key('hr', 'bonus', 'sum')
# 结果：kdcd_hr_bonus_sum
```

### 2. 字段命名模式

```python
# 字段标识（Key）- 使用 F_前缀 + 有意义的英文名
FIELD_KEYS = {
    'id': 'F_Id',
    'number': 'F_Number',
    'name': 'F_Name',
    'create_time': 'F_CreateTime',
    'modify_time': 'F_ModifyTime'
}

# 字段名（name）- 使用 fk_前缀
def create_field_name(field_name):
    name = f"fk_{ISV_PREFIX}_{field_name}"
    assert len(name) <= 24, f"字段名 '{name}' 超过 24 位"
    return name

# 使用示例
field_name = create_field_name('staff_id')
# 结果：fk_kdcd_staff_id (17 位)
```

### 3. 表命名模式

```python
def create_table_name(business_name):
    name = f"tk_{ISV_PREFIX}_{business_name}"
    assert len(name) <= 24, f"表名 '{name}' 超过 24 位"
    return name

# 使用示例
table_name = create_table_name('bonus')
# 结果：tk_kdcd_bonus (14 位)
```

---

## 📋 检查清单

在提交元数据前，请确认：

### 业务对象编码（M1）
- [ ] 是否以 ISV 标识开头？
- [ ] 是否包含模块名？
- [ ] 是否不超过 36 位？
- [ ] 是否只包含字母、数字、下划线？

### 字段标识（M2, R1）
- [ ] 所有字段标识是否唯一？
- [ ] 字段标识长度是否在 4-24 位之间？
- [ ] 字段标识是否有意义？

### 表名和字段名（M3, M6）
- [ ] 表名是否以 `tk_{isv}_` 开头？
- [ ] 表名是否不超过 24 位？
- [ ] 字段名是否以 `fk_{isv}_` 开头？
- [ ] 字段名是否不超过 24 位？

### 其他规范（M4, M5）
- [ ] 是否未使用视图？
- [ ] 主键是否与数据库表一致？

---

## 🔗 相关资源

- **验证工具**: [platform_validator.py](scripts/platform_validator.py)
- **核心技能文档**: [SKILL.md](../SKILL.md) - 1.3.5 平台设计器规范
- **模板选择指南**: [templates-guide.md](../templates-guide.md)

---

*最后更新：2026-04-01*  
*版本：v1.0*  
*状态：强制规范已集成到生成器*
