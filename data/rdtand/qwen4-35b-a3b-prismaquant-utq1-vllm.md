# rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm

## Resumen

Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm es una cuantización mixta de precisión del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario rdtand. El modelo original es un transformer MoE (mixture of experts) de 35.000 millones de parámetros totales con 3.000 millones activos, 256 expertos enrutados con `top_k=8`, 40 capas (30 GatedDeltaNet y 10 de atención completa QSA) y un `lm_head` no atado. La cuantización emplea el formato URTQ1 (`pqx-1.0`, códec trellis cúbico `urtq1_cubic`) y se distribuye en cinco ramas con distintos niveles de bits por peso (de 2,22 a 5,67 bpp) para adaptarse a diferentes presupuestos de VRAM.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo MoE de 35B en GPUs de consumo (desde 12 GB de VRAM) o en configuraciones de hasta 96 GB con pérdida mínima de fidelidad; por otro lado, la integración está diseñada para funcionar directamente en vLLM estándar (`>= 0.36`) mediante el plugin `vllm-pqx` y kernels CUDA/ROCm `pqx-ext`, sin parches al núcleo ni adaptadores externos, incluyendo soporte en ROCm sin parchear.

Es relevante ahora porque las cinco ramas están puntuadas de extremo a extremo con métricas de fidelidad basadas en KL de vocabulario completo frente al profesor BF16 (Fidelity = 100·exp(-KL)), lo que permite comparar trade-offs de precisión y tamaño con números concretos. Todas las ramas son estrictamente text-only: la torre de visión y la cabeza de predicción multi-token (MTP) están eliminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4): 40 capas = 30 GatedDeltaNet + 10 QSA full-attention; 256 expertos enrutados, top_k=8; lm_head no atado; Per-Layer Embeddings (ngram_embedding) con cuantización en anillo K=4 o K=8 |
| Parametros totales | 35B (metadatos del Hub: 6.645.780.096 en la rama principal; el modelo base se describe como 35B MoE) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | URTQ1 (`pqx-1.0`, codec trellis cubico `urtq1_cubic`), precision mixta asignada por PrismaQuant PACT v2.2b y refinada con SVH-QAD; ramas: 2.22 bpp, 2.69 bpp, 3.45 bpp, 4.10 bpp y 5.67 bpp |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion URTQ1 empaquetada en safetensors; libreria vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas compuestas por 30 capas GatedDeltaNet (atención lineal) y 10 capas QSA de atención completa. Dispone de 256 expertos enrutados con top_k=8, 35B parámetros totales y 3B activos, además de Per-Layer Embeddings (PLE) almacenados en `ngram_embedding.safetensors` con cuantización en anillo K=4 o K=8 según la rama.

Sobre ese modelo base se aplica una cuantización de precisión mixta: PrismaQuant PACT v2.2b asigna bits por matriz y por experto, y el resultado se refina con SVH-QAD. La cuantización se distribuye en cinco ramas dentro del mismo repositorio (y ramas de Hugging Face): `q4-12gb-v22b` (2.22 bpp, 20.39 GiB en disco, 81.50% FC70), `q4-16gb-v22b` (2.69 bpp, 22.27 GiB, 87.91% FC70), `q4-20gb-v22b` (3.45 bpp, 25.31 GiB, 93.34% FC70), `q4-24gb-v22b` (4.10 bpp, 37.43 GiB, 95.65% FC70) y `q4-lossless-v22b` (5.67 bpp, 43.64 GiB, 97.47% FC70). Cada rama contiene 30.971 hojas URTQ1 cuantizadas y archivos regulares sin enlaces simbólicos, sellados con `SHA256SUMS` y `migration_receipt.json`.

No se detallan en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Como innovaciones técnicas destacables, la cuantización utiliza un plugin limpio bajo licencia MIT (`vllm-pqx`) y kernels CUDA/ROCm (`pqx-ext`) que se ejecutan sobre vLLM estándar (`>= 0.36`) sin parches al núcleo, incluido ROCm sin parchear.

## Capacidades

- Generación de texto en modo estrictamente text-only (la torre de visión y la cabeza MTP están eliminadas en todas las ramas).
- Razonamiento y modelado de lenguaje mediante la arquitectura MoE con 3B parámetros activos por token.
- Capacidad multilingüe (idiomas declarados: en, multilingual).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes o capacidades de audio/visión.
- Ejecución en vLLM estándar con el plugin `vllm-pqx`; requiere `--language-model-only --trust-remote-code` y falla cerrado si se solicita servicio de visión o MTP.
- Varias ramas de cuantización con diferentes compromisos de fidelidad/tamaño, incluyendo una rama casi sin pérdida (`5.67bit-lossless`, 97.47% FC70).

## Casos de uso

- Inferencia de un MoE de 35B en GPU de consumo de 12 GB: usando la rama `2.22bit-12GB-vram` con `embed_tokens` en RAM del host (9,56 GiB de VRAM) y PLE K=4, con fidelidad FC70 del 81,50%; adecuada para prototipado y pruebas locales.
- Despliegue en GPU de 16 GB: la rama principal `main` (`2.69bit-16GB-vram`) ofrece 87,91% FC70 con 22,27 GiB en disco y PLE K=4 de 9,84 GiB, pensada como opción por defecto para entornos de desarrollo con una sola GPU.
- Servicio en GPU de 20–24 GB o 32 GB totalmente residente: la rama `3.45bit-20GB-vram` alcanza 93,34% FC70 con 25,31 GiB en disco, adecuada para servicios de generación de texto en producción con un único acelerador.
- Streaming de PLE K=8 en 24 GB: la rama `4.10bit-24GB-vram` (95,65% FC70, 37,43 GiB en disco) permite usar una GPU de 24 GB con streaming de los embeddings PLE K=8 o un sistema de 48 GB+ completamente residente.
- Despliegue casi sin pérdida en 64–128 GB UMA o 80–96 GB totalmente residente: la rama `5.67bit-lossless` (97,47% FC70, KL 0,02564) sirve para tareas donde la fidelidad al modelo BF16 es crítica y hay memoria suficiente.
- Servicio en vLLM estándar sin parches: los cinco niveles se sirven con `vllm >= 0.36` y el plugin `vllm-pqx`, lo que facilita integrarlos en clústeres existentes con CUDA o ROCm sin recompilar el motor.
- Evaluación comparativa de cuantizaciones: las métricas FC70, FS210 y AGENT publicadas por rama permiten seleccionar el nivel de cuantización óptimo para un presupuesto de memoria y calidad de servicio dados.

## Benchmarks y rendimiento

| Rama | bpp | Tamano en disco | FC70 (Fidelity / KL / Top-1) | FS210 (Fidelity / KL / Top-1) | AGENT | Referencia comparada |
|---|---|---|---|---|---|---|
| 2.22bit-12GB-vram (`q4-12gb-v22b`) | 2,22 | 20,3907 GiB | 81,50% / 0,20459 / 82,56% | 81,33% / 0,20664 / 82,36% | 56,15% | — |
| main / 2.69bit-16GB-vram (`q4-16gb-v22b`) | 2,69 | 22,2657 GiB | 87,91% / 0,12880 / 86,10% | 87,59% / 0,13248 / 85,98% | 67,05% | supera a Qwen4 omko-ai (IQ2_S), 23,78 GiB totales, 87,66% FC70, KL 0,13166, Top-1 85,63% |
| 3.45bit-20GB-vram (`q4-20gb-v22b`) | 3,45 | 25,3081 GiB | 93,34% / no disponible / no disponible | no disponible | no disponible | — |
| 4.10bit-24GB-vram (`q4-24gb-v22b`) | 4,10 | 37,4277 GiB | 95,65% / 0,04450 / 91,87% | 95,41% / 0,04703 / 91,82% | 85,51% | ligeramente superior a Qwen4 aktor-lab FITQ (4,00 bpw), 37,20 GiB totales, 95,49% FC70, KL 0,04611, Top-1 91,88% |
| 5.67bit-lossless (`q4-lossless-v22b`) | 5,67 | 43,6367 GiB | 97,47% / 0,02564 / 94,02% | 97,36% / 0,02678 / 93,88% | 90,89% | empata/roza a netprojects (Q6_K_XL), 28,31 GiB VRAM + 13,15 GiB RAM, 6,94 QM bpw, 97,46% FC70, Top-1 94,06%, con 1,00 bpw menos en decoder y 4,10 GiB menos de VRAM de decoder |

La fórmula de fidelidad empleada es `Fidelity (%) = 100 * exp(-KL)`, con KL exacto de vocabulario completo en FP64 frente al profesor BF16 oficial. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Ramas y presupuestos de memoria (según la model card):
  - `2.22bit-12GB-vram`: 20,3907 GiB en disco; ~9,56 GiB de VRAM con `embed_tokens` en RAM del host; GPU discreta de 12 GB.
  - `2.69bit-16GB-vram` (rama `main`): 22,2657 GiB en disco; GPU discreta de 16 GB.
  - `3.45bit-20GB-vram`: 25,3081 GiB en disco; GPU discreta de 20–24 GB o sistema de 32 GB totalmente residente.
  - `4.10bit-24GB-vram`: 37,4277 GiB en disco; GPU de 24 GB con streaming de PLE K=8 o sistema de 48 GB+ totalmente residente.
  - `5.67bit-lossless`: 43,6367 GiB en disco; sistema UMA de 64–128 GB o 80–96 GB totalmente residente.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; los tamaños indicados permiten inferir GPU de consumo de 12–24 GB para las ramas bajas y configuraciones de 48–96 GB para las altas.
- Opciones de despliegue: vLLM estándar (`>= 0.36`) con el plugin `vllm-pqx` y kernels `pqx-ext` (`>= 0.4.0`) para CUDA y ROCm (`vllm-rocm >= 0.36`). Lanzamiento obligatorio con `--language-model-only --trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Presupuesto de memoria | Fidelidad FC70 | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PrismaQuant URTQ1 (`main`, 2.69 bpp) | 35B MoE (3B activos) | 22,27 GiB en disco (rama `main`) | 87,91% | Apache-2.0 | 1,57 GiB menos de carga total que omko-ai IQ2_S |
| Qwen4 omko-ai (IQ2_S) | Qwen4 MoE | 23,78 GiB totales | 87,66% | no disponible | Métrica `dequant_ref_only` según la model card |
| Qwen4 aktor-lab FITQ (4,00 bpw) | Qwen4 MoE | 37,20 GiB totales | 95,49% | no disponible | Comparado con la rama 4.10bit (37,38 GiB) |
| netprojects (Q6_K_XL) | Qwen4 MoE | 28,31 GiB VRAM + 13,15 GiB RAM | 97,46% | no disponible | 6,94 QM bpw; comparado con la rama 5.67bit |

No se dispone de información sobre contexto, idiomas o benchmarks estándar de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Todas las ramas son estrictamente text-only: la torre de visión y la cabeza MTP están eliminadas (0 B); hay que lanzar con `--language-model-only --trust-remote-code` y `vllm-pqx` falla cerrado si se solicita visión o MTP.
- Riesgo de alucinación: no se documenta en la información disponible; al tratarse de una cuantización de un modelo base, la fidelidad varía según la rama (81,50% FC70 en la rama de 12 GB frente a 97,47% en la casi sin pérdida).
- La rama `2.22bit-12GB-vram` presenta una fidelidad notablemente menor (81,50% FC70, AGENT 56,15%), por lo que es un compromiso explícito de baja tasa de bits.
- Idiomas soportados declarados: en y multilingual; no se detalla cobertura por idioma ni longitud de contexto.
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial en la información disponible, pero conviene verificar el archivo LICENSE incluido (11.544 B).
- Dependencias específicas: requiere vLLM `>= 0.36` y `pqx-ext >= 0.4.0`; la integración con versiones anteriores no está soportada según la model card.
- Los campos de `config.json` upstream se conservan sin tocar para que vLLM estándar parsee la arquitectura, por lo que no se deben editar manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin vllm-pqx: https://github.com/RobTand/vllm-pqx
- Kernels pqx-ext: https://github.com/RobTand/pqx-ext
- Repositorio de las cinco ramas mencionado en la model card: `rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ` (referenciado como repositorio único con ramas por `--revision`)
