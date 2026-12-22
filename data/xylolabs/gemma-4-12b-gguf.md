# Xylolabs/gemma-4-12B-GGUF

## Resumen

`Xylolabs/gemma-4-12B-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-12B`, preparadas por Xylolabs Inc. para su uso con `llama.cpp`. Incluye un rango completo de cuantizaciones calibradas con imatrix, desde `IQ1_S` (3,117 GB) hasta `Q8_0` (12,670 GB), además de proyectores de visión en `Q8_0` y BF16 para entrada multimodal.

El modelo base tiene 11.907.350.576 parámetros (aproximadamente 12B) y está orientado a generación de texto con soporte de entrada multimodal (visión). Su relevancia práctica radica en que permite ejecutar un modelo de ~12B parámetros en GPUs de consumo de 12 GB o en Macs Apple Silicon de 16 GB con cuantizaciones `Q4_K_M`, manteniendo una fidelidad medible frente a BF16 mediante métricas de divergencia KL y acuerdo top-1 publicadas por el autor.

El repositorio declara licencia Apache 2.0 y soporte de idiomas inglés (`en`) y coreano (`ko`). El tamaño total del repo es de 109,4 GB, lo que refleja la inclusión de todas las variantes de cuantización y los proyectores de visión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`; no se detalla en la información proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`, pero no se declara como contexto máximo) |
| Tipos de cuantizacion | `IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ2_M`, `Q2_K`, `IQ3_XXS`, `IQ3_S`, `IQ3_M`, `Q3_K_M`, `IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`; proyectores de visión en `Q8_0` y BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar `gemma-4-12B.imatrix` (15,00 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `google/gemma-4-12B` en la información proporcionada. El repositorio es una cuantización, no un entrenamiento nuevo: el autor indica que las cuantizaciones están calibradas con imatrix a partir del modelo base de Google, lo que implica el uso de una matriz de importancia para asignar bits de forma no uniforme y reducir la degradación en cuantizaciones bajas.

La innovación técnica destacable de este repositorio es la publicación de métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 (40 chunks) y un conjunto held-out (20 chunks), con configuración `-ngl 99 -c 512`. Esto permite elegir una cuantización con criterio cuantitativo en lugar de por tamaño únicamente. También se incluyen proyectores de visión separados (`mmproj`) en `Q8_0` y BF16 para habilitar entrada multimodal con `llama-mtmd-cli`.

## Capacidades

- Generación de texto en inglés y coreano.
- Procesamiento de entrada multimodal (visión) mediante los proyectores `mmproj-gemma-4-12B-Q8_0.gguf` o `mmproj-gemma-4-12B-BF16.gguf` con `llama-mtmd-cli`.
- Ejecución local con `llama.cpp` (versión `b8730` o superior), incluyendo descarga completa a GPU con `-ngl 99`.
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento, código, matemáticas, tool calling o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 12 GB: usar `Q4_K_M` (7,381 GB) para mantener el modelo completo en VRAM y dejar margen para el contexto y el proyector de visión.
- Despliegue en Mac Apple Silicon de 16 GB: `Q4_K_M` o `Q5_K_M` (8,547 GB) permiten ejecutar el modelo con contexto moderado; `Q8_0` (12,670 GB) requiere 16 GB o más.
- Aplicaciones multilingües inglés-coreano: el modelo declara soporte de `en` y `ko`, adecuado para asistentes o generación de contenido en esos dos idiomas.
- Procesamiento de documentos con imágenes: combinando el modelo con `mmproj-gemma-4-12B-Q8_0.gguf` y `llama-mtmd-cli` se puede pasar imagen y texto para tareas de descripción, extracción o respuesta visual.
- Evaluación de compromiso precisión/tamaño: las tablas de KL y top-1 permiten seleccionar `IQ4_XS` (6,635 GB) o `Q3_K_M` (6,087 GB) cuando el hardware es limitado, con una degradación conocida y medida.
- Integración en pipelines de CI/CD o servicios internos: al ser GGUF y compatible con `llama.cpp`, se puede servir con herramientas estándar del ecosistema sin necesidad de GPUs de datacenter.
- Prototipado de asistentes conversacionales con contexto de 8K tokens: el ejemplo oficial usa `-c 8192`, adecuado para conversaciones multi-turno de longitud media.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de fidelidad de cuantización frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| `Q8_0` | 12,670 GB | 0,0026 | 98,20% | 0,0042 | 98,08% |
| `Q6_K` | 9,786 GB | 0,0061 | 97,07% | 0,0085 | 96,57% |
| `Q5_K_M` | 8,547 GB | 0,0125 | 95,82% | 0,0172 | 95,41% |
| `Q4_K_M` | 7,381 GB | 0,0367 | 93,36% | 0,0487 | 92,45% |
| `Q4_K_S` | 7,024 GB | 0,0430 | 92,79% | 0,0578 | 91,49% |
| `IQ4_NL` | 6,976 GB | 0,0483 | 92,22% | 0,0713 | 89,67% |
| `IQ4_XS` | 6,635 GB | 0,0513 | 92,08% | 0,0690 | 89,00% |
| `Q3_K_M` | 6,087 GB | 0,1272 | 86,87% | 0,1742 | 83,84% |
| `IQ3_M` | 5,734 GB | 0,1206 | 87,32% | 0,1662 | 84,94% |
| `IQ3_S` | 5,528 GB | 0,1418 | 86,37% | 0,1872 | 82,77% |
| `IQ3_XXS` | 4,983 GB | 0,2254 | 82,61% | 0,3172 | 77,02% |
| `Q2_K` | 4,830 GB | 0,4365 | 76,70% | 0,6072 | 69,80% |
| `IQ2_M` | 4,505 GB | 0,4348 | 75,75% | 0,6564 | 69,06% |
| `IQ2_S` | 4,213 GB | 0,6354 | 68,14% | 0,8484 | 61,45% |
| `IQ2_XS` | 4,022 GB | 0,8236 | 64,21% | 1,1039 | 57,16% |
| `IQ2_XXS` | 3,702 GB | 1,4068 | 52,72% | 2,7878 | 32,73% |
| `IQ1_M` | 3,337 GB | 2,5240 | 38,64% | 3,2616 | 27,90% |
| `IQ1_S` | 3,117 GB | 3,8299 | 26,18% | 4,9726 | 13,96% |

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` (7,381 GB) cabe en GPUs de 12 GB o más; `Q8_0` (12,670 GB) requiere 16 GB o más.
- El autor indica que el modelo cabe en GPUs de 12 GB o más y en Macs Apple Silicon de 16 GB usando `Q4_K_M`, o en equipos de 16 GB o más con `Q8_0`.
- GPU recomendadas específicas (A100, H100, RTX 4090, etc.): no disponible en la información proporcionada.
- Despliegue: `llama.cpp` versión `b8730` o superior, con `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se mencionan otras opciones (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El autor menciona "full rival comparisons" en `BENCHMARKS.md`, pero el contenido de esas comparaciones no está incluido en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-GGUF` | ~11,9B | no disponible | apache-2.0 | Hugging Face (GGUF) |
| `google/gemma-4-12B` (base) | ~11,9B | no disponible | no disponible en la información proporcionada | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de `Q3_K_M` muestran degradación significativa: `IQ2_XXS` baja al 52,72% de top-1 en WikiText-2 y `IQ1_S` al 26,18%, lo que las hace inadecuadas para tareas que requieran fidelidad.
- El modelo solo declara soporte de inglés y coreano; el rendimiento en castellano no está verificado en la información proporcionada.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas), por lo que no se puede evaluar su calidad en esas áreas a partir de los datos disponibles.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `google/gemma-4-12B`, que no se detalla en la información proporcionada.
- El repositorio ocupa 109,4 GB; descargar solo la cuantización y el proyector necesarios, no el repo completo.
- Requiere `llama.cpp` `b8730` o superior; versiones anteriores pueden no soportar el formato.
- El contexto máximo no está declarado; el ejemplo oficial usa 8192 tokens, pero no debe asumirse como límite superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/accuracy-by-size.csv
