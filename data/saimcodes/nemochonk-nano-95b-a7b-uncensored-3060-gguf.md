# saimcodes/NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF es una cuantización GGUF podada del modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por el usuario saimcodes (Muhammad Saim, National University of Computer and Emerging Sciences). El modelo original es una arquitectura Mixture-of-Experts (MoE) derivada del ecosistema Mistral, con 95,19B parámetros de texto y 512 expertos enrutados por capa. Esta variante aplica poda de expertos (expert pruning) guiada por una matriz de importancia (imatrix) y cuantización Q3_K/Q4_K_M para reducir el peso a 33,15B parámetros almacenados y 15,33 GB en disco.

El objetivo explícito es permitir inferencia local en GPU de consumo con 12 GB de VRAM (RTX 3060) mediante offloading de expertos a CPU (`--n-cpu-moe 16`). Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de gran tamaño en hardware doméstico, sacrificando cobertura de expertos a cambio de viabilidad de memoria. El repositorio incluye artefactos adicionales: una variante 192E reconstruible mediante parche, una comparativa 224E en MXFP4, un proyector de visión F16 y una cabeza de borrador MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada del ecosistema Mistral; 512 expertos enrutados por capa en el modelo padre |
| Parametros totales | 33.153.561.615 (33,15B) en la variante 160E Q3_K; 38,79B en la variante 192E; 44,43B en la 224E MXFP4; el padre declara 95,19B |
| Parametros activos | No disponible (la nomenclatura A7B sugiere ~7B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | Q3_K, Q4_K_M, MXFP4, Q8_0 (caché KV en q8_0), imatrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo padre es un MoE con 512 expertos enrutados por capa y 95,19B parámetros de texto. La variante publicada aquí no es un entrenamiento nuevo, sino un proceso de compresión en dos etapas: selección de un subconjunto menor de expertos (160E, 192E o 224E) mediante una matriz de importancia multidominio (`calibration/imatrix_224_v3.gguf`, 0,25 GB) y cuantización posterior de los pesos enrutados para inferencia en CPU y GPU. Los pesos no enrutados y las capas compartidas se mantienen en precisión más alta (Q4_K_M en la variante recomendada).

No se documentan en la información disponible los datos de entrenamiento del modelo padre, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el modelo base es una variante "Uncensored", lo que implica un ajuste de alineación reducido respecto al original, pero no se detallan los métodos empleados. Como innovaciones técnicas destacables, el repositorio incluye una cabeza de borrador MTP (`mtp-MXFP4-Q8_0.gguf`, 3,53 GB) para decodificación especulativa y un proyector de visión (`mmproj-F16.gguf`, 3,34 GB) para capacidades multimodales opcionales.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`, plantilla Jinja con `--jinja`).
- Razonamiento y respuesta a preguntas de opción múltiple: evaluado en ARC-250 con 80,4% (160E) y 84,8% (192E).
- Tool calling / function calling: evaluado con un conjunto simulado `Tools-8` (8/8) y un conjunto no visto `Tools-24` (22/24 en 160E, 24/24 en 192E).
- Capacidades multimodales opcionales mediante el proyector de visión F16 (comprobación de humo de color 3/3 en CPU con 160E Q3_K).
- Decodificación especulativa opcional mediante la cabeza MTP incluida.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo está diseñado para ejecutarse en una RTX 3060 de 12 GB con offloading de expertos a CPU (`--n-cpu-moe 16`), lo que permite probar un MoE de 33B almacenados en un escritorio doméstico sin GPU de datacenter.
- Asistentes conversacionales privados: al ejecutarse íntegramente en local con llama.cpp, es adecuado para entornos donde los datos no pueden salir de la máquina, siempre que se acepte la licencia Mistral.
- Evaluación de técnicas de poda y cuantización: el repositorio incluye parches (`160-to-192-v3.ncd`, `hi-to-160mx.ncd`) y resultados pareados, lo que lo convierte en un banco de pruebas reproducible para investigar el compromiso entre número de expertos y calidad.
- Prototipado de agentes con tool calling: el modelo aprueba 8/8 en el conjunto simulado de herramientas y 22/24 en el no visto (160E), suficiente para validar pipelines de function calling antes de escalar a un modelo mayor.
- Experimentos de decodificación especulativa: la cabeza MTP incluida permite medir ganancias de latencia en un entorno controlado con llama.cpp.
- Investigación sobre modelos sin alineación: al derivar de una variante "Uncensored", puede usarse para estudiar comportamiento de modelos con filtros reducidos, con las advertencias de seguridad correspondientes.
- Multimodalidad ligera: con el proyector F16 se pueden hacer pruebas de descripción de imágenes en CPU, aunque solo se ha verificado una comprobación de humo de color.

## Benchmarks y rendimiento

| Modelo / variante | Parametros almacenados | Tamano | ARC-250 | Tools-8 (simulado) | Tools-24 (no visto) |
|---|---:|---:|---:|---:|---:|
| 160E · Q3_K (recomendado) | 33,15B | 15,33 GB | 80,4% | 8/8 | 22/24 (91,7%) |
| 192E · Q3_K (parche) | 38,79B | 17,76 GB | 84,8% | 8/8 | 24/24 (100%) |
| 224E · MXFP4 (comparativa) | 44,43B | 26,33 GB | 90,0% | 8/8 | No disponible |
| 160E · MXFP4 (parche) | 33,15B | 18,19 GB | 44 y 45 en ARC-50 (dos ejecuciones CPU) | 8/8 | No disponible |

En pruebas CPU pareadas, la variante 192E respondió correctamente 11 preguntas más de ARC y 15 más de HellaSwag que la 160E, con empate en MMLU. Ambas agotaron el presupuesto de salida en 21 de 50 prompts de trazado de código CUDA. No se han publicado resultados de MMLU, HumanEval o GSM8K con valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB o más para la variante 160E Q3_K con `--n-cpu-moe 16`; la 192E requiere `--n-cpu-moe 20/22` y se recomienda 24-32 GB de RAM del sistema (estimación del autor).
- RAM del sistema: 16 GB o más para 160E; en una prueba con 16 GB solo quedaron 123 MiB libres en el punto más bajo, y en la 192E se llegó a 0,95 MiB libres.
- GPU recomendadas: RTX 3060 de 12 GB (objetivo declarado); la variante 224E MXFP4 se evaluó en Colab T4 con offloading a CPU y no está verificada para caber en una GPU de 24 GB de forma autónoma.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores, con offloading de expertos a CPU.
- Opciones de despliegue: llama.cpp (commit fijado `c6a808e3`), `llama-server` con `--jinja`, `-fa on`, caché KV en q8_0, `-b 256 -ub 128`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor señala que ambas variantes agotaron el presupuesto de salida en 21 de 50 prompts de trazado de código CUDA, lo que sugiere latencia alta en tareas de razonamiento largo con offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk 160E Q3_K (este) | 33,15B | No disponible (ejemplo con 8192) | ARC-250 80,4%; Tools-24 91,7% | Mistral 5 ecosystem open weight | Hugging Face, GGUF |
| NemoChonk 192E Q3_K | 38,79B | No disponible | ARC-250 84,8%; Tools-24 100% | Mistral 5 ecosystem open weight | Parche sobre 160E |
| NemoChonk 224E MXFP4 | 44,43B | No disponible | ARC-250 90,0% | Mistral 5 ecosystem open weight | Hugging Face, GGUF |
| Modelo padre NemoChonk-Nano-95B-A7B-Uncensored | 95,19B | No disponible | No disponible | Mistral 5 ecosystem open weight | Hugging Face |

No se dispone de comparativas con modelos de otras familias (Qwen, Llama, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la cobertura del modelo: la 160E pierde 2 puntos de ARC-250 y 2 preguntas de Tools-24 respecto a la 192E, y 9,6 puntos respecto a la 224E.
- El modelo deriva de una variante "Uncensored", por lo que cabe esperar una alineación de seguridad reducida y mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinación no cuantificado; no hay benchmarks de fidelidad factual en la información disponible.
- En tareas de razonamiento largo (trazado de código CUDA) el modelo agota el presupuesto de salida en 21 de 50 prompts, lo que indica problemas de verbosidad o bucles.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en `MODEL_LICENSE.md` antes de desplegar en producción.
- El tamaño del repositorio (54,5 GB) incluye múltiples artefactos; la descarga completa no es necesaria para usar solo la variante 160E.
- La memoria del sistema es un cuello de botella real: con 16 GB de RAM el margen es de apenas decenas o centenas de MiB durante ejecuciones largas.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- La variante 224E MXFP4 no está verificada para caber en una GPU de 24 GB sin offloading.

## Enlaces

- Hugging Face: https://huggingface.co/saimcodes/NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Repositorio de código y resultados: https://github.com/saim-x/nemochonk-compression
- Resultados pareados v3: https://github.com/saim-x/nemochonk-compression/blob/main/results/v3/summary_v3.json
- Métodos de evaluación: https://github.com/saim-x/nemochonk-compression/blob/main/docs/methods.md
- Guía de reproducción: https://github.com/saim-x/nemochonk-compression/blob/main/docs/reproduce.md
- Checksums SHA-256: https://github.com/saim-x/nemochonk-compression/blob/main/SHA256SUMS
- Licencia del modelo: https://github.com/saim-x/nemochonk-compression/blob/main/MODEL_LICENSE.md
- llama.cpp (revisión fijada): https://github.com/ggml-org/llama.cpp/commit/c6a808e3c4b9dfd7f1691a891137490d6046c223
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
