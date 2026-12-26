# rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1

## Resumen

PrismaQuant URTQ1 es una cuantización de precisión mixta de Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales y 3B activos desarrollado por Alibaba/Qwen, publicada por el usuario rdtand bajo el identificador `rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1`. El modelo aplica el formato de pesos URTQ1 (`pqx-1.0`, códec trellis cúbico) con asignación por matriz y por experto mediante PrismaQuant PACT v2.2b y refinado con SVH-QAD.

El repositorio ofrece cinco niveles (ramas) que cubren desde 2,22 bits por peso para GPUs discretas de 12 GB hasta 5,67 bits con fidelidad casi sin pérdida para 64-128 GB. La rama `main` (2,69 bits, 22,27 GiB en disco) alcanza un 87,91 % de fidelidad FC70 con KL de 0,12880 según QuantMark, con inferencia plug-and-play en vLLM >= 0.36 mediante el plugin `vllm-pqx`.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo y en hardware ROCm sin parches al núcleo de vLLM, con un recorte drástico de VRAM (hasta 6,6B de parámetros de pesos según metadatos del Hub) a cambio de sacrificar vision y MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, 40 capas: 30 GatedDeltaNet + 10 QSA full-attention; 256 expertos enrutados, top_k=8; lm_head no atado) |
| Parámetros totales | 35B (3B activos) |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | URTQ1 (`pqx-1.0`), precisión mixta por matriz y por experto; 2,22 / 2,69 / 3,45 / 4,10 / 5,67 bpp |
| Idiomas soportados | inglés, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (URTQ1) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer MoE híbrido con 40 capas: 30 capas GatedDeltaNet (atención lineal/recurrente) y 10 capas QSA de atención completa, más 256 expertos enrutados con top_k=8. La capa de salida `lm_head` no está atada a las embeddings, y el modelo incorpora Per-Layer Embeddings con cuantización en anillo (K=4 o K=8 según la rama).

Esta release de cuantización aplica el codec trellis cúbico URTQ1 con asignación PrismaQuant PACT v2.2b por matriz y por experto, refinada con SVH-QAD en los niveles q4-12gb-v22b a q4-24gb-v22b. El proceso elimina la torre de visión y la cabeza de borrador MTP (0 B), conservando intacto `config.json` para que vLLM >= 0.36 + `vllm-pqx` carguen la arquitectura sin parches. No se detallan en la información el número de tokens de entrenamiento original del modelo base ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto en modo estrictamente text-only (visión eliminada en las cinco ramas).
- MoE con 3B parámetros activos y enrutamiento top-8 sobre 256 expertos.
- Atención híbrida: 30 capas GatedDeltaNet (recurrente/lineal) y 10 QSA (completa).
- Multilingüe, con inglés como idioma principal.
- Inferencia plug-and-play en vLLM >= 0.36 con plugin `vllm-pqx` y kernels CUDA/ROCm `pqx-ext` >= 0.4.0.
- Compatible con ROCm sin parches al núcleo de vLLM.
- No incluye tool calling específico declarado, ni modo thinking, ni audio.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: la rama `2.22bit-12GB-vram` ocupa 20,39 GiB en disco y necesita 9,56 GiB de VRAM con `embed_tokens` en RAM host, permitiendo servir un MoE de 35B en una GPU de 12 GB con 81,50 % FC70.
- Servicio en GPU de 16-24 GB: `main` (2,69 bits, 22,27 GiB) o `4.10bit-24GB-vram` (37,43 GiB) para entornos con 16 o 24 GB de VRAM y máxima fidelidad dentro de ese presupuesto.
- Inferencia multiusuario en vLLM: la librería `vllm` y el plugin `vllm-pqx` permiten desplegar con `--language-model-only --trust-remote-code`, integrándose en servidores OpenAI-compatibles.
- Entornos ROCm/AMD: kernels `pqx-ext` >= 0.4.0 con soporte CUDA y ROCm, utilizable en clústeres AMD sin parches personalizados.
- Servidores con memoria unificada (UMA) de 64-128 GB: la rama `5.67bit-lossless` (43,64 GiB, 97,47 % FC70) ofrece calidad casi sin pérdida en equipos tipo Apple o servidores UMA.
- Experimentación y benchmarks de cuantización: el repositorio incluye SHA256SUMS, `migration_receipt.json` y telemetría QuantMark para validar reproducibilidad en investigación.
- Selección de compromiso calidad/tamaño: cinco ramas con métricas KL, Top-1 y AGENT documentadas facilitan elegir el nivel según presupuesto de VRAM.

## Benchmarks y rendimiento

Los datos de QuantMark del autor son los siguientes (Fidelity = 100 · exp(-KL), KL FP64 contra el profesor BF16 oficial; `served_vllm_exact=True`):

| Rama | bpp | Disco (GiB) | FC70 | KL | Top-1 | FS210 | AGENT |
|---|---|---|---|---|---|---|---|
| 2.22bit-12GB-vram | 2,22 | 20,39 | 81,50 % | 0,20459 | 82,56 % | 81,33 % | 56,15 % |
| main / 2.69bit-16GB-vram | 2,69 | 22,27 | 87,91 % | 0,12880 | 86,10 % | 87,59 % | 67,05 % |
| 3.45bit-20GB-vram | 3,45 | 25,31 | 93,34 % | no disponible | no disponible | no disponible | no disponible |
| 4.10bit-24GB-vram | 4,10 | 37,43 | 95,65 % | 0,04450 | 91,87 % | 95,41 % | 85,51 % |
| 5.67bit-lossless | 5,67 | 43,64 | 97,47 % | 0,02564 | 94,02 % | 97,36 % | 90,89 % |

Comparaciones ofrecidas por el autor: la rama `main` supera al líder en ≤24 GiB `Qwen4 omko-ai (IQ2_S)` (23,78 GiB, 87,66 % FC70, KL 0,13166) con 1,57 GiB menos de payload total; `4.10bit-24GB-vram` supera en KL a `Qwen4 aktor-lab FITQ` (4,00 bpw, 37,20 GiB, 95,49 % FC70); `5.67bit-lossless` iguala a `netprojects (Q6_K_XL)` (41,46 GiB, 97,46 % FC70) con 1,00 bpw menos.

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: de 9,56 GiB (rama 2.22 bits, con `embed_tokens` en RAM host) a 9,84 GiB de PLE; el profesor BF16 de referencia requiere 65,22 GiB VRAM + 38,19 GiB RAM = 103,41 GiB en total.
- GPU recomendadas: GPU discreta de 12 GB (rama 2.22 bits), 16 GB (main), 20-24 GB o 32 GB residente (3.45 bits), 24 GB con streaming K=8 o 48 GB+ residente (4.10 bits), 64-128 GB UMA o 80-96 GB (5.67 bits).
- Cabe en GPU de consumo: sí, en GPUs de 12 GB con `embed_tokens` en RAM host; y en 16/24 GB con las ramas intermedias.
- Opciones de despliegue: vLLM >= 0.36 con `vllm-pqx`, kernels `pqx-ext` >= 0.4.0 para CUDA/ROCm, con `--language-model-only --trust-remote-code`; no se mencionan otras (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño total | FC70 | KL | Licencia | Notas |
|---|---|---|---|---|---|
| PrismaQuant URTQ1 main (este) | 22,21 GiB payload | 87,91 % | 0,12880 | Apache-2.0 | servido en vLLM exacto |
| Qwen4 omko-ai (IQ2_S) | 23,78 GiB | 87,66 % | 0,13166 | no disponible | `dequant_ref_only` |
| Qwen4 aktor-lab FITQ (4,00 bpw) | 37,20 GiB | 95,49 % | 0,04611 | no disponible | `dequant_ref_only` |
| netprojects (Q6_K_XL) | 41,46 GiB | 97,46 % | no disponible | no disponible | `dequant_ref_only`, 6,94 bpw |

## Limitaciones y advertencias

- Las cinco ramas son estrictamente text-only: visión y MTP eliminados (0 B); hay que lanzar con `--language-model-only --trust-remote-code` y `vllm-pqx` falla si se solicita visión o MTP.
- Riesgo de alucinación inherente a modelos de 35B cuantizados a baja precisión (2,22 bits con 81,50 % de fidelidad y 56,15 % en AGENT presentan pérdida significativa).
- Los resultados de Benchmark son del autor y algunos de los modelos comparados usan `dequant_ref_only`, no inferencia exacta.
- Dependencia de plugins externos (`vllm-pqx` y `pqx-ext`) y de versiones concretas (vLLM >= 0.36, `pqx-ext` >= 0.4.0).
- Licencia Apache-2.0 declarada; no se detallan restricciones adicionales.
- Contexto, idioma completo y throughput no están documentados; el idioma principal es inglés y "multilingual" es la única indicación secundaria.
- No hay datos de sesgos del modelo base ni de validación de contexto largo.

## Enlaces

- https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin vLLM: https://github.com/RobTand/vllm-pqx
- Kernels CUDA/ROCm: https://github.com/RobTand/pqx-ext
- Repositorio referido en la model card: https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ (rama principal en la model card)
