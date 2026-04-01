# 🛠️ Python 工具脚本使用说明

## 📁 脚本概览

`scripts/` 目录包含以下实用工具：

| 脚本 | 用途 | 核心功能 |
|------|------|---------|
| **platform_validator.py** | 平台规范验证器 | 验证元数据是否符合 M1-M6 强制规范和 R1 推荐规范 |
| **naming_utils.py** | 命名规范工具 | 自动生成符合标准的业务对象编码、表名、字段名等 |
| **template_selector.py** | 智能模板选择器 | 根据业务需求自动选择最佳标品模板 |

---

## 🔧 使用方法

### 1. platform_validator.py - 平台规范验证

**功能**: 验证元数据是否符合平台设计器规范

**使用示例**:

```python
from scripts.platform_validator import PlatformValidator

# 创建验证器
validator = PlatformValidator(isv_prefix='kdcd')

# 准备元数据
metadata = {
    'key': 'kdcd_hr_bonus',              # 业务对象编码
    'table_name': 'tk_kdcd_bonus',       # 表名
    'fields': [
        {'key': 'staffname', 'name': 'fk_kdcd_staff_name'},
        {'key': 'amount', 'name': 'fk_kdcd_amount'}
    ],
    'entity_pk': 'fk_kdcd_id',           # 实体主键
    'table_pk': 'fk_kdcd_id'             # 数据库主键
}

# 执行验证
result = validator.full_validation(metadata)

# 查看结果
if result['valid']:
    print("✅ 验证通过")
else:
    print("❌ 验证失败:")
    for error in result['errors']:
        print(f"  {error}")
    
    if result['warnings']:
        print("\n⚠️ 建议:")
        for warning in result['warnings']:
            print(f"  {warning}")
```

**单独验证某项规范**:

```python
# M1: 验证业务对象编码
valid, msg = validator.validate_business_object_key('kdcd_hr_bonus')
print(msg)  # ✓ 业务对象编码 'kdcd_hr_bonus' 符合规范

# M2: 验证字段标识唯一性
field_keys = ['staffname', 'amount', 'staffname']  # 有重复
valid, errors = validator.validate_field_keys(field_keys)
print(errors)  # ✗ [M2] 字段标识 'staffname' 在当前对象中重复

# M3: 验证表名
valid, msg = validator.validate_table_name('tk_kdcd_bonus')
print(msg)  # ✓ 表名 'tk_kdcd_bonus' 符合规范

# M5: 验证主键一致性
valid, msg = validator.validate_primary_key_consistency('fk_kdcd_id', 'fk_kdcd_id')
print(msg)  # ✓ 主键一致 ('fk_kdcd_id')

# R1: 验证字段标识格式（推荐）
valid, msg = validator.validate_field_key_format('StaffName')
print(msg)  # ✗ [R1] 字段标识 'StaffName' 包含大写字母，应全小写
```

**直接运行测试**:

```bash
cd d:\p6_ai\AutoMetaGen
python scripts/platform_validator.py
```

---

### 2. naming_utils.py - 命名规范工具

**功能**: 自动生成符合平台规范的命名

**使用示例**:

```python
from scripts.naming_utils import NamingUtils

# 创建工具实例
utils = NamingUtils(isv_prefix='kdcd')

# 生成业务对象编码
business_key = utils.create_business_object_key('hr', 'bonus')
print(business_key)  # kdcd_hr_bonus

# 生成表名
table_name = utils.create_table_name('bonus')
print(table_name)  # tk_kdcd_bonus

# 生成数据库字段名
field_name = utils.create_field_name('staff_name')
print(field_name)  # fk_kdcd_staff_name

# 生成字段标识（Key，全小写）
field_key = utils.create_field_key('StaffName')
print(field_key)  # staffname

# 解析业务对象编码
parsed = utils.parse_business_object_key('kdcd_hr_bonus_change')
print(parsed)
# {'isv': 'kdcd', 'module': 'hr', 'name': 'bonus', 'suffix': 'change'}
```

**验证命名一致性**:

```python
test_data = {
    'business_key': 'kdcd_hr_bonus',
    'table_name': 'tk_kdcd_bonus',
    'field_keys': ['staffname', 'amount'],
    'field_names': ['fk_kdcd_staff_name', 'fk_kdcd_amount']
}

result = utils.validate_naming_consistency(
    test_data['business_key'],
    test_data['table_name'],
    test_data['field_keys'],
    test_data['field_names']
)

if result['valid']:
    print("✅ 命名一致")
else:
    print("❌ 发现问题:")
    for error in result['errors']:
        print(f"  {error}")
```

**直接运行测试**:

```bash
python scripts/naming_utils.py
```

---

### 3. template_selector.py - 智能模板选择

**功能**: 根据业务需求自动选择最佳标品模板

**使用示例**:

```python
from scripts.template_selector import TemplateSelector

selector = TemplateSelector()

# 场景 1：简单基础资料
template = selector.select_template({'type': '基础资料'})
print(template)  # bos_basetpl

# 场景 2：需要组织隔离
template = selector.select_template({
    'type': '基础资料',
    'needs_org': True
})
print(template)  # bos_baseorgtpl

# 场景 3：分组 + 组织
template = selector.select_template({
    'type': '基础资料',
    'needs_org': True,
    'needs_group': True
})
print(template)  # bos_basegrouporgtpl

# 场景 4：业务单据
template = selector.select_template({
    'type': '单据',
    'needs_org': True
})
print(template)  # bos_billorgtpl

# 获取模板详细信息
info = selector.get_template_info('bos_basegrouporgtpl')
print(info['description'])
# 分组基础资料带组织模板（分组 + 组织双管控，左树右表）⭐

# 查看选择理由
print(selector.explain_selection('bos_basegrouporgtpl'))
```

**支持的模板类别**:

```python
# 列出基础资料类所有模板
templates = selector.list_templates_by_category('BaseData')
print(templates)
# ['bos_basetpl', 'bos_baseorgtpl', 'bos_basegrouptpl', 
#  'bos_basegrouporgtpl', 'bos_basetreetpl', 'bos_basetreeorgtpl']
```

**直接运行测试**:

```bash
python scripts/template_selector.py
```

---

## 🎯 典型使用场景

### 场景 1：新项目启动

```python
from scripts.naming_utils import NamingUtils
from scripts.template_selector import TemplateSelector

# 1. 选择模板
selector = TemplateSelector()
template = selector.select_template({
    'type': '基础资料',
    'needs_org': True,
    'needs_group': True
})
print(f"推荐模板：{template}")  # bos_basegrouporgtpl

# 2. 生成标准命名
utils = NamingUtils()
business_key = utils.create_business_object_key('hr', 'bonus')
table_name = utils.create_table_name('bonus')

print(f"业务对象：{business_key}")  # kdcd_hr_bonus
print(f"表名：{table_name}")        # tk_kdcd_bonus
```

### 场景 2：验证已有元数据

```python
from scripts.platform_validator import PlatformValidator

validator = PlatformValidator()

metadata = {
    'key': 'kdcd_hr_bonus',
    'table_name': 'tk_kdcd_bonus',
    'fields': [
        {'key': 'staffname', 'name': 'fk_kdcd_staff_name'},
        {'key': 'amount', 'name': 'fk_kdcd_amount'}
    ],
    'entity_pk': 'fk_kdcd_id',
    'table_pk': 'fk_kdcd_id'
}

result = validator.full_validation(metadata)

if result['valid']:
    print("✅ 符合所有规范")
else:
    print("❌ 需要修改:")
    for error in result['errors']:
        print(f"  {error}")
```

---

## 📊 规范速查

### M1: 业务对象编码
- 格式：`{ISV}_{模块}_{对象名}`
- 长度：≤36 位
- 示例：`kdcd_hr_bonus`

### M2: 控件标识唯一性
- Key 在当前对象中唯一
- 示例：`staffname`, `amount`

### M3: 定制化开发命名
- 表名：`tk_{ISV}_{业务名}`
- 字段名：`fk_{ISV}_{字段名}`
- 字段标识：全小写，无特殊前缀

### M5: 主键一致性
- 实体主键 = 数据库主键
- 示例：`fk_kdcd_id`

### M6: 名称长度限制
- 表名、字段名、键名：≤24 位

### R1: 字段标识格式（推荐）
- 全小写字母、数字、下划线
- 长度：4-24 位
- 不使用 F_或 fk_前缀

---

## 💡 提示

1. **这些脚本是可选的** - 主要用于辅助开发和验证
2. **智能体已内置逻辑** - 与智能体交互时会自动应用这些规则
3. **独立使用场景** - 适合批量处理、自动化测试等场景

---

*最后更新：2026-04-01*  
*版本：v1.0*
