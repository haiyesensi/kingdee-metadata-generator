# 金蝶云苍穹 DYM 文件标准输出格式

## 📁 目录结构

```
case/
├── {项目编码}/                    # 如：imsc-kdcd_case-dm
│   └── datamodel/
│       └── {版本号}/              # 如：1.5.0
│           └── main/
│               └── {业务包}/      # 如：kdcd_case
│                   └── metadata/
│                       ├── {编码}.dym              # 主元数据文件
│                       └── {编码}.{语言}.dymx      # 多语言文件
│
├── {项目 2}/
│   └── datamodel/
│       └── {版本号}/
│           └── main/
│               └── {业务包}/
│                   └── metadata/
│                       └── ...
```

---

## 📄 文件类型说明

### 1. DYM 文件（主元数据文件）

**命名格式**: `{业务对象编码}.dym`

**用途**: 存储完整的表单元数据和实体元数据定义

**特点**:
- ✅ 包含完整的 XML 元数据
- ✅ 包含表单设计、控件布局、业务规则等
- ✅ 可以独立部署
- ✅ 支持版本管理

### 2. DYMx 文件（多语言文件）

**命名格式**: `{业务对象编码}.{语言代码}.dymx`

**常见语言代码**:
- `zh_CN` - 简体中文
- `en_US` - 英文（美国）
- `zh_HK` - 繁体中文（香港）

**用途**: 存储多语言翻译内容

**特点**:
- ✅ 只包含需要翻译的文本
- ✅ 依赖于主 DYM 文件
- ✅ 支持国际化

---

## 🏗️ DYM 文件结构详解

### 基础结构

```xml
<?xml version="1.0" encoding="UTF-8"?>
<DeployMetadata>
  <!-- 多语言支持标志 -->
  <Multilanguage>false</Multilanguage>
  
  <!-- 主模板 ID（继承自哪个模板） -->
  <MasterId>5OPD/+FH3KKP</MasterId>
  
  <!-- 业务应用 ID -->
  <BizappId>5OPCMKRESKUU</BizappId>
  
  <!-- 当前元数据 ID -->
  <Id>5OPD/+FH3KKP</Id>
  
  <!-- 设计时元数据定义 -->
  <DesignMetas>
    <DesignFormMeta>
      <!-- 开发类型 -->
      <DevType>0</DevType>
      
      <!-- 修改时间戳 -->
      <ModifyDate>1775030538674</ModifyDate>
      
      <!-- 实际的 XML 数据 -->
      <DataXml>
        <FormMetadata>
          <!-- 这里是完整的 FormMetadata 定义 -->
        </FormMetadata>
      </DataXml>
    </DesignFormMeta>
  </DesignMetas>
</DeployMetadata>
```

### FormMetadata 核心内容

```xml
<FormMetadata>
  <!-- 1. 基础信息 -->
  <Isv>kdcd</Isv>                              <!-- 开发商标识 -->
  <Id>5OPD/+FH3KKP</Id>                        <!-- 元数据 ID -->
  <Key>kdcd_bos_basegorgtpl_c</Key>            <!-- 业务对象编码 -->
  <EntityId>5OPD/+FH3KKP</EntityId>            <!-- 关联的实体 ID -->
  <EnableGlobalExtLimits>true</EnableGlobalExtLimits>
  
  <!-- 2. 继承关系 -->
  <ParentId>6138b0d200000eac</ParentId>        <!-- 父模板 ID -->
  <InheritPath>1942c188000065ac,...</InheritPath> <!-- 继承路径 -->
  
  <!-- 3. 界面元素定义 -->
  <Items>
    <!-- 表单应用配置 -->
    <BasedataFormAp action="edit" oid="1942c188000064ac">
      <MobListMeta>...</MobListMeta>
      <Id>5OPD/+FH3KKP</Id>
      <BackColor>#E2E7EF</BackColor>
      <Name>bos_basegrouporgtpl 样例</Name>
      <JsPlugins>...</JsPlugins>
      <Key>kdcd_bos_basegorgtpl_c</Key>
      <MobMeta>...</MobMeta>
      <ListMeta>...</ListMeta>
    </BasedataFormAp>
    
    <!-- 布局面板 -->
    <FlexPanelAp action="edit" oid="PxNfkkak4s">
      <Grow>0</Grow>
      <BackColor>#ffffff</BackColor>
      <Style>...</Style>
    </FlexPanelAp>
    
    <!-- 字段控件 -->
    <TextBoxAp action="edit" oid="xxx">
      <Binding entity="..." property="..."/>
      <Caption>字段标题</Caption>
      <Width>200</Width>
    </TextBoxAp>
    
    <!-- 按钮 -->
    <ButtonAp action="edit" oid="xxx">
      <Caption>提交</Caption>
      <OnClick>submitForm()</OnClick>
    </ButtonAp>
  </Items>
</FormMetadata>
```

---

## 📊 DYMx 多语言文件结构

```xml
<?xml version="1.0" encoding="UTF-8"?>
<DeployMetadata>
  <!-- 关联的主记录 ID -->
  <MasterId>5OPD/+FH3KKP</MasterId>
  
  <!-- 当前记录 ID -->
  <Id>5OPD/+FH3KKP</Id>
  
  <!-- 设计时多语言定义 -->
  <DesignMetas>
    <!-- 表单元数据多语言 -->
    <DesignFormMetaL>
      <Number>kdcd_bos_basegorgtpl_c</Number>
      <PkId>5OPD/+Q+ZNLF</PkId>
      <DataXml>
        <FormMetadata/>  <!-- 通常为空，具体内容在 Items 中 -->
      </DataXml>
      <Name>bos_basegrouporgtpl 样例</Name>
      <Id>5OPD/+FH3KKP</Id>
      <LocaleId>zh_CN</LocaleId>  <!-- 语言标识 -->
    </DesignFormMetaL>
    
    <!-- 实体元数据多语言 -->
    <DesignEntityMetaL>
      <Number>kdcd_bos_basegorgtpl_c</Number>
      <PkId>5OPD/+RRRD/D</PkId>
      <DataXml>
        <EntityMetadata>
          <Items>
            <!-- 多语言文本字段 -->
            <MuliLangTextField>
              <Features>
                <Features>
                  <Copyable>false</Copyable>
                  <Ver>1</Ver>
                </Features>
              </Features>
              <Id>8oq6R4m9CF</Id>
              <Index>1</Index>
              <DefValue/>
              <Name>名称</Name>          <!-- 翻译后的文本 -->
              <FieldName>fname</FieldName>
              <EmptyText/>
              <Key>name</Key>
              <MustInput>true</MustInput>
              <GL>true</GL>
            </MuliLangTextField>
          </Items>
        </EntityMetadata>
      </DataXml>
      <Name>bos_basegrouporgtpl 样例</Name>
      <Id>5OPD/+FH3KKP</Id>
      <LocaleId>zh_CN</LocaleId>
    </DesignEntityMetaL>
  </DesignMetas>
  
  <!-- 版本信息 -->
  <Version>1775030538674</Version>
  <BOSVersion>1.0</BOSVersion>
</DeployMetadata>
```

---

## 🔑 关键元素说明

### 1. 继承相关

| 元素 | 说明 | 示例 |
|------|------|------|
| `MasterId` | 主模板 ID（标品模板） | `5OPD/+FH3KKP` |
| `ParentId` | 直接父模板 ID | `6138b0d200000eac` |
| `InheritPath` | 完整继承路径 | `1942c188000065ac,5f7203ba00002eac,...` |

### 2. 标识相关

| 元素 | 说明 | 示例 |
|------|------|------|
| `Id` | 当前元数据 ID | `5OPD/+FH3KKP` |
| `Key` | 业务对象编码 | `kdcd_bos_basegorgtpl_c` |
| `EntityId` | 关联的实体 ID | `5OPD/+FH3KKP` |
| `BizappId` | 所属业务应用 ID | `5OPCMKRESKUU` |

### 3. 版本相关

| 元素 | 说明 | 格式 |
|------|------|------|
| `ModifyDate` | 修改时间戳 | `1775030538674` (毫秒时间戳) |
| `Version` | 版本号 | 同时间戳格式 |
| `BOSVersion` | BOS 平台版本 | `1.0` |

### 4. 开发商相关

| 元素 | 说明 | 示例 |
|------|------|------|
| `Isv` | ISV 标识 | `kdcd` |
| `IsvSign` | ISV 签名（可选） | 空或签名值 |

---

## 📋 实际案例分类

### case/imsc-kdcd_case-dm - 标品模板案例集

**包含的模板类型**:
- ✅ `kdcd_bos_basetpl_case` - 基础资料模板案例
- ✅ `kdcd_bos_baseorgtpl_case` - 基础资料带组织模板案例
- ✅ `kdcd_bos_basegrouptpl_cas` - 分组基础资料模板案例
- ✅ `kdcd_bos_basegorgtpl_c` - 分组基础资料带组织模板案例 ⭐
- ✅ `kdcd_bos_basetreetpl_case` - 树形基础资料模板案例
- ✅ `kdcd_bos_basetreeorg_case` - 树形基础资料带组织模板案例
- ✅ `kdcd_bos_billtpl_case` - 单据模板案例
- ✅ `kdcd_bos_billorgtpl_case` - 单据带组织模板案例 ⭐
- ✅ `kdcd_bos_dialogtpl_case` - 内容弹窗案例
- ✅ `kdcd_bos_dialogtpl_middle` - 内容弹窗 (中) 案例
- ✅ `kdcd_dy_black_case` - 空白页面案例

**特点**:
- 每个模板都有对应的 `.dym` 和 `.zh_CN.dymx` 文件
- 继承自已知的标品模板
- 包含完整的表单设计和实体定义
- 适合作为开发参考

### case/kdcd_impclearance - 实际业务案例

**业务对象**: 进口清关任务单 (`kdcd_impclearance`)

**特点**:
- ✅ 大型实际业务单据（5029 行 DYM 文件）
- ✅ 继承自 `bos_billorgtpl`（单据带组织模板）
- ✅ 包含复杂的业务规则
- ✅ 包含完整的多语言支持（英文）

**包含内容**:
- 表单布局设计
- 字段定义和绑定
- 业务规则（显示/隐藏、锁定/解锁）
- 插件配置
- 列表视图配置
- 移动端适配

### case/kdcd_pcs_costadjustme_ext - 扩展案例

**业务对象**: 成本调整扩展 (`kdcd_pcs_costadjustme_ext`)

**特点**:
- ✅ 扩展类型的元数据
- ✅ 相对较小的文件（97 行）
- ✅ 适合学习扩展开发

---

## 🎯 使用指南

### 1. 作为开发参考

```bash
# 查看基础资料模板案例
cat case/imsc-kdcd_case-dm/datamodel/1.5.0/main/kdcd_case/metadata/kdcd_bos_basetpl_case.dym

# 查看单据模板案例
cat case/imsc-kdcd_case-dm/datamodel/1.5.0/main/kdcd_case/metadata/kdcd_bos_billorgtpl_case.dym
```

### 2. 理解继承关系

通过查看 `ParentId` 和 `InheritPath` 元素，理解：
- 继承了哪个标品模板
- 继承层级有多少
- 如何建立继承链

### 3. 学习字段绑定

在 DYM 文件中查找：
```xml
<TextBoxAp>
  <Binding entity="BonusEntity" property="staffName"/>
  <Caption>员工姓名</Caption>
</TextBoxAp>
```

理解如何将实体字段绑定到 UI 控件。

### 4. 学习业务规则实现

查看复杂业务逻辑：
```xml
<FormRule>
  <PreCondition>billstatus = 'A'</PreCondition>
  <TrueActions>
    <ShowControlAction>
      <Fields>
        <FieldId><Id>kIVBPRmNap</Id></FieldId>
      </Fields>
    </ShowControlAction>
  </TrueActions>
</FormRule>
```

---

## 📐 文件生成流程

### 从设计器导出

```
金蝶云苍穹设计器
    ↓
设计表单和实体
    ↓
保存并部署
    ↓
生成 DYM + DYMx
    ↓
放入对应目录结构
```

### 程序化生成（我们的目标）

```
元数据生成器
    ↓
1. 选择标品模板
2. 加载参考案例
3. 应用自定义规则
4. 遵循平台规范
    ↓
生成 DYM 文件
    ↓
符合标准输出格式
```

---

## ✅ 质量检查清单

生成的 DYM 文件应该：

### 结构完整性
- [ ] 包含 `DeployMetadata` 根元素
- [ ] 包含所有必需的顶层元素（Id, Key, EntityId 等）
- [ ] 正确设置继承关系（ParentId, InheritPath）
- [ ] 包含完整的 `FormMetadata` 定义

### 命名规范性
- [ ] `Key` 符合 M1 规范（ISV_模块_对象名）
- [ ] `Isv` 标识正确
- [ ] 字段标识符合 M2 和 R1 规范

### 技术正确性
- [ ] XML 格式良好
- [ ] 所有引用 ID 存在且正确
- [ ] 继承路径有效
- [ ] 时间戳格式正确

### 业务合理性
- [ ] 控件绑定到正确的实体字段
- [ ] 业务规则逻辑清晰
- [ ] 插件配置完整

---

## 🔗 相关资源

- **案例目录**: `d:\p6_ai\AutoMetaGen\case\`
- **技能文档**: [SKILL.md](../SKILL.md)
- **模板选择**: [templates-guide.md](../templates-guide.md)
- **平台规范**: [PLATFORM_SPECIFICATIONS.md](scripts/PLATFORM_SPECIFICATIONS.md)

---

*文档版本：v1.0*  
*最后更新：2026-04-01*  
*用途：定义金蝶云苍穹 DYM 文件的标准输出格式*
