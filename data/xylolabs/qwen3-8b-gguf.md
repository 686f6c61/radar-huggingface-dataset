# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-8B, publicada por Xylolabs Inc. con el objetivo de facilitar su ejecución en llama.cpp sobre CUDA, Metal y CPU. Incluye 19 variantes de cuantización que abarcan desde Q8_0 (8,710 GB) hasta IQ1_S (2,116 GB), con métricas de divergencia KL y acuerdo Top-1 frente a los pesos BF16 de referencia.

El modelo base Qwen3-8B tiene 8.190.735.360 parámetros y está orientado a generación de texto conversacional. Xylolabs añade sidecars imatrix (Qwen3-8B-2m.imatrix y Qwen3-8B-imat.imatrix, 10,70 MB cada uno) para mejorar la fidelidad de las cuantizaciones de baja precisión. La ficha se centra en la distribución GGUF; los detalles de arquitectura y entrenamiento del modelo base no se detallan en la información proporcionada.

La relevancia práctica reside en que permite desplegar un modelo de 8B en GPUs de consumo de 12 GB o más y en Apple Silicon con contextos de hasta 32K, manteniendo un acuerdo Top-1 del 96,03% con Q5_K_M y del 93,35% con Q4_K_M respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-8B; cuantización GGUF para llama.cpp) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars imatrix (.imatrix) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen/Qwen3-8B. Lo que sí se detalla es el proceso de cuantización: Xylolabs genera 19 variantes GGUF a partir de los pesos BF16 de referencia, empleando matrices de importancia (imatrix) en las variantes IQ4_XS-imat, con sidecars Qwen3-8B-2m.imatrix y Qwen3-8B-imat.imatrix de 10,70 MB.

La evaluación de fidelidad se realizó con llama.cpp (`-ngl 99 -c 512`) sobre WikiText-2 (80 chunks), un conjunto held-out de 40 chunks y un conjunto de chat de 40 chunks, midiendo divergencia KL media y acuerdo Top-1 frente a BF16. No se indica si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución en llama.cpp sobre CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat mediante `--jinja`.
- Capacidad multilingüe limitada a inglés y coreano según los metadatos.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (5,028 GB) o Q5_K_M (5,851 GB) el modelo cabe en GPUs de 12 GB y ofrece respuestas multi-turno con contexto de hasta 32K, adecuado para prototipos y uso personal sin dependencia de la nube.
- Despliegue en Apple Silicon: las variantes Q4_K_M e inferiores caben en Macs con memoria unificada moderada y se ejecutan vía Metal, permitiendo asistentes de texto offline en portátiles.
- Servicio de generación de texto en servidor con CPU: las variantes IQ3_M o Q3_K_M (en torno a 3,8-4,1 GB) permiten servir el modelo en entornos sin GPU, aceptando una pérdida de fidelidad (acuerdo Top-1 del 87-88%) a cambio de menor huella de memoria.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y Top-1 por tamaño permiten seleccionar el punto de equilibrio precisión/memoria para un presupuesto de VRAM concreto en pipelines de investigación.
- Integración en aplicaciones de chat con plantilla Jinja: el flag `--jinja` habilita el formato de conversación del modelo base, útil para construir interfaces de chat locales con llama-cli o llama-server.
- Generación de texto en coreano e inglés: los idiomas declarados permiten usar el modelo en tareas de redacción o resumen bilingües en esos dos idiomas, aunque no se documenta calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a BF16:

| Quant | Tamano | Wiki KL | Held KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,0015 | 0,0013 | 0,0014 | 98,29% |
| Q6_K | 6,726 GB | 0,0046 | 0,0042 | 0,0045 | 96,75% |
| Q5_K_M | 5,851 GB | 0,0078 | 0,0059 | 0,0066 | 96,03% |
| Q4_K_M | 5,028 GB | 0,0254 | 0,0231 | 0,0233 | 93,35% |
| Q4_K_S | 4,801 GB | 0,0289 | 0,0261 | 0,0264 | 93,12% |
| IQ4_NL | 4,793 GB | 0,0333 | 0,0310 | 0,0312 | 92,54% |
| IQ4_XS | 4,581 GB | 0,0277 | 0,0241 | 0,0284 | 93,07% |
| IQ4_XS-imat | 4,562 GB | 0,0350 | 0,0321 | 0,0347 | 92,35% |
| Q3_K_M | 4,124 GB | 0,0882 | 0,0980 | 0,0721 | 88,17% |
| IQ3_M | 3,896 GB | 0,1066 | 0,1060 | 0,1027 | 87,06% |
| IQ3_S | 3,790 GB | 0,1068 | 0,1062 | 0,1103 | 86,86% |
| IQ3_XXS | 3,370 GB | 0,1684 | 0,1676 | 0,1471 | 83,23% |
| Q2_K | 3,282 GB | 0,1941 | 0,1845 | 0,2879 | 82,55% |
| IQ2_M | 3,052 GB | 0,2832 | 0,3063 | 0,2589 | 78,64% |
| IQ2_S | 2,865 GB | 0,3992 | 0,4228 | 0,3809 | 74,83% |
| IQ2_XS | 2,696 GB | 0,4652 | 0,5661 | 0,4389 | 72,95% |
| IQ2_XXS | 2,490 GB | 0,6952 | 0,7837 | 0,6300 | 67,39% |
| IQ1_M | 2,256 GB | 1,1772 | 1,2976 | 1,1383 | 57,23% |
| IQ1_S | 2,116 GB | 1,9046 | 2,0081 | 1,6795 | 47,27% |

Evaluación con BF16 de referencia, `-ngl 99 -c 512`, WikiText-2 (80 chunks), held-out (40 chunks) y chat (40 chunks).

## Requisitos de hardware

- VRAM estimada: desde ~2,1 GB (IQ1_S) hasta ~8,7 GB (Q8_0) solo para pesos; hay que añadir la caché KV para el contexto elegido.
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o más con Q8_0 y contexto de hasta 32K; también funciona en Apple Silicon vía Metal y en CPU.
- GPU de consumo: sí, en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) usando Q4_K_M o Q5_K_M con margen para contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con soporte CUDA y Metal; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | hasta 32K | GGUF (19 cuants) | apache-2.0 | Cuantizaciones con métricas KL/Top-1 publicadas |
| Qwen/Qwen3-8B | 8,19B | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base de referencia |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19B | no disponible | GGUF | apache-2.0 (heredada) | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_K_M pierden fidelidad de forma notable: IQ2_XXS cae al 67,39% de acuerdo Top-1 e IQ1_S al 47,27%, lo que las hace poco recomendables para producción.
- Los idiomas declarados son solo inglés y coreano; el rendimiento en castellano no está documentado.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se aportan datos específicos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-8B.
- El repositorio ocupa 79,0 GB por incluir todas las variantes; para descargar una sola cuantización hay que seleccionar el archivo concreto.
- Los datos de fidelidad se midieron con `-c 512`; el comportamiento con contextos de 32K puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/accuracy-by-size.csv
