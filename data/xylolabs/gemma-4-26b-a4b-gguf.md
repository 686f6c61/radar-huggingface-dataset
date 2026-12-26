# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B GGUF es una colección de cuantizaciones en formato GGUF del modelo multimodal google/gemma-4-26B-A4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parámetros totales, de los cuales 4B están activos por token (de ahí la nomenclatura A4B), y procesa entradas de imagen y texto (pipeline image-text-to-text). La ficha se centra en la distribución cuantizada, que reduce el peso del modelo desde el BF16 original hasta 10,6 GB en Q2_K y 16,8 GB en Q4_K_M.

El interés de esta publicación radica en que permite ejecutar un modelo MoE multimodal de 26B parámetros totales en GPUs de consumo de 24 GB o en Apple Silicon, manteniendo una fidelidad medida frente a la referencia BF16 (96,99% de top-1 en Q4_K_M). Incluye sidecars de proyección multimodal (mmproj) en Q8_0 y BF16, así como una matriz de importancia (imatrix) para guiar la cuantización.

La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados son inglés y coreano. La publicación se actualizó en diciembre de 2026 con la sustitución del archivo Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal imagen-texto |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | Hasta 64K con Q4_K_M según el autor; ejemplo de ejecución con -c 8192 |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más sidecars mmproj Q8_0 y BF16) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer de mezcla de expertos con 25,2B parámetros totales y 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamaño equivalente. Es multimodal: acepta imagen y texto como entrada y genera texto. La model card de esta distribución no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la documentación del modelo base y al informe técnico de Gemma 4 (arXiv:2607.02770), no reproducidos aquí.

La innovación técnica de esta publicación es la cuantización con imatrix: se genera una matriz de importancia (archivo gemma-4-26B-A4B-Q4_K_M.imatrix.gguf, 55,66 MB) que guía la asignación de bits por tensor, mejorando la fidelidad de las cuantizaciones bajas. El autor reporta métricas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en GPU completa, evaluadas sobre WikiText-2 (80x512), chat plano (40x512) y texto reservado (40x512). Requiere llama.cpp b8730 o posterior.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Comprensión de imágenes combinada con texto (image-text-to-text) mediante los sidecars mmproj Q8_0 o BF16 y llama-mtmd-cli.
- Ejecución en llama.cpp sobre CUDA, Metal y CPU, con soporte de selección directa desde el Hub (-hf).
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema GGUF/llama-cpp.
- Contexto extenso de hasta 64K tokens en la cuantización Q4_K_M según el autor.
- No se documentan en esta model card capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking; deben verificarse en la documentación del modelo base.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24 GB: cargar Q4_K_M (16,783 GB) con -ngl 99 para ejecutar el MoE multimodal sin depender de la nube, aprovechando que solo 4B parámetros están activos por token.
- Análisis de documentos con imágenes en inglés o coreano: usar llama-mtmd-cli con el sidecar mmproj Q8_0 (806,41 MB) para extraer descripciones, resúmenes o respuestas sobre capturas, diagramas o páginas escaneadas.
- Despliegue en Apple Silicon: emplear Q4_K_M o Q4_K_S (15,433 GB) en Macs con memoria unificada suficiente, aprovechando el backend Metal de llama.cpp para prototipos y demos locales.
- Servicio de chat con contexto largo: configurar -c hasta 64K en Q4_K_M para conversaciones multi-turno o resumen de documentos extensos, con la fidelidad top-1 del 96,99% frente a BF16.
- Evaluación y benchmarking de cuantizaciones: comparar Q2_K (10,582 GB, KL 0,468140) frente a Q8_0 (26,765 GB, KL 0,002474) para elegir el compromiso tamaño-fidelidad según el hardware disponible.
- Integración en pipelines de CI o entornos sin GPU: ejecutar variantes Q3_K_M (13,255 GB) o IQ4_XS (13,915 GB) en CPU con llama.cpp para tareas de generación de texto por lotes donde la latencia no es crítica.
- Base para fine-tuning o destilación posterior: partir de Q8_0 (26,765 GB, top-1 98,16%) como aproximación de alta fidelidad al BF16 cuando no se dispone de la GPU necesaria para el modelo completo.

## Benchmarks y rendimiento

Métricas de fidelidad frente a la referencia BF16 en GPU completa, reportadas por el autor sobre WikiText-2 (80x512), chat plano (40x512) y texto reservado (40x512):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K | 10,582 GB | 0,468140 | 75,36% |
| IQ3_S | 12,221 GB | 0,129965 | 86,74% |
| IQ3_M | 12,392 GB | 0,107997 | 87,79% |
| Q3_K_M | 13,255 GB | 0,094654 | 88,64% |
| IQ4_XS | 13,915 GB | 0,037479 | 92,42% |
| IQ4_NL | 14,439 GB | 0,036390 | 92,56% |
| Q4_K_S | 15,433 GB | 0,027244 | 93,80% |
| Q4_K_M | 16,783 GB | 0,006907 | 96,99% |
| Q5_K_M | 19,038 GB | 0,009131 | 96,14% |
| Q6_K | 22,543 GB | 0,004758 | 97,34% |
| Q8_0 | 26,765 GB | 0,002474 | 98,16% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para estas cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 10,6 GB (Q2_K) hasta 26,8 GB (Q8_0); Q4_K_M ocupa 16,783 GB de pesos.
- GPU recomendadas: el autor indica que cabe en GPUs de 24 GB o más (por ejemplo RTX 4090, A100, H100) y en Apple Silicon Macs; con -ngl 99 se descarga el modelo completo a GPU.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M y hasta 64K de contexto según el autor; en GPUs de 16 GB caben IQ4_XS (13,915 GB) o Q4_K_S (15,433 GB) con margen reducido.
- Opciones de despliegue: llama.cpp (llama-completion, llama-mtmd-cli) con backend CUDA, Metal o CPU; requiere llama.cpp b8730 o posterior. El tag endpoints_compatible sugiere compatibilidad con endpoints, aunque la model card no detalla servidores concretos como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo activa 4B parámetros por token, lo que reduce el coste frente a un denso de 26B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B A4B GGUF (Xylolabs) | 25,2B totales / 4B activos | Hasta 64K (Q4_K_M) | Apache 2.0 | GGUF | Multimodal imagen-texto; 11 cuantizaciones con métricas KL/top-1 |
| google/gemma-4-26B-A4B (BF16) | 25,2B totales / 4B activos | No disponible en esta ficha | Apache 2.0 | Safetensors (presumible) | Modelo base de referencia; requiere GPU de mayor capacidad |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos MoE multimodales comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en esta model card; deben consultarse en la documentación del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; las cuantizaciones bajas (Q2_K, IQ3_S) degradan notablemente la fidelidad (75,36% y 86,74% de top-1) y pueden aumentar errores.
- Limitaciones de contexto o idioma: solo se declaran inglés y coreano; el contexto de 64K está asociado a Q4_K_M y no se verifica para cuantizaciones menores.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben respetarse LICENSE y NOTICE incluidos en el repositorio.
- Caveats para producción: se requiere llama.cpp b8730 o posterior; el archivo Q4_K_M fue reemplazado el 2026-12-03, por lo que conviene fijar versión; las métricas de fidelidad son del autor y se midieron sobre tres conjuntos de evaluación concretos, no sobre benchmarks de tareas; el repo ocupa 179,4 GB en total por incluir todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
