# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen

Qwen3.8-Flash-Next__Qwen4-news es un repositorio de cuantizaciones GGUF publicado por stealth-model en Hugging Face, orientado a llama.cpp y con 668,9 GB de tamaño total. Incluye dos familias de pesos: Qwen4-35B-A3B, el primer Qwen 4 con pesos abiertos (liberado el 4 de diciembre de 2026 bajo Apache 2.0 según la model card), y Qwen3.8-Flash-Next, la vista previa anterior de la arquitectura Qwen 4. El modelo base declarado en los metadatos del Hub es Qwen/Qwen4-35B-A3B y Qwen/Qwen3.8-Flash-Next, con 176.943.899.520 parámetros totales registrados en los metadatos.

La relevancia principal de Qwen4-35B-A3B es su diseño MoE con 35B parámetros totales y solo 3B activos por token, lo que permite ejecutarlo en equipos con 8 GB de VRAM y 32 GB de RAM según la model card, manteniendo la mayor parte de los pesos en RAM del sistema. A esto se añade una ventana de contexto nativa de 1 millón de tokens, soporte de imagen y vídeo mediante proyector multimodal, cuatro niveles de razonamiento (xhigh, high, low y off) y una tabla n-gram de 20B que llama.cpp consulta desde SSD bajo demanda.

La ficha se centra en los datos disponibles en el repositorio y la model card. Conviene señalar que el autor del repositorio (stealth-model / Stealth Models) no es el desarrollador original de los pesos (Qwen / Alibaba), y que algunos datos de la model card son afirmaciones del propio autor que no se han podido verificar de forma independiente en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y proyector multimodal para imagen y vídeo |
| Parametros totales | 176.943.899.520 (metadatos del Hub, agregados del repositorio); Qwen4-35B-A3B: 35B; Qwen3.8-Flash-Next: no disponible |
| Parametros activos | 3B por token en Qwen4-35B-A3B |
| Longitud de contexto | 1.000.000 tokens nativos (Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF: Q4_K_XL, IQ4_XS, Q5_K_XL, Q8_K_XL, IQ3_XXS (en el repo, variante de Unsloth) y proyector mmproj en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta license: other); la model card indica Apache 2.0 para Qwen4-35B-A3B |
| Formato de pesos | GGUF para llama.cpp |
| Tamano del repo | 668,9 GB |
| Descargas | 38.793 |
| Likes | 13 |
| Libreria | gguf |
| Modelo base | Qwen/Qwen4-35B-A3B y Qwen/Qwen3.8-Flash-Next |
| Fecha de creacion / actualizacion | 2026-10-31 / 2026-12-22 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 35B parámetros totales de los que solo 3B se activan por token. Esa proporción permite mantener la mayor parte de los pesos en memoria del sistema y ejecutar la inferencia en GPUs de consumo. La model card describe además una tabla n-gram de 20B parámetros que acompaña al modelo (11,5 GB en la versión estándar y 21,8 GB en Q8_K_XL) y que llama.cpp lee fila a fila desde el SSD, de modo que no consume VRAM y apenas RAM. El contexto nativo es de 1 millón de tokens y el modelo admite entradas de imagen y vídeo mediante un proyector multimodal separado (archivos mmproj). Dispone de cuatro niveles de esfuerzo de razonamiento: xhigh, high, low y off.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineamiento. La model card menciona soporte de MTP (multi-token prediction) en la cabecera de una de las imágenes, sin más detalle técnico. Tampoco se documenta la arquitectura concreta de atención ni innovaciones como decodificación especulativa o atención lineal. La cuantización se realizó con método imatrix, según las etiquetas del repositorio, y la selección de niveles se basó en mediciones de divergencia KL media frente a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076, IQ4_XS 0,053, Q4_K_XL 0,038, Q5_K_XL 0,028 y Q8_K_XL 0,017, con degradación rápida por debajo de IQ3_XXS (0,096 en Q2_K_XL y 0,301 en IQ1_S).

## Capacidades

- Generación de texto conversacional y razonamiento, con cuatro niveles de esfuerzo configurables (xhigh, high, low, off).
- Procesamiento de imagen y vídeo como entrada mediante proyector multimodal mmproj en distintos niveles de precisión.
- Ventana de contexto de 1 millón de tokens nativos, adecuada para documentos extensos y conversaciones multi-turno largas.
- Razonamiento multi-paso y modo de pensamiento configurable; la model card menciona etiquetas think en el contexto de los niveles de razonamiento.
- Ejecución local en llama.cpp con soporte de offload parcial de expertos a CPU (parámetro --n-cpu-moe) y mmap.
- Cuantizaciones GGUF para distintos presupuestos de memoria, desde IQ3_XXS hasta Q8_K_XL.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 1 millón de tokens de contexto, el modelo puede mantener el historial completo de interacciones y documentación de producto sin truncar, y el nivel de razonamiento "low" o "off" reduce la latencia en respuestas simples.
- Análisis de documentos extensos en local: informes, contratos o expedientes de cientos de miles de tokens procesados en un equipo con 8-16 GB de VRAM y 32 GB de RAM usando Q4_K_XL, sin enviar datos a la nube.
- Procesamiento de imagen y vídeo en el borde: con los archivos mmproj (0,46-0,90 GB) se pueden describir, clasificar o resumir imágenes y vídeos en estaciones de trabajo con GPU de consumo.
- Asistente de programación local: el modelo puede integrarse en editores o terminales mediante llama-server con la API compatible con OpenAI (--jinja), aprovechando el contexto largo para incluir repositorios completos.
- Despliegue en portátiles Apple Silicon: las variantes IQ3_XXS (17,2 GB en memoria) e IQ4_XS (20,5 GB) caben en Mac de 24 y 32 GB respectivamente, permitiendo un asistente de razonamiento y visión sin GPU dedicada.
- Investigación en razonamiento con presupuesto variable: los niveles xhigh/high/low/off permiten estudiar el compromiso entre calidad y coste computacional en tareas de razonamiento difícil.
- Servidores de inferencia con GPU de 48 GB o más: la variante Q8_K_XL (40,5 GB en memoria) ofrece calidad casi lossless para cargas de producción en A100, H100 o RTX 6000 Ada.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de StealthMark, el benchmark del propio autor del repositorio, por lo que deben interpretarse con cautela:

| Modelo | StealthMark (v1.10.3) | General Intelligence | Visual Intelligence |
|---|---|---|---|
| Qwen4-35B-A3B | 46,8 | 43,5 | 54,8 |
| Qwen3.6-35B-A3B | 17,6 | no disponible | no disponible |
| Qwen3.8-27B | 47,2 | no disponible | no disponible |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según la model card para Qwen4-35B-A3B:
  - GPU de 8-16 GB con 32 GB de RAM: Q4_K_XL, 24,7 GB en memoria, descarga de 36,2 GB.
  - GPU de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX): IQ4_XS, 20,5 GB en memoria, descarga de 32,0 GB.
  - GPU de 32 GB (RTX 5090): Q5_K_XL, 27,8 GB en memoria, descarga de 43,2 GB.
  - 48 GB de VRAM o más: Q8_K_XL, 40,5 GB en memoria, descarga de 62,3 GB.
  - Mac de 24 GB: IQ3_XXS, 17,2 GB en memoria, descarga de 28,7 GB.
  - Mac de 32-36 GB: IQ4_XS.
  - Mac de 48 GB: Q5_K_XL.
  - Mac de 64 GB o más, AMD Strix Halo, NVIDIA DGX Spark: Q8_K_XL.
- La tabla n-gram (11,5 GB, o 21,8 GB en Q8_K_XL) se lee desde SSD bajo demanda y no ocupa VRAM.
- Proyector multimodal: mmproj-Q4_K 0,46 GB, Q5_K 0,50 GB, Q6_K 0,52 GB, Q8_0 0,61 GB, F16 0,90 GB.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_XL y 32 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen 4 desde el PR #33626 del 3 de diciembre de 2026; descarga con hf download. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Rendimiento (StealthMark) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B | 1M | Apache 2.0 según model card; repo con qwen-community-1.0 | 46,8 |
| Qwen3.6-35B-A3B | 35B | no disponible | no disponible | no disponible | 17,6 |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | 47,2 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a los modelos citados en la model card y medida con el mismo benchmark del autor. No hay datos independientes para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El repositorio pertenece a stealth-model (Stealth Models), no al desarrollador original de los pesos; la model card mezcla información de Qwen4-35B-A3B y Qwen3.8-Flash-Next en un mismo espacio, lo que puede generar confusión sobre qué archivos corresponden a cada modelo.
- Los datos de parámetros totales del Hub (176,9B) no coinciden con los 35B declarados para Qwen4-35B-A3B, probablemente porque agregan todos los archivos del repositorio; conviene verificar el archivo concreto antes de desplegar.
- Los resultados de StealthMark provienen del propio autor del repositorio y no se han contrastado con benchmarks independientes.
- La licencia presenta ambigüedad: la etiqueta del Hub indica qwen-community-1.0 con license: other, mientras que la model card afirma Apache 2.0 para Qwen4-35B-A3B. Es necesario revisar el archivo LICENSE antes de uso comercial.
- Las cuantizaciones por debajo de IQ3_XXS degradan rápidamente la calidad (KL 0,096 en Q2_K_XL y 0,301 en IQ1_S); la model card advierte que en Q4_K_XL el razonamiento se mantiene pero el detalle visual se resiente.
- Los archivos IQ3_XXS del repositorio son de Unsloth y no coinciden con los de ISTA-DASLab usados en las mediciones del autor; mismo nombre, archivo distinto.
- Requiere una compilación de llama.cpp del 3 de diciembre de 2026 o posterior (PR #33626); versiones anteriores no soportan Qwen 4.
- El tamaño total del repositorio (668,9 GB) obliga a descargar solo los archivos necesarios con patrones --include.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Benchmark StealthMark: https://stealthmark.ai/
- Comparativa Qwen3.8-27B vs Qwen4-35B-A3B: https://stealthmodels.com/compare/qwen3.8-27b-vs-qwen4-35b-a3b
- Página de benchmarks de Qwen4-35B-A3B: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Análisis de cuantizaciones: https://stealthmodels.com/quantized/qwen4-35b-a3b
- Sitio de Stealth Models: https://stealthmodels.com/
- PR de llama.cpp con soporte de Qwen 4: https://github.com/ggml-org/llama.cpp/pull/33626
- Cuantización IQ3_XXS de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
