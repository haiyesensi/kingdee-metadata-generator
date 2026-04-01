# 金蝶云苍穹标品模板分析摘要

## 📊 总体发现

**分析的标品模板**: 12 个  
**找到模板数**: 9 个 (75% 命中率)  
**总子类数**: 数百个实际案例

---

## 核心模板分类

### 基础资料类（6 种）

| 模板编码 | 模板名称 | 特点 | 子类案例数 |
|---------|---------|------|-----------|
| `bos_basetpl` | 基础资料模板 | 最基础，无组织隔离 | 10+ |
| `bos_baseorgtpl` | 基础资料带组织 | 预置组织字段 | 10+ |
| `bos_basegrouptpl` | 分组基础资料 | 增加分组字段 | - |
| `bos_basegrouporgtpl` ⭐ | 分组基础资料带组织 | 分组 + 组织双管控 | 10+ |
| `bos_basetreetpl` | 树形基础资料 | 数据有上下级关系 | - |
| `bos_basetreeorgtpl` | 树形基础资料带组织 | 树形 + 组织 | - |

### 单据类（2 种）

| 模板编码 | 模板名称 | 特点 | 子类案例数 |
|---------|---------|------|-----------|
| `bos_billtpl` | 单据模板 | 标准布局 | - |
| `bos_billorgtpl` ⭐ | 单据带组织 | 预置组织字段 | 10+ |

### 其他类型（1 种）

| 模板编码 | 模板名称 | 特点 |
|---------|---------|------|
| `bos_rpttpl` | 报表模板 | 预置平铺型过滤控件 |

---

## 关键发现

### XML 结构规则

所有找到的模板都遵循统一结构：

```xml
<FormMetadata>
  <Isv>{开发商标识}</Isv>
  <Id>{元数据 ID}</Id>
  <Key>{业务对象 Key}</Key>
  <EntityId>{实体 ID}</EntityId>
  <ParentId>{父模板 ID}</ParentId>
  <InheritPath>{继承路径}</InheritPath>
  <Name>{业务对象名称}</Name>
</FormMetadata>
```

### 继承规则

1. **根模板**: `ParentId` 为 NULL，`InheritPath` 为空
2. **一级继承**: `ParentId` 指向模板 ID，`InheritPath` 包含模板 ID
3. **多级继承**: `InheritPath` 包含完整祖先链（逗号分隔）

### 模型类型

- **BaseFormModel**: 基础资料类
- **BillFormModel**: 单据类
- **AppModel**: 应用级

---

## 典型案例

### 基础资料案例

- `kdcd_performancesummary` - 绩效汇总
- `kdcd_staffflow` - 员工流程
- `kdcd_bonus_sum_org` - 奖金汇总（带组织）

### 单据案例

- `kdcd_performance_change` - 绩效变更单
- `kdcd_impclearance` - 进口清关任务单（复杂业务）

---

## 模板选择建议

根据业务需求特征选择模板：

| 需求特征 | 推荐模板 |
|---------|---------|
| 简单档案，无组织 | `bos_basetpl` |
| 需要组织隔离 | `bos_baseorgtpl` |
| 需要分组管理 | `bos_basegrouporgtpl` |
| 树形结构 | `bos_basetreetpl` |
| 业务单据 | `bos_billorgtpl` |
| 统计报表 | `bos_rpttpl` |

---

*注：完整详细分析报告已删除，此为核心要点摘要*
