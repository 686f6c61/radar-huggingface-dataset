# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-GGUF es una recolección de cuantizaciones GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada del checkpoint oficial de Meta en formato cuantizado, con énfasis en la fidelidad respecto al original BF16 y en la disponibilidad de múltiples niveles de compresión (desde Q8_0 hasta IQ1_S).

El modelo base es un transformer decoder-only de 8.030.261.312 parámetros (8B) con una ventana de contexto de 128.000 tokens, entrenado por Meta para instrucciones y conversación. Esta versión GGUF conserva la licencia llama3.1 y está pensada para despliegues locales y en servidores con llama.cpp, incluyendo `llama-cli` y `llama-server`, que es compatible con la API de endpoints de Hugging Face.

La relevancia actual de esta ficha radica en que ofrece cuantizaciones verificadas con métricas de divergencia KL y acuerdo top-1 frente al BF16, además de un archivo imatrix propio, lo que permite a desarrolladores elegir el compromiso entre tamaño y calidad con datos concretos en lugar de estimaciones. El repositorio ocupa 72,5 GB e incluye tanto cuantizaciones listas como otras marcadas como pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.312 (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); en la tabla de hardware se indican 64K o 128K segun VRAM |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS-imat, Q6_K, Q8_0, IQ2_S, IQ4_NL, IQ2_XS, Q4_K_S, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S (varias marcadas como pendientes) |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only con atención por cabezas agrupadas (GQA) y RoPE, entrenado con un corpus multilingüe y ajustado por instrucciones. El repositorio no documenta el proceso de entrenamiento original, sino únicamente el proceso de cuantización: se generan archivos GGUF a partir del checkpoint BF16, con un archivo imatrix (`Llama-3.1-8B-Instruct.imatrix` y `Llama-3.1-8B-Instruct-Q4_K_M.imatrix`) usado para las variantes IQ, y se reportan métricas de divergencia KL y acuerdo top-1 frente al BF16 en WikiText-2 y en un conjunto held-out.

La innovación técnica destacable de esta publicación es la transparencia en las métricas de cuantización: para Q5_K_M se reporta KL de 0,006656 y top-1 del 96,235% en WikiText-2; para Q4_K_M, KL de 0,013757 y top-1 del 94,721%; y para IQ4_XS-imat, KL de 0,026609 y top-1 del 92,353%. Los archivos marcados como pendientes indican que los tipos de tensor se ajustaron al tamaño de una cuantización pública de referencia, no que se hayan validado con las mismas métricas. Se recomienda llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento de propósito general y respuesta a preguntas.
- Generación de código y matemáticas a nivel de modelo de 8B (sin benchmarks publicados en esta ficha).
- Soporte de tool calling y function calling según las capacidades del modelo base, no verificadas en esta cuantización.
- Capacidades multilingües limitadas según los metadatos del repositorio: inglés y coreano.
- Ejecución local en CPU, CUDA y Metal mediante llama.cpp, con `llama-cli` y `llama-server`.
- Compatibilidad con la API de endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think en esta publicación.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 4090 o RTX 3090 (24 GB): usar Q5_K_M (5,7 GB) con contexto de 64K para asistentes de código y chat técnico sin depender de la nube.
- Servidor de inferencia ligero con llama-server: exponer el modelo vía API compatible con OpenAI para integrarlo en aplicaciones internas con contexto de hasta 128K en GPUs de 32 GB o más.
- Prototipado de agentes y tool calling: emplear Q4_K_M (4,99 GB) en pipelines de CI/CD o entornos de desarrollo para validar flujos multi-paso antes de escalar a modelos mayores.
- Procesamiento de documentos largos: aprovechar la ventana de 128K tokens del modelo base para resumen y extracción sobre contratos o informes, eligiendo Q5_K_M en hardware con VRAM suficiente.
- Entornos con memoria muy limitada: usar IQ2_XS (2,6 GB) o IQ1_S (2,0 GB) en portátiles o dispositivos embebidos, asumiendo la pérdida de calidad indicada por las métricas de cuantización.
- Evaluación comparativa de cuantizaciones: emplear los archivos imatrix y las métricas KL/top-1 publicadas para seleccionar el nivel de compresión adecuado en un estudio de calidad frente a tamaño.
- Generación de texto en coreano e inglés: usar el modelo para tareas bilingües limitadas a esos dos idiomas, según los metadatos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio sí publica métricas de fidelidad de cuantización frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q5_K_M | 5,733 GB | 0,006656 | 96,235% | 0,008190 | 95,206% |
| Q4_K_M | 4,994 GB | 0,013757 | 94,721% | 0,017192 | 93,922% |
| IQ4_XS-imat | 4,448 GB | 0,026609 | 92,353% | 0,034046 | 90,961% |

## Requisitos de hardware

- VRAM estimada: desde ~2,0 GB (IQ1_S) hasta ~8,5 GB (Q8_0) solo para los pesos; el contexto adicional consume VRAM proporcional a la longitud de secuencia.
- GPU recomendadas según la tabla del autor: RTX 4090 / RTX 3090 (24 GB) con Q5_K_M y contexto de 64K; RTX 5090 (32 GB) con Q5_K_M y 128K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q5_K_M y 128K; H100 (80 GB) con Q5_K_M y 128K; RTX PRO 6000 Blackwell (96 GB) con Q5_K_M.
- Cabe en GPU de consumo: sí, desde tarjetas de 8 GB (Q4_K_M o IQ4_XS) hasta 24 GB con contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte CUDA, Metal y CPU; también es compatible con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-GGUF | 8B | 128K | llama3.1 | GGUF | Cuantizaciones con métricas KL publicadas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | llama3.1 | safetensors | Modelo base oficial en BF16 |
| Otras cuantizaciones GGUF de Llama 3.1 8B Instruct | 8B | 128K | llama3.1 | GGUF | Disponibilidad variable; no se dispone de datos comparativos en esta información |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ2, IQ1, Q2_K, Q3_K_M, etc.) degradan la calidad; el propio autor las marca como "para uso con memoria limitada".
- Varios archivos están marcados como pendientes y sus tipos de tensor se ajustaron al tamaño de una cuantización pública, sin métricas de validación publicadas.
- El modelo base puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; no se documentan evaluaciones de sesgo en esta publicación.
- Idiomas soportados limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está verificado.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de un despliegue en producción.
- El contexto efectivo depende de la VRAM disponible; la tabla del autor reduce a 64K en GPUs de 24 GB.
- No se garantiza compatibilidad con versiones antiguas de llama.cpp; se requiere el commit indicado o posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Paper de Llama 3.1 (arXiv:2407.21783): https://arxiv.org/abs/2407.21783
