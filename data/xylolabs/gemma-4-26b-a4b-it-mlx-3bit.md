# Xylolabs/gemma-4-26B-A4B-it-MLX-3bit

## Resumen

Gemma 4 26B A4B IT es un modelo multimodal de Google DeepMind publicado dentro de la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamanos distintos (E2B, E4B, 12B, 26B A4B y 31B). La variante 26B A4B emplea una arquitectura MoE con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Soporta entrada de texto, imagen y video, con audio nativo en las variantes E2B, E4B y 12B, y una ventana de contexto de hasta 256K tokens en mas de 140 idiomas.

La ficha que nos ocupa, `Xylolabs/gemma-4-26B-A4B-it-MLX-3bit`, es una cuantizacion de 3 bits del modelo base de Google realizada por Xylolabs mediante una tecnica propia denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, empaquetada en formato MLX para su ejecucion en Apple Silicon. El resultado es un checkpoint de 13,177 GB que reduce el peso del modelo original a menos de 4,5 bits por peso, pensado para entornos con memoria limitada.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Gemma 4 26B A4B IT, y por otro detalla una cuantizacion agresiva con un mapa de precision mixta que preserva en BF16/FP32 la torre de vision, las proyecciones de atencion y los parametros de normalizacion, degradando unicamente las capas MLP y los expertos. Es una opcion practica para desarrolladores que quieran ejecutar un modelo de 26B parametros en equipos Apple con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; 30 capas |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B (denominacion A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits mixta (atencion 8-bit, embeddings 6-bit, MLP de capas 0-2 y 27-29 4-bit, MLP de capas 3-26 y expertos 3-bit, vision y normas en BF16/FP32), group_size=64 |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no disponible el detalle por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 13,2 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B IT es un transformer con arquitectura de mezcla de expertos que activa aproximadamente 4.000 millones de parametros por token sobre un total de 25.800 millones. Incorpora 30 capas, atencion con proyecciones cuantizadas en esta version a 8 bits, y una torre de vision para el procesamiento de imagenes con soporte de relacion de aspecto y resolucion variable. La familia Gemma 4 incluye modos de razonamiento configurables (thinking modes) y esta disenada tanto para generacion de texto como para codigo y razonamiento. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

La cuantizacion de Xylolabs aplica un esquema de precision mixta sobre el checkpoint original (commit `4d7ae4984b7d`). Las proyecciones de atencion y el router de los 30 expertos se mantienen en 8 bits afines con group_size=64; los embeddings en 6 bits; las capas MLP de la periferia (0, 1, 2, 27, 28, 29) en 4 bits; y las capas MLP centrales (3 a 26) junto con los 30x128 expertos switch_glu en 3 bits. La torre de vision, las proyecciones de vision y todos los parametros de normalizacion y escala se conservan en BF16/FP32, preservandose los 356 tensores multimodales de vision. La tecnica combina Full-Hessian Block-OBS de dos pasadas con reconstruccion por bloques y GPTQ intra-bloque.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) en el modelo base.
- Procesamiento multimodal de imagen con soporte de relacion de aspecto y resolucion variable.
- Entrada de video en el modelo base.
- Generacion de codigo y resolucion de tareas matematicas.
- Soporte multilingue en mas de 140 idiomas.
- Capacidad de conversacion multi-turno (variante instruction-tuned).
- Tool calling y function calling: no disponible en la informacion proporcionada para esta variante cuantizada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Audio: no soportado en la variante 26B A4B (solo en E2B, E4B y 12B del modelo base).

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada limitada: el checkpoint de 13,177 GB en formato MLX permite ejecutar un modelo MoE de 26B parametros en equipos con 16-24 GB de memoria unificada, usando `mlx_lm.generate` como punto de entrada.
- Prototipado rapido de asistentes conversacionales multimodales: la preservacion de la torre de vision en BF16 permite procesar imagenes junto con texto en un flujo de chat sin sacrificar calidad visual, util para demos y validacion de producto.
- Analisis de documentos con imagenes en local: la ventana de contexto de hasta 256K tokens del modelo base permite ingerir documentos extensos con figuras y tablas, aunque la cuantizacion de 3 bits degrada la fidelidad en texto sin plantilla de chat (KL 2,89 en WikiText-2).
- Generacion de codigo en entornos de desarrollo con restricciones de memoria: adecuado para autocompletado y explicacion de codigo en portatiles Apple, aceptando la perdida de precision frente a las versiones de 6 u 8 bits.
- Experimentacion e investigacion en cuantizacion: el mapa de precision mixta y las metricas KL publicadas (WikiText-2, chat y prosa retenida) sirven como referencia para estudiar el impacto de la cuantizacion agresiva en modelos MoE multimodales.
- Despliegue de bajo coste en estaciones de trabajo Mac: al no requerir GPU dedicada, permite montar entornos de inferencia para tareas de resumen, traduccion y clasificacion sin infraestructura CUDA.
- Evaluacion comparativa de niveles de cuantizacion: al existir versiones 4, 6 y 8 bits del mismo autor, se puede seleccionar el punto de equilibrio entre memoria y calidad (KL de chat de 2,14 en 3 bits frente a 0,51 en 8 bits).

## Benchmarks y rendimiento

Metricas de divergencia KL y acuerdo top-1 medidas en `mlx-lm 0.31.3` contra la referencia BF16 exacta, sobre WikiText-2 (80x512), chat con plantilla (37x512) y prosa retenida (40x512). La comprobacion de respuestas usa decodificacion greedy (BF16 = 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa retenida KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 13,177 | 2,891399 | 51,30% | 2,380369 | 60,12% | 2,499309 | 56,50% | 7/7 |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |

La model card indica ademas que en texto con plantilla de chat (32x512) la version de 3 bits registra KL 2,138445 y top-1 del 57,50%, frente a 1,396179 (64,88%) en 4 bits, 0,691338 (75,29%) en 6 bits y 0,512947 (78,69%) en 8 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 13,177 GB de pesos en disco; en ejecucion se requiere memoria adicional para el estado KV y el contexto, por lo que se recomienda un minimo de 16 GB de memoria unificada y 24 GB o mas para contextos largos.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, con ventaja en variantes Pro, Max y Ultra por ancho de banda de memoria).
- Cabe en GPU de consumo: no en GPU NVIDIA/AMD convencionales; si en equipos Mac con memoria unificada de 16 GB o superior.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de la libreria MLX; no compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it-MLX-3bit | 25,8B (aprox. 4B activos) | 256K (base) | 3 bits mixta | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-26B-A4B-it-MLX-4bit | 25,8B (aprox. 4B activos) | 256K (base) | 4 bits mixta | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-26B-A4B-it-MLX-8bit | 25,8B (aprox. 4B activos) | 256K (base) | 8 bits mixta | Apache 2.0 | MLX safetensors |
| google/gemma-4-26B-A4B-it (BF16) | 25,8B (aprox. 4B activos) | 256K | BF16 | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor en la informacion disponible; no se dispone de datos de otros modelos de tamano y categoria comparables.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la fidelidad: KL de 2,89 en WikiText-2 y acuerdo top-1 del 51,30%, muy por debajo de las versiones de 6 y 8 bits.
- El modelo base instruction-tuned muestra una alta divergencia KL en texto sin plantilla de chat en todos los anchos de bits; se recomienda usar siempre la plantilla de chat para obtener un rendimiento aceptable.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la cuantizacion agresiva en las capas MLP y los expertos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base de Google DeepMind.
- Limitaciones de idioma: aunque el modelo base soporta mas de 140 idiomas, no se detalla el rendimiento por idioma ni el impacto de la cuantizacion en lenguas distintas del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar los terminos de la licencia Gemma 4 de Google para el modelo base.
- Solo ejecutable en Apple Silicon mediante MLX; no es portable a ecosistemas CUDA ni a otros runners de inferencia.
- El modelo no incluye audio (solo las variantes E2B, E4B y 12B del modelo base lo soportan).
- No se han publicado datos de tool calling, agentes ni latencia para esta variante cuantizada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
