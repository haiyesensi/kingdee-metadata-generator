---
name: kingdee-metadata-generator
description: 金蝶云苍穹元数据自动生成技能，根据需求自动选择标品模板并继承标准模板元数据生成 dym 文件。支持完整的平台规范验证、字段属性定义、智能模板选择等功能。适用于金蝶云苍穹开发中的元数据创建和管理场景。
---

# 金蝶云苍穹元数据自动生成

## 核心目标

根据业务需求自动选择对应的标品模板，继承标准模板元数据，生成准确的 `.dym` 元数据文件。

## 核心能力

- ✅ **智能模板选择** - 根据需求自动选择最佳标品模板
- ✅ **规则验证** - 自动应用平台设计器规范（M1-M6 强制 + R1 推荐）
- ✅ **标准继承** - 继承标品模板的标准结构和布局
- ✅ **完整输出** - 生成符合规范的 DYM 文件

---

## 平台设计器规范

### 强制规范（必须遵守）

**【强制】规范 M1: 业务对象编码格式**
```
格式：{开发商标识}_{模块}_{业务对象名}[_后缀]
要求:
- 长度不超过 36 位
- 整个系统中不允许重复
- 只允许字符、下划线、数字
- 开发商标识必须是已注册的 ISV 标识

正例：
- isv_gl_voucher (isv 为开发商标识)
- kdcd_hr_staff (kdcd 为开发商标识)
- kingdee_base_currency (kingdee 为官方)

反例：
- voucher (缺少开发商标识和模块)
- isv-gl-voucher (使用了连字符)
- isv_gl_very_long_name_exceeds_limit (超过 36 位)
```

**【强制】规范 M2: 控件标识唯一性**
```
要求:
- 业务对象中控件的 Key 在当前对象中不允许重复
- 包括：对象唯一标识、单据体标识、字段标识 (Key)、控件标识
- 字段标识格式：只能小写字母、数字、下划线，不需要强制以 f 或 fk 开头

正例：
- staffname, staffid, amount (字段标识，全小写)
- create_time, department_id (使用下划线分隔)
- entry_1, entry_2 (单据体标识)

反例：
- StaffName, StaffID (使用了大写字母)
- staff-name (使用了连字符)
- 两个字段都使用 staffname (重复)
```

**【强制】规范 M3: 定制化开发命名规范**
```
重要概念澄清:
- 字段标识 (Key): 如 staffname - 设计器中控件的标识，只能小写
- 字段名 (Database Column): 如 fk_kdcd_staff_id - 数据库中的列名
- 字段名称 (Caption): 如 "员工姓名" - 界面显示的中文名称

表名格式：tk_{开发商标识}_{业务名称}
字段名（数据库列名）：fk_{开发商标识}_{字段名}
字段标识（Key）：staffname (小写字母、数字、下划线)
要求:
- 必须与数据模型一致
- 开发商标识与业务对象编码一致

正例：
```xml
<Field key="staffname">
  <Caption>员工姓名</Caption>
  <EntityProperty name="fk_kdcd_staff_name"/>
</Field>
```
数据库对应：
```sql
CREATE TABLE tk_kdcd_bonus (
    fk_kdcd_staff_name VARCHAR(100)
);
```

反例：
- 表名：t_kdcd_bonus (前缀错误)
- Field key="StaffName" (Key 不应使用大写)
- EntityProperty name="staffname" (应使用 fk_kdcd_staff_name)
```

**【强制】规范 M4: 禁止使用视图**
```
要求:
- 业务对象不允许使用视图
- 必须使用物理表

实现:
- 在 XML 元数据中检查是否有 ViewDefinition
- 确保所有 Entity 都映射到物理表
```

**【强制】规范 M5: 主键一致性**
```
要求:
- 设计器业务对象主键属性必须和表定义主键一致
- 主键字段类型、长度完全匹配

验证:
- 检查 FormMetadata/Entity/Key 元素
- 对比数据库表的主键定义
```

**【强制】规范 M6: 名称长度限制**
```
限制:
- 表名：不超过 24 位
- 字段名（数据库列名）：不超过 24 位
- 字段标识（Key）：不超过 24 位
- 键名：不超过 24 位
- 约束名：不超过 24 位
- 缺省值名：不超过 24 位

正例：
- 表名：tk_kdcd_bonus (14 位) ✓
- 字段名：fk_kdcd_staff_id (17 位) ✓
- 字段标识：staffname (9 位) ✓

反例：
- 表名：tk_isv_very_long_table_name_exceeds_limit (超过 24 位) ✗
- 字段名：fk_kdcd_very_long_column_name_exceeds_limit (超过 24 位) ✗
- 字段标识：verylongfieldnameexceedslimit (超过 24 位) ✗
```

### 推荐规范（建议遵守）

**【推荐】规范 R1: 字段标识格式**
```
字段标识（Key）格式：小写字母、数字、下划线组成
长度：4-24 位
建议：使用有意义的英文单词或缩写
注意：不需要强制以 f 或 fk 开头，全小写即可

重要说明:
- 字段标识 (Key) ≠ 字段名 (Database Column)
- 字段标识：staffname (用于设计器控件，全小写)
- 字段名：fk_kdcd_staff_name (用于数据库列名)
- 字段名称："员工姓名" (中文显示名称)

正例：
- staffname (9 位) ✓
- department_id (13 位) ✓
- create_time (11 位) ✓
- amount (6 位) ✓

反例：
- StaffName (使用了大写字母) ✗
- staff-name (使用了连字符) ✗
- F_StaffName (使用了 F_前缀和大写) ✗
- fk_kdcd_staff (Key 不应使用 fk_前缀) ✗
```

---

## 标品模板分类体系

### 基础资料类模板

| 模板编码 | 模板名称 | 特点 | 典型页面 |
|---------|---------|------|---------|
| `bos_basetpl` | 基础资料模板 | 最基础，无组织隔离，无分组 | 币种、国家地区、税率、结算方式 |
| `bos_baseorgtpl` | 基础资料带组织模板 | 预置组织字段，支持组织管控 | 凭证类型、业务组 |
| `bos_basegrouptpl` | 分组基础资料模板 | 增加分组字段，组别有上下级关系，左树右表 | 汇率、计量单位 |
| `bos_basegrouporgtpl` | 分组基础资料带组织模板 | 分组 + 组织双管控，左树右表 | 物料、客户、供应商 |
| `bos_basetreetpl` | 树形基础资料模板 | 数据有上下级关系，左树右表，无组织隔离 | 行政组织、业务单元 |
| `bos_basetreeorgtpl` | 树形基础资料带组织模板 | 树形结构 + 组织管控，左树右表 | 费用项目、资金用途 |
| `bos_baseorgreltpl` | 基础资料组织数据关系模板 | 处理组织间数据关系 | - |

### 单据类模板

| 模板编码 | 模板名称 | 特点 | 典型页面 |
|---------|---------|------|---------|
| `bos_billtpl` | 单据模板 | 预置常用操作、字段、标准布局、标准列表 | 通用单据 |
| `bos_billorgtpl` | 单据带组织模板 | 预置组织字段（主业务组织），支持组织隔离 | 采购订单、财务应收单 |

### 动态表单类模板

| 模板编码 | 模板名称 | 特点 | 适用场景 |
|---------|---------|------|---------|
| `bos_dialogtpl` | 内容弹窗 | 宽 780×高 430，带确定/取消按钮 | 聚合信息录入/查看 |
| `bos_dialogtpl_middle` | 内容弹窗 (中) | 宽 460×高 430，带确定/取消按钮 | 中等规模弹窗 |
| `bos_portal_apphome_grid` | 应用首页 - 栅格 | 预置标准菜单与首页布局，栅格布局 | 应用首页 |
| `bos_portal_gridcontainer` | 门户模板 | 预置栅格容器，卡片式页面 | 卡片式设计 |
| `bos_wizardtpl` | 向导模板 | 预置步骤条，分步录入 | 复杂多步骤录入 |

### 报表类模板

| 模板编码 | 模板名称 | 特点 | 典型页面 |
|---------|---------|------|---------|
| `bos_rpttpl` | 报表模板 | 预置平铺型过滤控件，需手动查询 | 科目余额表、物料收发明细表、即时库存查询 |

### 空白页面模板

- **基础资料空白页面**: 无预置字段，可作为基础资料被引用
- **单据空白页面**: 无预置字段，自带表单/列表/移动表单框架
- **动态表单空白页面**: 无预置内容，适用于完全自定义开发

---

## 智能模板选择算法

根据业务需求特征自动匹配最佳模板：

```python
def select_template(requirements):
    """根据需求自动选择标品模板"""
    
    # 分析需求特征
    needs_org = '组织' in requirements or 'org' in requirements
    needs_group = '分组' in requirements or 'group' in requirements
    needs_tree = '树形' in requirements or 'hierarchy' in requirements
    
    # 智能匹配
    if requirements['type'] == '基础资料':
        if needs_tree and needs_org:
            return 'bos_basetreeorgtpl'
        elif needs_tree:
            return 'bos_basetreetpl'
        elif needs_group and needs_org:
            return 'bos_basegrouporgtpl'
        elif needs_group:
            return 'bos_basegrouptpl'
        elif needs_org:
            return 'bos_baseorgtpl'
        else:
            return 'bos_basetpl'
    
    elif requirements['type'] == '单据':
        return 'bos_billorgtpl' if needs_org else 'bos_billtpl'
    
    elif requirements['type'] == '报表':
        return 'bos_rpttpl'
    
    elif requirements['type'] == '弹窗':
        return 'bos_dialogtpl'
    
    return None
```

---

## DYM 文件格式标准

### 基本结构

``xml
<?xml version="1.0" encoding="utf-8"?>
<DeployMetadata>
  <Multilanguage>false</Multilanguage>
  <MasterId>{继承的父元数据 ID}</MasterId>
  <BizappId>{业务对象 ID}</BizappId>
  <Id>{元数据 ID}</Id>
  <DesignMetas>
    <DesignFormMeta>
      <DevType>0</DevType>
      <ModifyDate>{时间戳}</ModifyDate>
      <DataXml>
        <FormMetadata>
          <Isv>{开发商标识}</Isv>
          <Id>{表单 ID}</Id>
          <Key>{业务对象 Key}</Key>
          <EntityId>{实体 ID}</EntityId>
          <ParentId>{父模板 ID}</ParentId>
          <InheritPath>{继承路径}</InheritPath>
          <Name>{业务对象名称}</Name>
          
          <!-- 字段定义 -->
          <Items>
            <TextBoxAp>
              <Key>staffname</Key>
              <Caption>员工姓名</Caption>
              <Binding entity="Entity" property="fk_kdcd_staff_name"/>
            </TextBoxAp>
          </Items>
        </FormMetadata>
      </DataXml>
    </DesignFormMeta>
  </DesignMetas>
</DeployMetadata>
```

### 关键字段说明

- **ParentId**: 指向继承的标品模板 ID
- **InheritPath**: 完整的继承祖先链（逗号分隔）
- **Key**: 字段标识，全小写，如 `staffname`
- **Caption**: 字段名称，中文显示，如 "员工姓名"
- **EntityProperty**: 字段名，数据库列名，如 `fk_kdcd_staff_name`

---

## 案例参考

### 案例库位置

所有参考案例都在 `case/` 目录下：

```
case/
├── imsc-kdcd_case-dm/           # 标品模板案例集（28 个文件）
│   └── datamodel/1.5.0/main/kdcd_case/metadata/
│       ├── kdcd_bos_basetpl_case.dym
│       ├── kdcd_bos_baseorgtpl_case.dym
│       ├── kdcd_bos_basegorgtpl_c.dym ⭐
│       └── kdcd_bos_billorgtpl_case.dym ⭐
│
├── kdcd_impclearance/           # 进口清关任务单（5029 行）
│   └── datamodel/6.0.10.0/main/kdgm_outlet/metadata/
│       └── kdcd_impclearance.dym
│
└── kdcd_pcs_costadjustme_ext/   # 成本调整扩展
    └── datamodel/1.5.0/main/kdcd_pcs_ext/metadata/
        └── kdcd_pcs_costadjustme_ext.dym
```

### 如何使用案例

1. **找到对应的模板类型**
   - 基础资料 → `kdcd_bos_basetpl_case.dym`
   - 单据带组织 → `kdcd_bos_billorgtpl_case.dym`

2. **参考字段定义**
   - 如何定义字段类型
   - 如何设置字段属性
   - 如何绑定到实体

3. **学习业务规则**
   - 验证规则的配置
   - 显示/隐藏规则
   - 锁定/解锁规则

---

## 工作流程

1. **接收需求** - 用户描述业务需求
2. **智能选模** - 自动选择最佳标品模板
3. **继承结构** - 继承标品模板的标准布局
4. **应用规范** - 验证 M1-M6 强制规范和 R1 推荐规范
5. **生成 DYM** - 输出符合标准的 DYM 文件
6. **验证质量** - 确保结构完整、规范符合

---

*版本：v1.0*  
*最后更新：2026-04-01*
