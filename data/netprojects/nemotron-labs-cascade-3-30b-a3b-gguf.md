# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por NetProjects (Paris Michalas) para su uso con llama.cpp y las aplicaciones construidas sobre el. El modelo original es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado por NVIDIA para coding agentico, uso de herramientas y razonamiento, con una longitud de contexto de 1 millon de tokens.

La arquitectura es hibrida: 52 capas compuestas por 23 capas Mamba-2, 23 capas MoE (128 expertos, 6 activos) y 6 capas de atencion. Esta publicacion no es un modelo nuevo, sino una familia de cuantizaciones GGUF (desde Q8_0 hasta Q2_0) generadas a partir de los pesos BF16 con una importance matrix calculada sobre respuestas del propio modelo a prompts de codigo, agentes, depuracion y matematicas. Destaca la inclusion de la receta propietaria LayerFit, que mejora la fidelidad frente al BF16 a igual tamano de fichero, y la disponibilidad de variantes de 2 bits para equipos con 16 GB de memoria.

Es relevante ahora porque permite ejecutar en local, con llama.cpp, un modelo de 30B orientado a agentes y tool calling con contexto muy largo, algo hasta hace poco reservado a infraestructura de servidor. La ficha se centra en esta publicacion GGUF; los datos de entrenamiento del modelo base de NVIDIA no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 capas (23 Mamba-2, 23 MoE, 6 atencion) |
| Parametros totales | 30B (segun model card; recuento sin verificar) |
| Parametros activos | ~3B por token (MoE, 128 expertos, 6 activos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, Q4_K_XL, IQ4_NL, Q2_0_L, Q2_0_M, Q2_0 (con y sin LayerFit) |
| Idiomas soportados | No disponible (la model card no los enumera; la calibracion LayerFit menciona "varios idiomas") |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Tamano del repo | 205,3 GB (todas las variantes) |
| Libreria / pipeline | gguf / text-generation |
| Descargas / likes | 51.968 descargas, 5 likes |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2 (state space model), capas de mezcla de expertos y capas de atencion en una arquitectura hibrida de 52 capas. La mezcla de expertos usa 128 expertos con 6 activos por token, lo que da un ratio de activacion de aproximadamente el 10% de los 30B parametros totales (~3B activos). Esta combinacion de Mamba-2 y atencion permite manejar ventanas de contexto de hasta 1 millon de tokens con un coste de memoria y computo menor que un transformer denso equivalente.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion) no hay informacion disponible en la model card proporcionada. En cuanto a la cuantizacion, esta publicacion usa una importance matrix (imatrix) calculada a partir de las propias respuestas del modelo a prompts de codigo, agentes, depuracion y matematicas, y la receta LayerFit, que aplica un redondeo optimizado por capas. La model card reporta mejoras de KL divergence del 39% al 84% frente a la misma disposicion de cuantizacion sin LayerFit, con tasas de coincidencia del token top del 88,4%-96,7% frente al BF16. Los ficheros Q2_0 requieren llama.cpp b11960 o superior (la release v1.2.0 funciona).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (46-48 aciertos sobre 50 segun la variante cuantizada).
- Coding agentico: etiquetado explicitamente para "agentic-coding".
- Uso de herramientas (tool use / tool calling): la model card afirma que "tool calls work" en llama.cpp.
- Razonamiento multi-paso orientado a agentes.
- Contexto largo de hasta 1M tokens, util para repositorios y documentos extensos.
- Capacidades multilingues: no disponibles de forma detallada; la calibracion LayerFit menciona "varios idiomas".
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de programacion local en IDE: el modelo puede integrarse mediante llama.cpp en extensiones tipo Continue o Cline para autocompletado, explicacion de codigo y generacion de parches, aprovechando su entrenamiento en coding agentico y su soporte de tool calling.
- Agentes autonomos con contexto de repositorio completo: con 1M tokens de ventana, puede cargar varios ficheros o un subconjunto amplio de un repositorio y razonar sobre dependencias entre modulos sin trocear el contexto.
- Automatizacion de depuracion: dado un stack trace y el codigo relevante, el modelo puede proponer hipotesis y aplicar parches mediante llamadas a herramientas (lectura de ficheros, ejecucion de tests), un flujo para el que fue entrenado explicitamente.
- Ejecucion en portatiles Apple Silicon: las variantes LayerFit-Q2_0 (9,7 GB) y LayerFit-Q2_0_M (13,8 GB) estan pensadas para Macs con 16 GB de memoria, permitiendo uso offline de un modelo de 30B con contexto largo.
- Generacion de codigo en pipelines de CI/CD: mediante llama.cpp como servidor compatible con OpenAI, el modelo puede revisar diffs, generar mensajes de commit o resumir cambios en pull requests.
- Razonamiento matematico asistido: con resultados de 46-48/50 en GSM8K en las variantes cuantizadas, es adecuado para tutoria o resolucion de problemas de nivel escolar y universitario basico en local.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo para soporte de producto, aunque la ausencia de datos de idiomas obliga a validar el comportamiento en castellano antes de produccion.

## Benchmarks y rendimiento

La model card de la publicacion GGUF solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 (KL divergence y tasa de coincidencia del token top, medidas con `llama-perplexity` en fragmentos de 512 tokens) y GSM8K. No hay benchmarks comparativos publicados del modelo base en la informacion disponible.

| Variante | KL vs BF16 (respuestas propias) | KL vs BF16 (documentos) | Token top (respuestas propias) | Token top (documentos) | GSM8K |
|---|---|---|---|---|---|
| LayerFit-Q4_K_XL | -39% | -41% | 96,7% | 92,2% | 48/50 |
| LayerFit-IQ4_NL | -49% | -41% | 95,2% | 89,2% | 48/50 |
| LayerFit-Q2_0_L | -77% | -71% | 94,0% | 86,1% | 47/50 |
| LayerFit-Q2_0_M | -84% | -80% | 92,3% | 82,1% | 46/50 |
| LayerFit-Q2_0 | -83% | -80% | 88,4% | 75,7% | 46/50 |

Las comparaciones "sin LayerFit" reportadas en la model card son: Q4_K_XL 95,4% / 90,3%; IQ4_NL 93,2% / 85,4%; Q2_0_L 88,1% / 74,4%; Q2_0_M 80,4% / 60,6%; Q2_0 72,3% / 47,6% (token top en respuestas propias / documentos).

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante; el tamano del fichero es una cota inferior aproximada. LayerFit-Q2_0: 9,7 GB; LayerFit-Q2_0_M: 13,8 GB; LayerFit-Q2_0_L y IQ4_NL: 18,0 GB; LayerFit-Q4_K_XL y Q4_K_XL: 22,8 GB; Q4_K_M: 24,5 GB; Q5_K_M: 26,0 GB; Q8_0: 33,6 GB. Hay que anadir memoria para la cache KV/SSM, que con contexto de 1M tokens puede ser considerable.
- GPU recomendadas: para Q8_0 o Q5_K_M, GPU de 40-48 GB o superiores (A100 40/80 GB, H100, L40S); para Q4_K_XL o Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A6000 48 GB con margen amplio); para las variantes IQ4_NL y Q2_0, GPU de 16-24 GB.
- Cabe en GPU consumer: si. RTX 4090/3090 (24 GB) para Q4_K_XL o Q4_K_M; RTX 4080/4070 Ti (16 GB) para LayerFit-Q2_0_M o Q2_0_L con contexto moderado; Macs con 16 GB de memoria unificada para LayerFit-Q2_0.
- Opciones de despliegue: llama.cpp (requerido; las variantes Q2_0 necesitan b11960 o superior, release v1.2.0 valida), y aplicaciones construidas sobre llama.cpp como Ollama o LM Studio (compatibilidad no verificada en la informacion disponible). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, no confirmada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF, esta publicacion) | 30B / ~3B | 1M | openmdw-1.1 | GGUF en HF (llama.cpp) |
| Nemotron-3-Nano-30B-A3B (Unsloth GGUF) | 30B / ~3B | no disponible | no disponible | GGUF en HF; citado en la model card como referencia del layout UD-Q4_K_XL |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B / ~3B | 1M | openmdw-1.1 | Pesos BF16 en HF (modelo base) |

La model card menciona explicitamente Nemotron-3-Nano-30B-A3B de Unsloth por compartir layout de tensores en Q4_K_XL, pero no aporta datos de rendimiento comparativos. No se dispone de comparativas con otros modelos MoE de tamano similar (por ejemplo, Qwen3-30B-A3B o Mixtral) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 30B procede de la model card y esta marcado como sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La model card esta truncada: la seccion "Quality vs BF16" no se lee completa y no hay datos de entrenamiento, alineacion ni sesgos.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje, puede generar codigo o afirmaciones incorrectas, especialmente en las variantes de 2 bits.
- Idiomas: no se enumeran los idiomas soportados; el comportamiento en castellano no esta garantizado y debe validarse.
- Restricciones de licencia: openmdw-1.1 (etiquetada como "other" en HF); es necesario revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial. La marca LayerFit es una marca registrada de NetProjects.
- Esta publicacion no esta afiliada a NVIDIA; la responsabilidad de la cuantizacion recae en NetProjects.
- Las variantes Q2_0 tienen perdida de calidad medible (token top del 75,7%-88,4% frente al BF16) y requieren llama.cpp b11960 o superior.
- Las anchuras de experto y atencion (2688, 1856, 3712) no son multiplos de 256, por lo que llama.cpp usa formatos de 32 elementos para esos pesos; esto condiciona las opciones de cuantizacion disponibles.
- Con contexto de 1M tokens, el consumo de memoria de la cache puede superar ampliamente el tamano del fichero de pesos; planificar el despliegue en consecuencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Set de calibracion oMLX: https://github.com/jundot/omlx
- Referencia de layout Q4_K_XL (Unsloth Nemotron-3-Nano-30B-A3B): https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
- NetProjects: https://netprojects.com
