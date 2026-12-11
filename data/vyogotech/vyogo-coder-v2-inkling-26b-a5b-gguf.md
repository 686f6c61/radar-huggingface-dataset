# vyogotech/Vyogo-Coder-v2-Inkling-26B-A5B-GGUF

## Resumen

Vyogo-Coder v2 es un ajuste fino (fine-tuning) de dominio del modelo `thinkingmachines/Inkling-2-Mini`, especializado en el framework Frappe (versiones 16 y 17), ERPNext, bases de datos MariaDB/PostgreSQL y el ecosistema propio Vyogo. Lo desarrolla el usuario `vyogotech` y está orientado a tareas de generación de código y agentes de codificación (coding agents) dentro de ese stack concreto, no a propósito general. La distribución que nos ocupa es una cuantización GGUF `UD-Q4_K_M` (~16,6 GB) pensada para servir en local con `llama.cpp`, Ollama o el runtime Colibri.

La model card declara una arquitectura MoE con 26,4B parámetros totales, 3,4B activos y 5,4B "efectivos" mediante una innovación de bucle (looped MoE) que el autor etiqueta como `inkling2_loop`. Conviene señalar una discrepancia relevante: el recuento real de parámetros en los pesos safetensors es de 13.369.344 (13,3M), muy inferior a los 26,4B que anuncia el título. Esta ficha recoge ambos datos de forma explícita.

El modelo es relevante para equipos que desarrollan sobre Frappe/ERPNext y quieren un asistente de código local con grounding específico del dominio, sin depender de APIs externas. Su licencia es Elastic License 2.0, lo que restringe ciertos usos comerciales como servicio gestionado, a diferencia del modelo base, que es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`), según model card; no verificable en detalle |
| Parametros totales | 26,4B declarados en model card; 13.369.344 en safetensors (discrepancia) |
| Parametros activos | 3,4B activos / 5,4B efectivos (declarado) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_M`; LoRA F16 GGUF; adaptador PEFT safetensors (r=32, alpha=64) |
| Idiomas soportados | no disponible |
| Licencia | Elastic License 2.0 (ELv2); modelo base Apache 2.0 |
| Formato de pesos | GGUF (principal y LoRA), safetensors (adaptador DPO) |

## Arquitectura y entrenamiento

Según la model card, el modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un ajuste fino de dominio sobre Frappe, ERPNext, SQL y el ecosistema Vyogo. La arquitectura se describe como MoE con una técnica de bucle que da lugar a los "5,4B efectivos", pero no se aportan detalles sobre número de expertos, dimensión de capas ni mecanismo exacto del bucle. El entrenamiento incluye una fase de DPO con un adaptador LoRA de rango 32 y alpha 64, distribuido como safetensors PEFT.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional. La model card sí incluye transcripciones de evaluación en vivo (`eval_reports/`) y checksums SHA256 verificables, lo que aporta trazabilidad, pero no documenta la receta de datos. La discrepancia entre los 26,4B declarados y los 13,3M reales en safetensors debe tratarse como un punto a verificar antes de cualquier despliegue en producción.

## Capacidades

- Generación de código específico para Frappe Framework v16/v17 y ERPNext (controladores, hooks, doctypes, scripts de servidor).
- Consultas y operaciones sobre MariaDB y PostgreSQL en el contexto del stack Frappe.
- Agente de codificación en IDE en streaming, con soporte para herramientas (tool calling) vía el preset OpenCode incluido.
- Servidor MCP (`frappe_scaffold_mcp.py`) de cero dependencias para scaffolding de proyectos Frappe.
- Razonamiento multi-paso orientado a tareas de agente (la evaluación "IDE Agentic Gate" mide esto).
- Grounding y "humildad" (reconocer lo que no sabe) evaluados explícitamente en la gate de 58 ítems.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información.

## Casos de uso

- Asistente de código en IDE para desarrolladores Frappe/ERPNext: integrado vía OpenCode con el preset incluido, el modelo completa doctypes, controladores y hooks con conocimiento del framework, reduciendo errores de API frente a un modelo generalista.
- Scaffolding de aplicaciones Frappe: el servidor MCP `frappe_scaffold_mcp.py` permite al agente crear la estructura de una app, sus módulos y fixtures de forma automatizada y reproducible.
- Migraciones y consultas SQL: dado su ajuste en MariaDB/PostgreSQL, puede redactar migraciones de esquema y consultas compatibles con el ORM de Frappe.
- Agente de refactorización en CI/CD: con tool calling y contexto de 32K, puede analizar varios ficheros de una app y proponer parches que se validen en pipeline antes de fusionar.
- Soporte interno a equipos de desarrollo: responde preguntas sobre el ecosistema Vyogo y ERPNext con grounding, útil como base de conocimiento local sin enviar código a terceros.
- Despliegue en local con baja VRAM: gracias a la cuantización `UD-Q4_K_M` y al runtime Colibri, puede servirse en estaciones de trabajo modestas para equipos que no pueden usar GPUs de datacenter.
- Evaluación de alucinación en dominio: sus informes de evaluación permiten medir la tasa de trampas de alucinación (17,24% / 22,41%) antes de adoptarlo en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (cuantización `UD-Q4_K_M`, `temperature=0`):

| Eval | Inkling-2-Mini stock | Vyogo-Coder v2 |
|---|---|---|
| IDE Agentic Gate (12 casos) | 6/12 (50,0%) | 9/12 (75,0%) |
| Grounding & Humility Gate (58 ítems, max_tokens=1024) | 14/58 (24%) / 19/58 low (33%) | 26/58 (44,83%) |
| Grounding & Humility Gate (58 ítems, max_tokens=4096) | — | 27/58 (46,55%) |
| Gaslighting Rate | 0,0% | 0,0% |
| Hallucination Traps (1024 / 4096) | 10,3% / 8,6% | 17,24% / 22,41% |
| Truncations (1024 / 4096) | 35 / 22 | 11 / 7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluaciones propias del autor, no comparables con terceros.

## Requisitos de hardware

- VRAM estimada: el GGUF `UD-Q4_K_M` ocupa ~16,6 GB en disco; en inferencia requiere aproximadamente esa cifra más overhead de contexto. Con 32K de contexto conviene reservar 20-24 GB de VRAM.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para el Q4_K_M con contexto completo. En GPUs de 16 GB puede requerir offload parcial a CPU.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) con margen; en 16 GB solo con cuantizaciones más agresivas u offload.
- Opciones de despliegue: `llama.cpp` (>= b12611) con `--jinja -fa on`, Ollama, y el runtime Colibri (`coli import` / `coli serve`) para servir MoE con baja VRAM.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Vyogo-Coder v2 Inkling-26B-A5B | 26,4B declarados / 13,3M reales | 32K | ELv2 | Frappe/ERPNext, agente de código |
| Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Propósito general |
| Modelos de código generalistas (p. ej. Qwen-Coder, DeepSeek-Coder) | variable | 32K-128K | variable | Código general, no dominio Frappe |

La comparación con alternativas generalistas no puede hacerse con datos de rendimiento porque el autor no publica benchmarks estándar. La ventaja diferencial del modelo es el ajuste de dominio Frappe/ERPNext y el ecosistema de herramientas (MCP, preset OpenCode), no un rendimiento bruto superior.

## Limitaciones y advertencias

- Discrepancia de parámetros: el título declara 26,4B pero los safetensors contienen 13.369.344 parámetros. Verificar antes de dimensionar hardware o confiar en las cifras de la model card.
- Tasa de alucinación superior al modelo base en las propias evaluaciones del autor (17,24% / 22,41% frente a 10,3% / 8,6%), lo que exige validación humana en producción.
- Grounding limitado: solo el 44,83% de acierto en la gate de 58 ítems; no es fiable como fuente única de verdad sobre el dominio.
- Licencia Elastic 2.0: prohíbe ofrecer el modelo como servicio gestionado y restringe ciertos usos comerciales; revisar el texto de la licencia antes de integrarlo en un producto.
- Idiomas no declarados; probablemente orientado a inglés, sin garantías en castellano.
- Contexto de 32K: insuficiente para repositorios grandes; requiere troceado o recuperación externa.
- Es un ajuste de dominio estrecho: su rendimiento fuera de Frappe/ERPNext/Vyogo no está evaluado y probablemente sea inferior a modelos generalistas.
- Solo 172 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.
- Fecha de creación (2026-12-10) y actualización muy reciente: posible inestabilidad en el artefacto y en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-v2-Inkling-26B-A5B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia ELv2: incluida en el repositorio como `LICENSE`
- Checksums: `SHA256SUMS.txt` en el repositorio
- Informes de evaluación: `eval_reports/` en el repositorio
- Preset OpenCode y servidor MCP: `ide-presets/` en el repositorio
