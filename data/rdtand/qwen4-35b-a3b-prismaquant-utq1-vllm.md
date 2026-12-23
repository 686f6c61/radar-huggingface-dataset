# rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm

## Resumen

Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, publicada por el usuario rdtand mediante la herramienta PrismaQuant 1.0 en formato pqx-1.0. El modelo base es un Mixture-of-Experts (MoE) de arquitectura híbrida GatedDeltaNet + QSA, con 40 capas y 256 expertos, y una rama activa (main, etiquetada también como 2.69bit-16GB) que comprime el cuerpo cuantizable a 2,69 bits por parámetro (bpp).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35.000 millones de parámetros totales (con 3.000 millones activos por token) en GPUs de consumo de 12 a 24 GB, o incluso en sistemas de memoria unificada de 32 GB o más. El repositorio incluye tres ramas de tasa de bits (2,22 bpp, 2,69 bpp y 4,10 bpp) que cubren desde GPUs de 12 GB hasta estaciones de trabajo de 48 GB o más, manteniendo una calidad cercana a BF16 en la rama de 4,10 bpp.

El modelo está pensado para inferencia text-only con vLLM mediante el plugin vllm-pqx, y cuenta con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida GatedDeltaNet (30 capas) + QSA (10 capas), 40 capas totales, 256 expertos (top_k=8) |
| Parámetros totales | 35.000 millones (aproximado, según nombre del modelo); 6.645.780.096 parámetros de pesos completos en metadatos del Hub |
| Parámetros activos | 3.000 millones (A3B, aproximado según nombre del modelo) |
| Longitud de contexto | Hasta 32K tokens (KV cache BF16 de 20 KiB/token, ~640 MiB a 32K); estado recurrente de 61,5 MiB por secuencia |
| Tipos de cuantización | UTQ1 (Unrotated Continuous-Rate Trellis Quantization) con precisión mixta PACT; tres ramas: 2,22 bpp, 2,69 bpp y 4,10 bpp |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato pqx-1.0), compatible con vLLM mediante plugin vllm-pqx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina 30 capas de GatedDeltaNet (un mecanismo de atención lineal recurrente) con 10 capas de QSA (atención con compuerta). Esta combinación reduce drásticamente el coste de la caché KV: solo 20 KiB por token en BF16, lo que permite manejar contextos de 32K tokens con ~640 MiB de KV cache, además de un estado recurrente de 61,5 MiB por secuencia. El modelo es un MoE con 256 expertos y top_k=8, lo que activa solo una fracción de los parámetros por token.

La cuantización UTQ1 se aplica sobre 34.130 millones de parámetros cuantizables (0 hojas excluidas) mediante asignación de sensibilidad PACT por capa Linear. La rama principal (2,69 bpp) incorpora además SVH-QAD (una técnica de ajuste de calidad post-cuantización). Los pesos se distribuyen en tres ramas dentro del mismo repositorio: 2,22 bpp (cuerpo de 11,28 GB), 2,69 bpp (cuerpo de 13,29 GB) y 4,10 bpp (cuerpo de 19,33 GB). Todas las ramas incluyen Per-Layer Embeddings (ngram_embedding.safetensors, 10,56 GB fijos) que se mantienen residentes en memoria unificada o GPUs de 32 GB o más, o se transmiten desde RAM del host en GPUs discretas de 12 a 24 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y multilingüe (según etiquetas del Hub).
- Razonamiento y matemáticas: el modelo base Qwen4-35B-A3B está orientado a tareas de razonamiento, aunque no se detallan capacidades específicas en la información disponible.
- Generación de código: no se especifica explícitamente, pero es una capacidad esperable en modelos Qwen de esta familia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: sí, etiquetado como "multilingual".
- Modo thinking: no disponible en la información proporcionada.
- Visión: no, el checkpoint es text-only (sin pesos de encoder visual).
- Audio: no disponible.

## Casos de uso

- Inferencia en GPUs de consumo de 12 GB: la rama 2.22bit-12GB (cuerpo de 11,28 GB) permite ejecutar el modelo en tarjetas como RTX 3060 12G, RTX 4070 o RTX 5070, con streaming automático de los Per-Layer Embeddings desde RAM del host (requiere 24-32 GB de RAM del sistema). Es adecuado para prototipado y despliegues locales con presupuesto de VRAM limitado.
- Despliegue en GPUs de 16 GB: la rama principal 2.69bit-16GB (cuerpo de 13,29 GB) está optimizada para RTX 4080, RTX 5070 Ti, RTX 5080 y AMD RX 9070 XT, con un equilibrio entre calidad (KL held-out de 0,069890, top-1 del 91,52%) y rendimiento (75,75 tok/s en B=1 en GB10).
- Servicio en memoria unificada (DGX Spark 128 GB, Strix Halo): la rama principal se carga completamente residente con CUDA graphs completos y piecewise, alcanzando 75,75 tok/s en B=1 y 242,87 tok/s en B=4, lo que la hace adecuada para entornos de desarrollo con memoria unificada.
- Estaciones de trabajo de 24 GB o más: la rama 4.10bit-24GB (cuerpo de 19,33 GB) ofrece calidad casi sin pérdida (KL de 0,026485, top-1 del 94,88%, PPL de 1,8270) para GPUs como RTX 3090 o RTX 4090 con streaming de PLE, o para GPUs de 48 GB o más con carga completa residente.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens gracias a su KV cache reducida (20 KiB/token), lo que permite mantener historiales largos sin agotar la VRAM.
- Generación de código en producción: aunque no se detalla soporte de tool calling, el modelo base Qwen4-35B-A3B está orientado a tareas de código y puede integrarse en pipelines de CI/CD mediante vLLM, con la ventaja de ejecutarse en GPUs de consumo.
- Investigación en cuantización: el repositorio sirve como referencia para evaluar el impacto de UTQ1 con precisión mixta PACT y SVH-QAD en modelos MoE híbridos, con métricas de KL, top-1 y PPL sobre 61.313 objetivos held-out.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización sobre 61.313 objetivos held-out (0 exclusiones) y rendimiento de decodificación en GB10 (DGX Spark):

| Rama (--revision) | bpp cuantizable | Cuerpo (GB) | Disco total (GB) | KL held-out BF16 (kl_max) | Top-1 | PPL | Decode GB10 B=1 / B=4 / B=16 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---|
| 2.22bit-12GB | 2,2165 | 11,28 | 21,84 | 0,125924 (0,248943) | 88,83% | 1,9715 | 73,06 / 231,30 / 476,03 |
| main / 2.69bit-16GB | 2,6884 | 13,29 | 23,85 | 0,069890 (0,138310) | 91,52% | 1,8738 | 75,75 / 242,87 / 468,50 |
| 4.10bit-24GB | 4,1043 | 19,33 | 29,89 | 0,026485 (0,063833) | 94,88% | 1,8270 | 61,36 / 202,19 / 449,77 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el cuerpo cuantizado ocupa entre 11,28 GB (2,22 bpp) y 19,33 GB (4,10 bpp). Los Per-Layer Embeddings (10,56 GB fijos) se mantienen residentes en memoria unificada o GPUs de 32 GB o más, o se transmiten desde RAM del host en GPUs discretas de 12-24 GB (requiere 24-32 GB de RAM del sistema).
- GPUs recomendadas: RTX 3060 12G, RTX 4070, RTX 5070 (rama 2.22bit-12GB); RTX 4080, RTX 5070 Ti, RTX 5080, AMD RX 9070 XT (rama 2.69bit-16GB); RTX 3090, RTX 4090 con streaming de PLE, o GPUs de 48 GB o más con carga completa residente (rama 4.10bit-24GB); DGX Spark GB10 (128 GB UMA) y Strix Halo para memoria unificada.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más con las ramas correspondientes.
- Opciones de despliegue: vLLM >= 0.36 con PyTorch 2.14 y el plugin vllm-pqx (instalación vía pip install vllm-pqx). Soporta CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120, sm_121a) y ROCm 7.1.4 (RDNA 3/3.5/4: gfx1100, gfx1151, gfx1200, gfx1201). No se mencionan otros motores como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: en GB10, 75,75 tok/s (B=1), 242,87 tok/s (B=4) y 468,50 tok/s (B=16) para la rama principal. Para la rama 2.22bit-12GB: 73,06 / 231,30 / 476,03 tok/s. Para la rama 4.10bit-24GB: 61,36 / 202,19 / 449,77 tok/s. En GPUs discretas de 12-24 GB se recomienda --enforce-eager y --gpu-memory-utilization 0.88.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PrismaQuant-UTQ1 (este) | 35B totales / 3B activos (aprox.) | 32K | Apache 2.0 | Hugging Face (rdtand) | Cuantización UTQ1 en tres ramas (2,22 / 2,69 / 4,10 bpp), text-only, requiere vllm-pqx |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (aprox.) | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo base sin cuantizar; presumiblemente incluye encoder visual (el checkpoint cuantizado es text-only) |
| Otras cuantizaciones de Qwen4-35B-A3B (GGUF, AWQ, GPTQ) | 35B totales / 3B activos (aprox.) | no disponible | Apache 2.0 (según base) | no disponible en la información proporcionada | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica sobre sesgos en la model card; al ser un modelo entrenado principalmente en inglés y multilingüe, puede presentar sesgos propios del dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, existe riesgo de generar contenido incorrecto, especialmente en contextos largos o dominios especializados.
- Limitaciones de contexto o idioma: el contexto máximo es de 32K tokens; el soporte multilingüe está etiquetado pero no se detallan los idiomas concretos ni su calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantengan los avisos de licencia y atribución.
- Caveats para producción: el checkpoint es text-only (sin visión) y requiere el plugin vllm-pqx y vLLM >= 0.36 con PyTorch 2.14; en GPUs discretas de 12-24 GB es necesario streaming de los Per-Layer Embeddings desde RAM del host (24-32 GB de RAM del sistema) y se recomienda --enforce-eager; la rama 2.22bit-12GB tiene una pérdida de calidad notable (KL de 0,125924, top-1 del 88,83%) frente a la rama 4.10bit-24GB (KL de 0,026485, top-1 del 94,88%); el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio PrismaQuant: https://github.com/RobTand/prismaquant
- Plugin vllm-pqx: https://github.com/RobTand/vllm-pqx
- Repositorio pqx-ext: https://github.com/RobTand/pqx-ext
- Índice de wheels ROCm: https://prismaquant.org/whl/rocm714
