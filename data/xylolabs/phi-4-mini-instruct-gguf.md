# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es un repositorio de cuantizaciones GGUF de Xylolabs sobre el modelo microsoft/Phi-4-mini-instruct (commit `cfbefacb`), calibradas con matrices de importancia (imatrix) para su uso con llama.cpp. El modelo original es un transformer denso de 3.836 millones de parámetros desarrollado por Microsoft, orientado a generación de texto conversacional, razonamiento y código en un formato compacto.

La relevancia de este repositorio radica en su rango de cuantizaciones: desde `IQ1_S` (1,16 GB) hasta `Q8_0` (4,08 GB), con una cuidadosa documentación de calidad medida como divergencia KL y acuerdo top-1 frente a la referencia BF16. Esto permite desplegar el modelo en hardware muy limitado, desde mini-PCs hasta GPUs consumer, manteniendo cotas de degradación conocidas y cuantificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card indica que Q8_0 cabe en 12 GB con 32K de contexto) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente, microsoft/Phi-4-mini-instruct, es un transformer denso de aproximadamente 3.836 millones de parámetros. Este repositorio no reentrena el modelo: genera cuantizaciones GGUF del checkpoint BF16 `cfbefacb` mediante `llama.cpp`, utilizando matrices de importancia (imatrix) para calibrar la asignación de bits por tensor.

Las cuantizaciones cubren desde `IQ1_S` hasta `Q8_0`. La model card proporciona métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa fuera del conjunto de calibración, lo que permite elegir el compromiso entre tamaño y calidad de forma informada. El autor indica además que `Q4_K_M` se reconstruyó el 2026-12-09 con una nueva matriz de importancia.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`).
- Razonamiento, código y matemáticas (capacidades heredadas de Phi-4-mini-instruct).
- Compatible con `llama.cpp` y con servidores OpenAI-compatibles (`endpoints_compatible`).
- Ejecución en local y en entornos sin GPU dedicada gracias a las cuantizaciones de baja precisión.
- Cuantización calibrada con imatrix para mejorar la calidad en bits bajos.

## Casos de uso

- Asistente conversacional en local: desplegando `Q4_K_M` (2,67 GB) con llama.cpp o Ollama para un chatbot en un portátil sin GPU dedicada.
- Generación de código en entornos con recursos limitados: el modelo hereda capacidades de programación y puede integrarse en editores o agentes CLI que invoquen `llama-cli` o un servidor compatible con OpenAI.
- Automatización de tareas de texto en servidores pequeños: clasificación, resumen y reescritura con un consumo de disco de 1,5-3 GB según la cuantización elegida.
- Prototipado rápido de aplicaciones LLM: sustitución directa de un endpoint OpenAI-compatible por un servidor local con llama.cpp.
- Experimentos de investigación sobre cuantización: la tabla de divergencia KL y top-1 permite comparar el impacto de cada nivel de compresión.
- Despliegue en Raspberry Pi, mini-PCs o edge con `IQ2_S`/`IQ3_XXS`: tamaños por debajo de 1,7 GB hacen viable la inferencia en dispositivos de 4-8 GB de RAM.
- Evaluación de pipelines de agentes con contexto moderado en 12 GB de VRAM usando `Q8_0` (4,08 GB) con 32K de contexto.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para el modelo cuantizado. Sí publica fidelidad frente a la referencia BF16 en WikiText-2 y en un conjunto de prosa fuera de calibración, expresada como divergencia KL media y acuerdo top-1:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,16 GB | 2,889930 | 30,98% | 3,557996 | 21,48% |
| IQ1_M | 1,21 GB | 2,374895 | 33,90% | 2,679157 | 28,90% |
| IQ2_XXS | 1,30 GB | 1,285499 | 49,41% | 1,539358 | 43,38% |
| IQ2_XS | 1,39 GB | 0,947987 | 54,69% | 1,057597 | 51,78% |
| IQ2_S | 1,49 GB | 0,793634 | 56,48% | 0,725191 | 59,50% |
| IQ2_M | 1,51 GB | 0,657211 | 59,02% | 0,714306 | 59,12% |
| IQ3_XXS | 1,68 GB | 0,383615 | 68,38% | 0,358735 | 69,98% |
| Q2_K | 1,73 GB | 0,569702 | 62,98% | 0,597137 | 63,81% |
| IQ3_S | 1,90 GB | 0,186840 | 76,90% | 0,190669 | 77,93% |
| IQ3_M | 2,02 GB | 0,159748 | 78,46% | 0,146835 | 80,48% |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03% | 0,114701 | 82,20% |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73% | 0,061631 | 86,32% |
| IQ4_NL | 2,33 GB | 0,068407 | 86,00% | 0,060924 | 86,47% |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34% | 0,048213 | 87,89% |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31% | 0,037154 | 89,72% |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20% | 0,025609 | 91,22% |
| Q6_K | 3,16 GB | 0,045848 | 86,25% | 0,020520 | 92,51% |
| Q8_0 | 4,08 GB | 0,003487 | 96,18% | 0,002397 | 97,36% |

Según la model card, `IQ3_XXS` (1,68 GB) ofrece un mejor compromiso que `Q2_K` (1,73 GB) al ser más pequeño y estar más cerca de la referencia.

## Requisitos de hardware

- `Q8_0` (4,08 GB) cabe en una GPU de 12 GB con 32K de contexto, según la model card.
- `Q4_K_M` (2,67 GB) y `Q4_K_S` (2,35 GB) caben con holgura en GPUs consumer de 4-8 GB (RTX 3050, RTX 4060, RTX 3060).
- Cuantizaciones `IQ2_*` e `IQ3_*` (1,16-2,12 GB) permiten ejecución en CPU o en GPUs de 2-4 GB; las `IQ1_*` son adecuadas para dispositivos muy restringidos a costa de una pérdida sustancial de calidad (top-1 en torno al 30%).
- Despliegue compatible con llama.cpp (`llama-cli`, `llama-server`) y con servidores OpenAI-compatibles; la model card menciona `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | 3,84 B | no disponible (referencia a 32K en model card) | GGUF | MIT | Cuantizaciones imatrix con metricas KL publicadas |
| microsoft/Phi-4-mini-instruct | 3,84 B | no disponible | safetensors | MIT | Modelo base oficial, referencia BF16 |
| Otros repos GGUF del mismo modelo base | no disponible | no disponible | GGUF | MIT | No se han encontrado datos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones `IQ1_*` e `IQ2_XXS` degradan la calidad de forma notable: el acuerdo top-1 frente a la referencia baja al 21-49%. No son adecuadas para producción sensible.
- El modelo hereda los sesgos y el riesgo de alucinación de Phi-4-mini-instruct; no se ha publicado en esta ficha una evaluación específica de seguridad ni de sesgos.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia MIT del repositorio permite uso comercial, pero el usuario debe consultar además la licencia del modelo base (microsoft/Phi-4-mini-instruct) y los ficheros LICENSE y NOTICE incluidos en el repositorio.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para estas cuantizaciones; las métricas de KL/top-1 miden fidelidad al modelo base, no capacidad.
- La model card recomienda `IQ3_XXS` sobre `Q2_K`; conviene revisar la tabla de calidad antes de elegir una cuantización de baja precisión en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
