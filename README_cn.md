<p align="center">
  <a href="https://www.tencentcloud.com/act/pro/cps?intl_cps_key=2f4a8cf72cac09dbb3628515d50f836e" target="_blank" rel="sponsored noopener noreferrer">
    <img src="https://lvsir18.github.io/assets/img/tencent-cloud-promo.svg?v=2" width="100%" alt="腾讯云国际站限时特惠：Lighthouse、CVM 云服务器、云数据库低至 $1.68/月起（推广）">
  </a>
</p>
<p align="center"><sub>推广</sub> · <strong><a href="https://www.tencentcloud.com/act/pro/cps?intl_cps_key=2f4a8cf72cac09dbb3628515d50f836e" target="_blank" rel="sponsored noopener noreferrer">腾讯云国际站热门云产品限时特惠，低至 $1.68/月起 →</a></strong></p>

<p align="center">
  <img src="./_static/images/scikag-banner.svg" width="100%" alt="SCIKAG — 面向生物科学的知识增强问答系统">
</p>

<h1 align="center">SCIKAG</h1>

<p align="center">
  <strong>面向 AI for Science 生物领域的结构化知识增强问答系统</strong>
  <br>
  <sub>用知识图谱约束事实，用大语言模型连接推理，用原始文献支撑答案。</sub>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue.svg" alt="Apache-2.0 License"></a>
  <a href="https://github.com/OpenSPG/KAG"><img src="https://img.shields.io/badge/Built%20with-OpenSPG%20KAG-2e6cc4" alt="Built with OpenSPG KAG"></a>
  <img src="https://img.shields.io/badge/Domain-AI%20for%20Science-0f766e" alt="AI for Science">
  <img src="https://img.shields.io/badge/Knowledge%20Bases-CAZy%20%7C%20CBM%20%7C%20Ricin-2563eb" alt="CAZy, CBM and Ricin knowledge bases">
</p>

<p align="center">
  <a href="./README.md">English</a>
  · <strong>简体中文</strong>
  · <a href="#overview">项目概览</a>
  · <a href="#architecture">系统架构</a>
  · <a href="#knowledge-bases">领域知识库</a>
  · <a href="#quick-start">快速开始</a>
  · <a href="#user-guide">使用指南</a>
  · <a href="#engineering">工程实践</a>
</p>

<table>
  <tr>
    <td width="25%" align="center"><strong>🧬 Schema 驱动</strong><br><sub>生物实体、关系与事件的结构化建模</sub></td>
    <td width="25%" align="center"><strong>📚 十万量级数据</strong><br><sub>多源异构文献与生物数据融合</sub></td>
    <td width="25%" align="center"><strong>🧠 混合推理</strong><br><sub>图谱查询、文本检索与 LLM 协同</sub></td>
    <td width="25%" align="center"><strong>🔎 答案可追溯</strong><br><sub>保留推理过程与原始文献依据</sub></td>
  </tr>
</table>

<a id="overview"></a>

SCIKAG（Structured Knowledge-Augmented Generation for Science）是一个面向 **AI for Science 生物领域**的知识增强问答项目。项目以领域知识图谱构建为核心，在开源 [OpenSPG KAG](https://github.com/OpenSPG/KAG) 框架之上定义生物实体、关系与事件 Schema，处理和融合十万量级的多源异构生物数据，并结合知识图谱的精准查询能力与大语言模型的泛化推理能力，提供可追溯、面向专业问题的生物知识问答。

> 本仓库是在 OpenSPG KAG 基础上开展的领域应用与工程扩展。SCIKAG 是本项目主体；KAG 提供知识构建、检索和逻辑形式引导推理等基础能力。

> **适用范围：** 生物学是 SCIKAG 当前的主要实现与验证场景，但系统架构并不局限于生物领域。通过替换领域 Schema、专业语料、抽取 Prompt、知识构建流水线和推理策略，SCIKAG 可以迁移到医学、化学、材料、能源、地学等其他 AI for Science 场景，也可以扩展到法律、金融、工业等需要可靠专业知识问答的垂直领域。

## 🧬 项目概览

通用大语言模型在生物专业问答中容易受到知识时效性、术语歧义和不可验证生成的影响。SCIKAG 将生物领域 Schema、结构化知识图谱、原始文献片段和大语言模型结合起来，重点解决以下问题：

- 使用明确的实体、属性、关系和事件表达专业生物知识。
- 融合文献、疾病及其他来源的异构数据，形成统一的知识表示。
- 同时使用图谱精确检索、文本召回、多跳推理和语言模型推理。
- 在答案中保留文献片段和知识来源，支持结果追溯与人工核验。
- 通过独立 Schema 和模块化数据流水线扩展新的知识库，并适配不同专业领域。

<a id="architecture"></a>

## 🏗️ 系统架构

```mermaid
flowchart LR
    A[多源生物数据<br/>文献・疾病・结构化数据] --> B[数据清洗与批处理]
    B --> C[领域 Schema 与知识抽取]
    C --> D[OpenSPG 生物知识图谱]
    D --> E[SCIKAG 智能体]
    Q[专业问题] --> E
    E --> F[图谱精确查询]
    E --> G[文本与向量检索]
    E --> H[LLM 泛化与多跳推理]
    F --> I[可追溯答案]
    G --> I
    H --> I
```

系统包含两个主要阶段：

1. **知识构建**：将原始 PDF 和结构化数据转换为批次语料，依据领域 Schema 抽取实体与关系，完成标准化、向量化和知识图谱写入。
2. **知识问答**：将自然语言问题转化为检索与推理任务，联合使用图谱查询、Chunk 检索、逻辑推理和大语言模型生成答案，并返回参考知识。

<a id="knowledge-bases"></a>

## 🧫 生物领域知识库

| 知识库 | 研究主题 | 主要 Schema 内容 |
| --- | --- | --- |
| [**CAZy**](./kag/examples/CAZy) | 碳水化合物活性酶及其功能分类 | CAZy 家族、酶、底物、催化残基、生物体等 |
| [**CBM**](./kag/examples/cbm) | 碳水化合物结合模块 | CBM 模块与家族、碳水化合物聚合物、蛋白质、生物体等 |
| [**Ricin**](./kag/examples/Ricin) | Ricin 型蛋白及相关糖结合结构域 | Ricin 型蛋白、CBM 结构域与家族、糖配体、生物体等 |

三个知识库均提供独立的 Schema、构建入口、问答入口和配置文件。

受数据规模、论文版权和运行缓存限制，原始 PDF、批次语料、构建数据、checkpoint 与问答缓存不会上传至 GitHub。仓库保留可复用的 Schema、处理脚本和运行代码。

## 📁 目录结构

```text
KAG/
├── kag/
│   └── examples/
│       ├── CAZy/
│       ├── cbm/
│       └── Ricin/
│           ├── builder/       # 知识构建入口与 Prompt
│           ├── reasoner/      # 领域推理扩展
│           ├── schema/        # OpenSPG 领域 Schema
│           ├── scripts/       # PDF 转换与批次检索脚本
│           ├── solver/        # 问答、评估与结果分析
│           └── kag_config.yaml
├── knext/                     # OpenSPG/KAG 基础组件
├── docs/
│   └── assets/
│       └── scikag-user-guide/
└── README.md / README_cn.md
```

<a id="quick-start"></a>

## 🚀 快速开始

### 环境要求

- Python 3.10 或更高版本
- Git
- Docker 与 Docker Compose
- Windows 用户需要启用 WSL 2 或 Hyper-V
- 可访问的 OpenAI 兼容 LLM 与向量模型服务

### 启动 OpenSPG/KAG 服务

Docker 编排文件和部署要求以 [OpenSPG KAG 官方仓库](https://github.com/OpenSPG/KAG) 为准。可参考：

```bash
curl -sSL https://raw.githubusercontent.com/OpenSPG/openspg/refs/heads/master/dev/release/docker-compose.yml -o docker-compose.yml
docker compose -f docker-compose.yml up -d
```

### 安装项目

```bash
git clone <your-repository-url>
cd KAG

conda create -n scikag python=3.10
conda activate scikag
pip install -e .
```

Windows 也可以使用 `venv`：

```powershell
py -m venv scikag-env
scikag-env\Scripts\activate
pip install -e .
```

### 配置模型与 OpenSPG 项目

打开目标知识库下的 `kag_config.yaml`，将以下占位符替换为本地配置：

```yaml
base_url: "YOUR_API_BASE_URL"
api_key: "YOUR_API_KEY"

project:
  host_addr: "YOUR_OPENSPG_HOST_ADDR"
  id: "YOUR_OPENSPG_PROJECT_ID"
  namespace: "YOUR_OPENSPG_PROJECT_NAMESPACE"
```

请勿将填写了真实密钥的配置提交到公共仓库。若密钥曾经进入 Git 历史，应立即吊销并重新生成。

### 构建知识库

将准备好的 Markdown 批次数据放入目标知识库的 `builder/data/`，然后运行：

```bash
cd kag/examples/CAZy
python builder/indexer.py
```

将 `CAZy` 替换为 `cbm` 或 `Ricin` 即可构建其他知识库。

### 运行问答

```bash
cd kag/examples/CAZy/solver
python eva.py --qa_file questions.json
```

问题文件采用 JSON 数组：

```json
[
  {
    "question": "请输入需要回答的生物专业问题",
    "answer": "可选的评估参考答案"
  }
]
```

<a id="user-guide"></a>

## 🧑‍💻 使用指南：开发者模式

以下内容整理自项目的《KAG 使用说明》Word 文档。

<details>
<summary><strong>展开开发者模式的 6 步完整指南与截图</strong></summary>

<br>

### 步骤 1：启动服务

启动 Docker Desktop，并确认 OpenSPG/KAG 相关容器正常运行。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/01-start-docker.png" alt="启动 Docker 与 KAG 服务" width="900">
</p>

### 步骤 2：进入知识库问答目录

以 CAZy 为例，从仓库根目录进入：

```bash
cd kag/examples/CAZy/solver
```

如需使用其他知识库，将 `CAZy` 替换为 `cbm` 或 `Ricin`。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/02-cazy-solver-directory.png" alt="CAZy solver 目录" width="260">
</p>

### 步骤 3：编辑问题文件

编辑 `questions.json`，修改每个对象中的 `question` 字段。问题数量和长度不做固定限制，也可以创建多个不同名称的 JSON 文件保存不同任务。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/03-question-json.png" alt="questions.json 示例" width="900">
</p>

### 步骤 4：执行推理问答

```bash
python eva.py --qa_file questions.json
```

`--qa_file` 可以指向当前目录中的其他问题文件。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/04-run-evaluation-command.png" alt="执行问答命令" width="900">
</p>

### 步骤 5：查看终端结果

运行期间会输出检索、规划和答案生成过程。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/05-terminal-result.png" alt="终端推理结果" width="900">
</p>

### 步骤 6：检查可追溯结果

每次运行会产生带时间戳的结果文件，例如 `hotpotqa_res_<timestamp>.json`。其中包含问题、推理过程、引用的知识库文献内容和最终答案。该类运行结果已由 `.gitignore` 排除。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/06-reasoning-trace.png" alt="带参考文献的推理过程" width="900">
</p>

</details>

## 🖥️ 使用指南：产品模式

<details>
<summary><strong>展开产品模式的创建、编排、发布与集成指南</strong></summary>

<br>

服务启动后，在浏览器打开 <http://127.0.0.1:8887>。登录凭据以本地部署配置为准；使用上游默认凭据时，请在首次登录后立即修改密码。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/07-product-home.png" alt="KAG 产品界面" width="900">
</p>

### 步骤 1：创建应用

在应用管理页面创建新的问答应用。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/08-create-application.png" alt="创建应用" width="900">
</p>

### 步骤 2：编排应用

在应用编排页面：

- 选择“推理问答”会话模板。
- 关联一个或多个已经构建的生物知识库。
- 选择语言模型。
- 使用 Debug 区域测试问题。Debug 仅用于调试，不保存正式会话历史。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/09-orchestrate-application.png" alt="编排 SCIKAG 应用" width="900">
</p>

<p align="center">
  <img src="./docs/assets/scikag-user-guide/10-debug-qa.png" alt="Debug 推理问答" width="900">
</p>

### 步骤 3：发布应用

确认配置后发布应用。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/11-publish-application.png" alt="发布应用" width="900">
</p>

### 步骤 4：集成与独立问答

发布后，在“集成”页面获取生成的访问 URL。该地址可在独立浏览器窗口中打开，用于生物专业问答。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/12-integration-url.png" alt="获取集成 URL" width="900">
</p>

<p align="center">
  <img src="./docs/assets/scikag-user-guide/13-web-qa-input.png" alt="Web 问答输入" width="900">
</p>

</details>

## 🔐 数据与安全

- 本仓库不提供原始论文 PDF、批次语料和本地构建数据。
- `builder/data/`、`raw_pdfs/`、`full_batches/`、checkpoint、数据库缓存和运行结果已加入 `.gitignore`。
- 仓库中的 YAML 配置只保留安全占位符，不包含真实 API Key、服务 URL 或 OpenSPG 项目标识。
- 使用第三方论文和生物数据库时，请遵守其许可证、版权及数据使用条款。
- 本项目面向科研与工程验证，不构成医学诊断或临床决策建议。

<a id="engineering"></a>

## 🧠 工程实践：长上下文中的结构化幻觉治理

### 从模型选型到工程挑战

面向万级以上生物数据的知识构建，模型不仅需要理解专业术语，还需要在长上下文中持续遵守严格的 Schema 和 JSON 输出约束。项目对 Qwen、DeepSeek 等模型进行了实际测试，综合比较上下文容量、实体召回、Schema 遵循能力和批处理稳定性后，最终选择了测试模型中长上下文能力最强、整体效果更适合本项目的 **DeepSeek-V3.2**。

但更长的上下文并不自动带来更稳定的结构化输出。随着输入长度、实体密度和关系复杂度上升，LLM 可能出现一种不同于普通事实幻觉的 **结构化输出幻觉（structured-output hallucination）**：模型理解了文本内容，却在输出时偏离程序约定的数据契约，例如遗漏必填字段、改变键名大小写、混用列表与字典，或生成非预期的嵌套结构。

在本项目中，这类偏差沿知识构建链路逐级放大：NER 实体偶发缺少 `category`，标准化阶段可能收到不规则的 `name` 结构，最终在图谱写入前触发 `KeyError`；批处理框架随后重复执行失败任务，使局部生成偏差演化为长时间重试和流水线停滞。

### 契约驱动的多层防御策略

SCIKAG 没有依赖模型“每次都生成完美 JSON”，而是将 LLM 输出视为需要验证和归一化的不可信边界，在生成、解析和图谱写入之间建立分层防御。

#### 第一层：在生成端强化 Schema 契约

[`knowledge_unit_ner.py`](./kag/builder/prompt/default/knowledge_unit_ner.py) 将类别字段从提示性要求提升为强制输出契约：中英文 Prompt 均明确要求每个实体必须包含 `Category`/`类型`，无法确定时返回 `Other`/`其他`。

同时，`_ensure_category` 对模型输出进行二次校验：缺失字段先保底，再结合 CAZy 家族、酶、底物、生物体和论文等领域特征尝试恢复类别，并检查结果是否属于当前 OpenSPG Schema。这样可以把模型的概率性输出转换为下游可依赖的确定性实体接口。

#### 第二层：在解析端建立结构归一化层

[`std.py`](./kag/builder/prompt/default/std.py) 不再假设模型始终返回固定形态，而是将字典、列表和嵌套列表统一展开，兼容 `name`/`Name`、`Category`/`type`/`Type` 等字段变体，并为模型遗漏的实体补充 `official_name`。

这一层本质上是 LLM 与确定性程序之间的 **适配器（adapter）**：上游可以存在有限的格式漂移，下游始终接收统一的数据结构。

#### 第三层：采用软失败与故障隔离

对于无法识别的非字典元素，解析器选择跳过单个异常项，而不是让整个批次失败；对于缺失但可恢复的信息，则使用原始实体或默认类别完成降级。该策略把错误影响范围限制在单个实体，避免一次局部幻觉触发整批数据回滚和重试放大。

#### 第四层：在图谱写入前完成质量门控

当前实现将实体完整性校验集中在 NER 与标准化阶段，确保进入 [`schema_free_extractor.py`](./kag/builder/component/extractor/schema_free_extractor.py) 的核心实体已经具备 `name` 和 `category`，而不是在多个下游模块中重复维护不同的类别推断逻辑。

对于关系结果，[`triple.py`](./kag/builder/prompt/default/triple.py) 进一步将标准三元组列表和 `subject`、`predicate`、`object` 字典统一为 `[subject, predicate, object]`，减少模型输出差异向图结构传播。

### 工程价值

经过上述治理，长上下文中的偶发格式幻觉不再直接演变为图构建异常，`category`/`name` 缺失导致的连锁重试得到解决。更重要的是，这套方案形成了一种适用于 LLM 驱动知识工程的通用原则：

- 用明确的输出契约约束生成，而不是只依赖自然语言指令。
- 在模型边界建立归一化层，隔离供应商和模型版本差异。
- 对局部异常采用可观测、可降级的软失败策略。
- 只让通过结构校验的数据进入知识图谱等强类型系统。

> 这是本项目在大规模生物知识构建中的实际工程经验。“结构化幻觉”的发生概率会受到模型版本、上下文长度、语料复杂度和推理服务的共同影响，因此在扩展新模型或新数据集时，仍建议先通过小批量压力测试验证输出契约。

## ⚠️ 已知问题与社区协作

### 开发端与产品端的知识库检索差异

在本地开发端通过 `builder/indexer.py` 构建知识库后，直接运行本地 Solver 可以正常完成 QA 并召回知识库内容；但将同一知识库关联到产品端应用后，产品端可能无法召回相关信息，或整体问答效果弱于本地开发端。

下图展示了该问题的实际表现：产品端能够完成问答推理流程，但未能检索并返回本地开发端所构建知识库中的相关信息片段。

<p align="center">
  <img src="./docs/assets/scikag-user-guide/14-web-qa-result.png" alt="产品端问答过程中未检索到本地知识库信息片段" width="900">
  <br>
  <sub>产品端问答结果：推理流程已执行，但参考知识中未返回本地构建知识库的相关片段。</sub>
</p>

### 原因与解决方案

根据 OpenSPG KAG 社区在 [Issue #634](https://github.com/OpenSPG/KAG/issues/634) 中的讨论，产品端必须先创建并初始化所需索引。仅在开发端构建并推送数据，可能不会为产品端检索链路建立完整的索引配置，因此应用虽然能够关联知识库，却无法正确召回内容。

讨论中给出了两种处理路线。两者适用场景不同，并非完全等价。

#### 方法一：将自定义索引器联动到产品模式

这是更完整的产品化集成方案，适合开发端包含自定义 Extractor、Retriever、IndexManager 或其他二次开发组件的情况：

1. 参考 OpenSPG 的[自定义私域索引器说明](https://openspg.yuque.com/ndx6g9/docs/gl2mveruzwqye368)，将领域索引的抽取器和检索器注册到自定义 `IndexManager`。
2. 将包含这些自定义组件的 KAG 代码打包为 Python Wheel（`.whl`）。
3. 使用该 Wheel 替换或安装 `openspg-server` 镜像中的 KAG Python 包，并重启相关服务。
4. 在产品端创建知识库，选择已经注册的自定义索引类型并执行构建。
5. 将知识库关联到产品端应用，使产品端构建与检索链路使用相互匹配的 Extractor 和 Retriever。

该方法能够让产品端真正加载开发端的自定义索引能力，更适合长期部署，但需要维护自定义软件包、容器镜像以及组件版本的一致性。

#### 方法二：产品端初始化索引后由开发端推送数据

这是 Issue 中由社区验证的轻量实践方案，无需先完成完整的自定义索引器打包：

1. 在产品模式中创建目标知识库。
2. 先上传一份测试文档，选择问答所需的全部索引类型并完成一次构建，以初始化产品端索引。
3. 确认开发端使用的项目 ID 和 OpenSPG 服务地址与该产品端知识库一致。
4. 进入对应知识库目录，在开发端执行 `python builder/indexer.py`，将经过领域流水线处理的数据推送到已经初始化索引的知识库。
5. 在产品端应用中重新关联该知识库并进行问答测试。

该方法实施成本较低，适合快速验证产品端问答；但如果开发端使用了产品容器中不存在的自定义抽取或检索逻辑，产品端的图谱结构、召回结果和问答效果仍可能与本地存在差异。

当通过 `SPGServerBridge` 接入产品端运行环境时，相关配置由项目环境变量指定，并从 Server 端加载，而不是直接复用本地 `kag_config.yaml`：

```python
import os

os.environ["KAG_PROJECT_ID"] = "YOUR_OPENSPG_PROJECT_ID"
os.environ["KAG_PROJECT_HOST_ADDR"] = "YOUR_OPENSPG_HOST_ADDR"

from kag.bridge.spg_server_bridge import SPGServerBridge
```

> 上述方案来自官方文档与社区实践，Issue 目前仍处于开放状态。建议使用同一组问题分别测试本地 Solver 和产品端应用，并对召回片段、推理过程与最终答案进行对比。欢迎继续通过 Issue、讨论或代码贡献完善更稳定的联动方案。

## 🗺️ 后续计划

- 补充项目开发过程中遇到的问题、定位过程和解决方案。
- **领域数据工程优化**：面向不同生物专业领域设计更具针对性的数据清洗、语义切分、实体规范化与质量控制策略，降低异构语料中的噪声和歧义，并补充可复现的数据预处理与知识库重建示例，持续提升知识抽取和图谱构建质量。
- **本地模型部署与领域微调**：部署可控的本地大语言模型，探索 LoRA 等参数高效微调方法，利用专业领域语料增强模型对生物术语、复杂关系和科学问题的理解与推理能力；建立与 API 模型的系统性对比实验，从准确性、可追溯性、推理稳定性、响应效率和部署成本等维度评估不同技术路线，进一步提升 SCIKAG 智能体的专业知识问答与推理效果。
- 完善问答效果评估、可追溯性指标和复现实验。
- 扩展更多生物实体、事件 Schema 与跨知识库联合推理。
- 提供更安全的环境变量配置方式与自动化部署脚本。

## 🙏 技术基础、致谢与引用

本项目使用 [OpenSPG KAG](https://github.com/OpenSPG/KAG) 提供的知识构建、图谱检索和逻辑形式引导推理能力。感谢 OpenSPG/KAG 开源社区及原作者的工作。

如果本项目用于论文或研究，请同时引用 KAG：

- [KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation](https://arxiv.org/abs/2409.13731)

```bibtex
@article{liang2024kag,
  title={KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation},
  author={Liang, Lei and Sun, Mengshu and Gui, Zhengke and Zhu, Zhongshu and Jiang, Zhouyu and Zhong, Ling and Zhao, Peilong and Bo, Zhongpu and Yang, Jin and others},
  journal={arXiv preprint arXiv:2409.13731},
  year={2024}
}
```

## 📄 许可协议

本仓库沿用 [Apache License 2.0](./LICENSE)。引用、修改或再发布上游 OpenSPG/KAG 代码时，请同时遵守其许可证和版权声明。
