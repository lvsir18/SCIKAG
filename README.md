<p align="center">
  <a href="https://www.tencentcloud.com/act/pro/cps?intl_cps_key=2f4a8cf72cac09dbb3628515d50f836e" target="_blank" rel="sponsored noopener noreferrer">
    <img src="https://lvsir18.github.io/assets/img/tencent-cloud-promo-en.svg?v=2" width="100%" alt="Sponsored: Tencent Cloud International limited-time offer — Lighthouse, CVM cloud servers and databases from $1.68/mo">
  </a>
</p>
<p align="center"><sub>Sponsored</sub> · <strong><a href="https://www.tencentcloud.com/act/pro/cps?intl_cps_key=2f4a8cf72cac09dbb3628515d50f836e" target="_blank" rel="sponsored noopener noreferrer">Tencent Cloud International: Lighthouse, CVM and cloud databases from $1.68/mo →</a></strong></p>

<p align="center">
  <img src="./_static/images/scikag-banner.svg" width="100%" alt="SCIKAG — Knowledge-augmented question answering for biological science">
</p>

<h1 align="center">SCIKAG</h1>

<p align="center">
  <strong>Structured Knowledge-Augmented Question Answering for AI for Science in Biology</strong>
  <br>
  <sub>Knowledge graphs for factual precision. LLMs for connected reasoning. Source literature for traceability.</sub>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue.svg" alt="Apache-2.0 License"></a>
  <a href="https://github.com/OpenSPG/KAG"><img src="https://img.shields.io/badge/Built%20with-OpenSPG%20KAG-2e6cc4" alt="Built with OpenSPG KAG"></a>
  <img src="https://img.shields.io/badge/Domain-AI%20for%20Science-0f766e" alt="AI for Science">
  <img src="https://img.shields.io/badge/Knowledge%20Bases-CAZy%20%7C%20CBM%20%7C%20Ricin-2563eb" alt="CAZy, CBM and Ricin knowledge bases">
</p>

<p align="center">
  <strong>English</strong>
  · <a href="./README_cn.md">简体中文</a>
  · <a href="#overview">Overview</a>
  · <a href="#architecture">Architecture</a>
  · <a href="#knowledge-bases">Knowledge Bases</a>
  · <a href="#quick-start">Quick Start</a>
  · <a href="#user-guide">User Guide</a>
  · <a href="#engineering">Engineering Notes</a>
</p>

<table>
  <tr>
    <td width="25%" align="center"><strong>🧬 Schema-driven</strong><br><sub>Structured biological entities, relations, and events</sub></td>
    <td width="25%" align="center"><strong>📚 100K-scale data</strong><br><sub>Heterogeneous literature and biological data fusion</sub></td>
    <td width="25%" align="center"><strong>🧠 Hybrid reasoning</strong><br><sub>Graph queries, text retrieval, and LLM collaboration</sub></td>
    <td width="25%" align="center"><strong>🔎 Traceable answers</strong><br><sub>Reasoning paths grounded in source passages</sub></td>
  </tr>
</table>

<a id="overview"></a>

SCIKAG (Structured Knowledge-Augmented Generation for Science) is an **AI for Science knowledge-enhanced question-answering project for biology**. Centered on domain knowledge graph construction, it defines schemas for biological entities, relations, and events on top of the open-source [OpenSPG KAG](https://github.com/OpenSPG/KAG) framework, processes and integrates heterogeneous biological data at the scale of hundreds of thousands of records, and combines precise graph queries with the general reasoning ability of large language models. The goal is professional biological QA with traceable evidence and reliable answers.

> This repository is a domain application and engineering extension built on OpenSPG KAG. SCIKAG is the primary project; KAG supplies the underlying knowledge construction, retrieval, and logical-form-guided reasoning capabilities.

> **Scope:** Biology is the primary implementation and validation domain in the current repository, but the SCIKAG architecture is not limited to biological science. By replacing the domain schema, specialist corpora, extraction prompts, knowledge-construction pipeline, and reasoning strategies, SCIKAG can be adapted to medicine, chemistry, materials science, energy, geoscience, and other AI for Science scenarios, as well as professional domains such as law, finance, and industry.

## 🧬 Project Overview

General-purpose LLMs can struggle with knowledge freshness, terminology ambiguity, and unverifiable generation in specialist biological QA. SCIKAG combines biological schemas, structured knowledge graphs, source passages, and LLMs to:

- Represent specialist knowledge through explicit entities, properties, relations, and events.
- Fuse heterogeneous literature, disease, and other biological data into a unified representation.
- Combine exact graph retrieval, text recall, multi-hop reasoning, and language-model reasoning.
- Preserve supporting passages and knowledge sources for review and traceability.
- Extend to new knowledge bases and professional domains through independent schemas and modular data pipelines.

<a id="architecture"></a>

## 🏗️ System Architecture

```mermaid
flowchart LR
    A[Heterogeneous biological data<br/>Literature・Disease・Structured data] --> B[Cleaning and batching]
    B --> C[Domain schema and extraction]
    C --> D[OpenSPG biological knowledge graph]
    D --> E[SCIKAG agent]
    Q[Scientific question] --> E
    E --> F[Exact graph query]
    E --> G[Text and vector retrieval]
    E --> H[LLM and multi-hop reasoning]
    F --> I[Traceable answer]
    G --> I
    H --> I
```

The system has two main stages:

1. **Knowledge construction:** transform source PDFs and structured data into batched corpora, extract entities and relations under domain schemas, and perform standardization, vectorization, and knowledge graph writing.
2. **Knowledge QA:** turn natural-language questions into retrieval and reasoning tasks, combining graph queries, chunk retrieval, logical reasoning, and LLM generation while returning supporting knowledge.

<a id="knowledge-bases"></a>

## 🧫 Biological Knowledge Bases

| Knowledge base | Research focus | Main schema coverage |
| --- | --- | --- |
| [**CAZy**](./kag/examples/CAZy) | Carbohydrate-active enzymes and functional classification | CAZy families, enzymes, substrates, catalytic residues, organisms |
| [**CBM**](./kag/examples/cbm) | Carbohydrate-binding modules | CBM modules and families, carbohydrate polymers, proteins, organisms |
| [**Ricin**](./kag/examples/Ricin) | Ricin-type proteins and related carbohydrate-binding domains | Ricin-type proteins, CBM domains and families, carbohydrate ligands, organisms |

Each knowledge base provides its own schema, builder, solver, and configuration.

Raw PDFs, batched corpora, build data, checkpoints, and QA caches are not published because of dataset size, publication copyright, and runtime-specific state. Reusable schemas, processing scripts, and execution code remain available.

## 📁 Repository Layout

```text
KAG/
├── kag/
│   └── examples/
│       ├── CAZy/
│       ├── cbm/
│       └── Ricin/
│           ├── builder/       # Knowledge construction entry points and prompts
│           ├── reasoner/      # Domain reasoning extensions
│           ├── schema/        # OpenSPG domain schemas
│           ├── scripts/       # PDF conversion and batch search tools
│           ├── solver/        # QA, evaluation, and result inspection
│           └── kag_config.yaml
├── knext/                     # OpenSPG/KAG foundation components
├── docs/
│   └── assets/
│       └── scikag-user-guide/
└── README.md / README_cn.md
```

<a id="quick-start"></a>

## 🚀 Quick Start

### Requirements

- Python 3.10 or later
- Git
- Docker and Docker Compose
- WSL 2 or Hyper-V for Windows deployments
- Accessible OpenAI-compatible LLM and embedding services

### Start OpenSPG/KAG Services

Follow the current deployment requirements in the [official OpenSPG KAG repository](https://github.com/OpenSPG/KAG). A typical Docker Compose setup is:

```bash
curl -sSL https://raw.githubusercontent.com/OpenSPG/openspg/refs/heads/master/dev/release/docker-compose.yml -o docker-compose.yml
docker compose -f docker-compose.yml up -d
```

### Install the Project

```bash
git clone <your-repository-url>
cd KAG

conda create -n scikag python=3.10
conda activate scikag
pip install -e .
```

On Windows, a standard virtual environment can also be used:

```powershell
py -m venv scikag-env
scikag-env\Scripts\activate
pip install -e .
```

### Configure Models and the OpenSPG Project

Open the target knowledge base's `kag_config.yaml` and replace the safe placeholders:

```yaml
base_url: "YOUR_API_BASE_URL"
api_key: "YOUR_API_KEY"

project:
  host_addr: "YOUR_OPENSPG_HOST_ADDR"
  id: "YOUR_OPENSPG_PROJECT_ID"
  namespace: "YOUR_OPENSPG_PROJECT_NAMESPACE"
```

Never commit a configuration containing real credentials to a public repository. Revoke and rotate any key that has entered Git history.

### Build a Knowledge Base

Place prepared Markdown batches in the target knowledge base's `builder/data/` directory, then run:

```bash
cd kag/examples/CAZy
python builder/indexer.py
```

Replace `CAZy` with `cbm` or `Ricin` to build another knowledge base.

### Run Question Answering

```bash
cd kag/examples/CAZy/solver
python eva.py --qa_file questions.json
```

The question file is a JSON array:

```json
[
  {
    "question": "Enter a specialist biological question",
    "answer": "Optional reference answer for evaluation"
  }
]
```

<a id="user-guide"></a>

## 🧑‍💻 User Guide: Developer Mode

This section is adapted from the project's original Word user guide.

<details>
<summary><strong>Expand the complete six-step developer guide and screenshots</strong></summary>

<br>

### Step 1: Start the Services

Start Docker Desktop and verify that the OpenSPG/KAG containers are running.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/01-start-docker.png" alt="Start Docker and KAG services" width="900">
</p>

### Step 2: Enter a Knowledge Base Solver

Using CAZy as an example, run the following from the repository root:

```bash
cd kag/examples/CAZy/solver
```

Replace `CAZy` with `cbm` or `Ricin` for another knowledge base.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/02-cazy-solver-directory.png" alt="CAZy solver directory" width="260">
</p>

### Step 3: Edit the Question File

Edit `questions.json` and update the `question` field in each object. There is no fixed limit on the number or length of questions. Multiple JSON files may be kept for different tasks.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/03-question-json.png" alt="questions.json example" width="900">
</p>

### Step 4: Run Reasoning and QA

```bash
python eva.py --qa_file questions.json
```

`--qa_file` may point to any other question file in the current directory.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/04-run-evaluation-command.png" alt="Run the QA command" width="900">
</p>

### Step 5: Inspect Terminal Output

The terminal reports retrieval, planning, and answer generation while the task is running.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/05-terminal-result.png" alt="Terminal reasoning output" width="900">
</p>

### Step 6: Inspect the Traceable Result

Each run creates a timestamped result such as `hotpotqa_res_<timestamp>.json`. It records the question, reasoning process, cited knowledge-base passages, and final answer. Runtime result files are excluded by `.gitignore`.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/06-reasoning-trace.png" alt="Reasoning trace with supporting passages" width="900">
</p>

</details>

## 🖥️ User Guide: Product Mode

<details>
<summary><strong>Expand the application creation, orchestration, publishing, and integration guide</strong></summary>

<br>

After the services start, open <http://127.0.0.1:8887>. Use the credentials configured for the local deployment. If the upstream default credentials are enabled, change the password immediately after the first login.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/07-product-home.png" alt="KAG product interface" width="900">
</p>

### Step 1: Create an Application

Create a new QA application from the application management page.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/08-create-application.png" alt="Create an application" width="900">
</p>

### Step 2: Orchestrate the Application

On the orchestration page:

- Select the reasoning QA conversation template.
- Attach one or more biological knowledge bases.
- Select the language model.
- Test questions in the Debug panel. Debug runs are intended for testing and do not retain the formal conversation history.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/09-orchestrate-application.png" alt="Orchestrate the SCIKAG application" width="900">
</p>

<p align="center">
  <img src="./docs/assets/scikag-user-guide/10-debug-qa.png" alt="Debug reasoning QA" width="900">
</p>

### Step 3: Publish the Application

Publish the application after verifying its configuration.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/11-publish-application.png" alt="Publish the application" width="900">
</p>

### Step 4: Integrate and Run Standalone QA

After publishing, obtain the generated access URL from the integration page. Open it in a standalone browser window to run specialist biological QA.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/12-integration-url.png" alt="Obtain the integration URL" width="900">
</p>

<p align="center">
  <img src="./docs/assets/scikag-user-guide/13-web-qa-input.png" alt="Web QA input" width="900">
</p>

</details>

## 🔐 Data and Security

- Raw publication PDFs, batched corpora, and local build data are not distributed in this repository.
- `builder/data/`, `raw_pdfs/`, `full_batches/`, checkpoints, database caches, and generated results are excluded by `.gitignore`.
- Published YAML files contain placeholders only; no real API keys, service URLs, or OpenSPG project identifiers are included.
- Follow the licenses, copyright terms, and data-use policies of every third-party publication and biological database.
- This project is intended for research and engineering validation. It does not provide medical diagnosis or clinical decision advice.

<a id="engineering"></a>

## 🧠 Engineering Note: Structured Hallucinations in Long Contexts

### From Model Selection to an Engineering Challenge

Knowledge construction over tens of thousands of biological records requires a model that can understand specialist terminology while preserving strict schema and JSON constraints across long contexts. The project evaluated Qwen, DeepSeek, and other candidate models on context capacity, entity recall, schema adherence, and batch stability. Among the tested models, **DeepSeek-V3.2** provided the strongest long-context capability and the best overall fit for this workload, so it was selected for the final pipeline.

A longer context window, however, does not automatically guarantee stable structured generation. As input length, entity density, and relation complexity increase, an LLM may exhibit **structured-output hallucination** rather than an ordinary factual hallucination: it may understand the source content but drift away from the programmatic contract by omitting required fields, changing key capitalization, mixing dictionaries with lists, or producing unexpected nesting.

In SCIKAG, this local output drift could propagate through the construction pipeline. An NER entity without `category` could reach standardization in an irregular `name` structure and eventually trigger a `KeyError` before graph persistence. Batch retries then amplified a single malformed output into repeated work and an apparently stalled pipeline.

### Contract-Driven, Layered Defenses

SCIKAG does not assume that an LLM will produce perfect JSON on every call. It treats model output as an untrusted boundary that must be constrained, normalized, and validated between generation and graph persistence.

#### Layer 1: Enforce the Schema Contract at Generation Time

[`knowledge_unit_ner.py`](./kag/builder/prompt/default/knowledge_unit_ner.py) promotes the category field from a suggestion to a mandatory output contract. Both English and Chinese prompts require every entity to contain `Category`/`类型`, with `Other`/`其他` as the fallback.

Its `_ensure_category` routine then validates the generated entity again: it fills missing categories, attempts recovery from domain cues associated with CAZy families, enzymes, substrates, organisms, and papers, and checks the result against the active OpenSPG schema. This converts a probabilistic model response into a deterministic interface that downstream code can rely on.

#### Layer 2: Normalize Structure at the Model Boundary

[`std.py`](./kag/builder/prompt/default/std.py) no longer assumes a single response shape. It unfolds dictionaries, lists, and nested lists; accepts variants such as `name`/`Name` and `Category`/`type`/`Type`; and restores `official_name` for entities omitted during standardization.

This layer acts as an **adapter** between the LLM and deterministic application code: limited format drift is tolerated upstream, while downstream components receive a consistent representation.

#### Layer 3: Degrade Gracefully and Isolate Faults

Unrecognized non-dictionary values are skipped at item level instead of aborting the entire batch. Recoverable omissions fall back to the source entity or a default category. This confines the blast radius to an individual entity and prevents a local hallucination from triggering batch-wide rollback and retry amplification.

#### Layer 4: Gate Data Before Graph Persistence

Entity completeness is validated in the NER and standardization stages so that core entities entering [`schema_free_extractor.py`](./kag/builder/component/extractor/schema_free_extractor.py) already contain `name` and `category`. Category inference therefore remains centralized instead of being duplicated with potentially inconsistent rules across downstream modules.

For relations, [`triple.py`](./kag/builder/prompt/default/triple.py) normalizes both standard triple lists and dictionaries containing `subject`, `predicate`, and `object` into `[subject, predicate, object]`, limiting the propagation of model-specific response shapes into the graph.

### Engineering Value

With these controls in place, occasional format hallucinations under long contexts no longer directly become graph-construction failures, resolving the cascading retries caused by missing `category` or `name` fields. More broadly, the solution establishes a reusable pattern for LLM-driven knowledge engineering:

- Constrain generation with explicit output contracts rather than natural-language expectations alone.
- Normalize at the model boundary to isolate provider and model-version differences.
- Use observable, graceful degradation for local failures.
- Admit only structurally validated data into strongly typed systems such as knowledge graphs.

> This section records engineering behavior observed during large-scale biological knowledge construction. Structured-output reliability varies with model version, context length, corpus complexity, and inference provider. A small stress-test batch should be used to validate the output contract before onboarding a new model or dataset.

## ⚠️ Known Issue and Community Collaboration

### Retrieval Differences Between Development and Product Modes

After a knowledge base is built locally with `builder/indexer.py`, the local Solver can perform QA and retrieve its contents correctly. However, after the same knowledge base is associated with a product-side application, retrieval may fail or the overall QA quality may be lower than in the local development environment.

The following screenshot shows the observed behavior: the product-side application completes the QA reasoning workflow but does not retrieve or return relevant passages from the knowledge base constructed in the local development environment.

<p align="center">
  <img src="./docs/assets/scikag-user-guide/14-web-qa-result.png" alt="Product-side QA fails to retrieve passages from the locally constructed knowledge base" width="900">
  <br>
  <sub>Product-side QA result: reasoning completes, but the supporting knowledge does not contain passages from the locally constructed knowledge base.</sub>
</p>

### Cause and Solution

According to the OpenSPG KAG community discussion in [Issue #634](https://github.com/OpenSPG/KAG/issues/634), product mode must first create and initialize the required indexes. Pushing data only from the development environment may not establish the complete index configuration required by the product retrieval path. As a result, an application can be associated with the knowledge base while still failing to recall its contents.

The discussion provides two approaches. They serve different purposes and are not fully equivalent.

#### Method 1: Integrate a Custom Indexer with Product Mode

This is the more complete production-oriented approach when the development pipeline contains custom Extractors, Retrievers, an IndexManager, or other extended components:

1. Follow the OpenSPG [custom private indexer guide](https://openspg.yuque.com/ndx6g9/docs/gl2mveruzwqye368) and register the domain-specific extractor and retriever with a custom `IndexManager`.
2. Package KAG together with these custom components as a Python Wheel (`.whl`).
3. Replace or install the KAG Python package in the `openspg-server` image with that Wheel, then restart the relevant services.
4. Create a knowledge base in product mode, select the registered custom index type, and run the build.
5. Associate the knowledge base with the product application so that product-side construction and retrieval use the matching Extractor and Retriever.

This approach allows product mode to load the custom indexing capabilities developed locally and is more appropriate for long-term deployment. It also requires maintaining the custom package, container image, and component-version compatibility.

#### Method 2: Initialize Indexes in Product Mode, Then Push Development Data

This is the lightweight workflow reported and validated by community users in the Issue and does not require packaging the complete custom indexer first:

1. Create the target knowledge base in product mode.
2. Upload a test document, enable all index types required for QA, and complete one build to initialize the product-side indexes.
3. Ensure that the project ID and OpenSPG server address used by the development environment point to that product-side knowledge base.
4. Enter the corresponding knowledge-base directory and run `python builder/indexer.py` in development mode to push the domain-processed data into the knowledge base whose indexes have already been initialized.
5. Associate the knowledge base with the product application again and repeat the QA test.

This approach is inexpensive and useful for quickly validating product-side QA. However, if the development pipeline relies on custom extraction or retrieval logic that is unavailable in the product container, the product-side graph, retrieved passages, and QA quality may still differ from local results.

When integrating through `SPGServerBridge`, the product-side project configuration is selected through environment variables and loaded from the server rather than directly reusing the local `kag_config.yaml`:

```python
import os

os.environ["KAG_PROJECT_ID"] = "YOUR_OPENSPG_PROJECT_ID"
os.environ["KAG_PROJECT_HOST_ADDR"] = "YOUR_OPENSPG_HOST_ADDR"

from kag.bridge.spg_server_bridge import SPGServerBridge
```

> These approaches are based on official documentation and community experience, and the Issue remains open. Evaluate both execution paths with the same question set and compare retrieved passages, reasoning traces, and final answers. Further discussion and contributions toward a more robust integration workflow are welcome.

## 🗺️ Roadmap

- Document implementation issues, investigation steps, and solutions encountered during development.
- **Domain-oriented data engineering:** design specialized data cleaning, semantic segmentation, entity normalization, and quality-control strategies for different biological domains; reduce noise and ambiguity in heterogeneous corpora; and provide reproducible preprocessing and knowledge-base rebuilding examples to continuously improve extraction and graph construction quality.
- **Local model deployment and domain adaptation:** deploy controllable local LLMs and explore parameter-efficient fine-tuning methods such as LoRA. Domain corpora will be used to strengthen the models' understanding and reasoning over biological terminology, complex relations, and scientific questions. Local models will be systematically compared with API-based models across accuracy, traceability, reasoning stability, latency, and deployment cost to further improve the professional QA and reasoning capabilities of the SCIKAG agent.
- Improve QA evaluation, traceability metrics, and experiment reproduction.
- Extend biological entity and event schemas and cross-knowledge-base reasoning.
- Provide environment-variable-based configuration and automated deployment scripts.

## 🙏 Foundation, Acknowledgements, and Citation

This project uses the knowledge construction, graph retrieval, and logical-form-guided reasoning capabilities of [OpenSPG KAG](https://github.com/OpenSPG/KAG). We thank the OpenSPG/KAG open-source community and original authors.

If this repository is used in research, please also cite KAG:

- [KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation](https://arxiv.org/abs/2409.13731)

```bibtex
@article{liang2024kag,
  title={KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation},
  author={Liang, Lei and Sun, Mengshu and Gui, Zhengke and Zhu, Zhongshu and Jiang, Zhouyu and Zhong, Ling and Zhao, Peilong and Bo, Zhongpu and Yang, Jin and others},
  journal={arXiv preprint arXiv:2409.13731},
  year={2024}
}
```

## 📄 License

This repository is distributed under the [Apache License 2.0](./LICENSE). When citing, modifying, or redistributing upstream OpenSPG/KAG code, also follow its license and copyright notices.
