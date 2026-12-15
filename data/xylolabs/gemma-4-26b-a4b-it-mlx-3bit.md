# Xylolabs/gemma-4-26B-A4B-it-MLX-3bit

## Resumen

`gemma-4-26B-A4B-it-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un Mixture-of-Experts multimodal de Google DeepMind perteneciente a la familia Gemma 4, disenado para generacion de texto, razonamiento, codigo y comprension de imagen, con soporte nativo de function calling y modos de razonamiento configurables.

La relevancia de esta version concreta reside en el ahorro de memoria: el repositorio ocupa 13,2 GB, frente a los 26,8 GB de la variante de 8 bits del mismo autor, lo que permite ejecutar un modelo MoE de 26B parametros totales en equipos con memoria unificada limitada. La cuantizacion no es uniforme: emplea un mapa de precision por capas con atencion y router a 8 bits, embeddings a 6 bits, proyecciones MLP de las capas extremas a 4 bits y el resto de expertos a 3 bits, con la torre de vision y las normas en BF16/FP32.

El coste de esa compresion es medible: el autor reporta una divergencia KL de 2,891 sobre WikiText-2 frente a BF16, con un 51,30% de acuerdo top-1, muy por debajo del 76,27% de la variante de 8 bits. Es, por tanto, una opcion orientada a entornos con restricciones severas de memoria mas que a maxima fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con torre de vision; 30 capas y 128 expertos por capa segun el mapa de precision |
| Parametros totales | 26B (denominacion del modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | 4B (denominacion A4B del modelo base) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (dato de la model card del modelo base) |
| Tipos de cuantizacion | 3 bits, 4 bits, 6 bits y 8 bits (variantes publicadas por el mismo autor); esta ficha corresponde a 3 bits con mapa de precision mixto |
| Idiomas soportados | No disponible en la ficha del repositorio; la model card del modelo base indica soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura MoE con una torre de vision, lo que le permite procesar texto e imagen y generar texto. Segun el mapa de precision publicado, el modelo tiene 30 capas, cada una con 128 expertos con proyecciones `switch_glu`, y una ruta de atencion con proyecciones `self_attn` y `router.proj`. La familia Gemma 4 incluye variantes densas y MoE, y en el caso de los modelos medianos (12B, 26B A4B y 31B) el contexto alcanza 256K tokens.

La cuantizacion aplicada por Xylolabs es post-entrenamiento y con asignacion no uniforme de bits: atencion y router a 8 bits con `group_size=64`, embeddings a 6 bits, las proyecciones MLP de las capas 0-2 y 27-29 a 4 bits, y las MLP de las capas 3-26 junto con los 128 expertos por capa a 3 bits. La torre de vision (`vision_tower`, `embed_vision`) y todos los parametros de normalizacion y escala se mantienen en BF16/FP32. El autor indica que la cuantizacion se realizo con OBS (Optimal Brain Surgeon) y que las mediciones de precision se tomaron en una NVIDIA H200 con `mlx-lm` comparando contra BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base en la informacion proporcionada. La model card menciona modos de razonamiento configurables y soporte nativo del rol `system`, sin detallar el procedimiento de alineamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modos de pensamiento configurables segun la model card del modelo base.
- Procesamiento multimodal de texto e imagen con soporte de relacion de aspecto y resolucion variables; el modelo base de la familia tambien contempla video, y audio en las variantes E2B, E4B y 12B (no en la 26B A4B segun la informacion disponible).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma, segun la model card.
- Soporte nativo de function calling y de agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas (dato de la model card del modelo base).
- La torre de vision se conserva en BF16/FP32, por lo que las capacidades de imagen no se degradan por la cuantizacion de 3 bits aplicada al lenguaje.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el repositorio ocupa 13,2 GB, lo que permite cargar el modelo en equipos Apple Silicon de 16-24 GB de memoria unificada usando `mlx-lm`, algo inviable con la variante de 8 bits (26,8 GB).
- Prototipado de agentes con function calling en portatil: el modelo base soporta tool calling nativo y contexto de hasta 256K tokens, lo que permite construir agentes multi-paso que consulten APIs y mantengan estado sin depender de servidores remotos.
- Analisis de documentos e imagenes en local: al conservar la torre de vision en BF16, se pueden enviar capturas, diagramas o paginas escaneadas junto con texto y obtener respuestas en el mismo dispositivo.
- Asistencia de codigo en entornos sin conexion: el modelo base reporta mejoras en benchmarks de codigo y soporte de razonamiento configurable, adecuado para autocompletado y explicacion de codigo en equipos de desarrollo aislados.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado, lo que convierte este repositorio en un punto de referencia para estudiar el impacto de cuantizaciones agresivas en modelos MoE.
- Clasificacion y resumen multilingue por lotes: con mas de 140 idiomas soportados en el modelo base y una huella de memoria reducida, es viable procesar lotes de texto en varios idiomas en una sola maquina.
- Despliegue en entornos educativos o de investigacion con presupuesto de hardware ajustado: la licencia Apache 2.0 y el tamano reducido facilitan su uso en laboratorios con equipos de gama de consumo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en una NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado. No son benchmarks de tareas (MMLU, HumanEval, GSM8K), sino medidas de divergencia y acuerdo con el modelo sin cuantizar.

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 13,177 | 2,891399 | 51,30% | 2,380369 | 60,12% | 2,499309 | 56,50% | 7/7 |
| MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |
| MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 13,2 GB en disco; en carga hay que sumar la memoria de trabajo del runtime MLX y la cache KV, por lo que se recomienda un minimo de 16 GB de memoria unificada y 24 GB para contextos largos.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips Apple Silicon (series M). El autor midio la precision en una NVIDIA H200, pero ejecutando `mlx-lm`, no como destino de despliegue.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB o mas de memoria unificada. No es un formato utilizable directamente en GPUs NVIDIA o AMD de consumo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-3bit --prompt "Hello"`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo base es MoE con 4B parametros activos, lo que en teoria reduce el coste por token, pero no se han publicado cifras concretas para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco | Fidelidad vs BF16 (WikiText-2 KL) |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it MLX 3-bit | 26B totales / 4B activos | Hasta 256K (modelo base) | MLX safetensors | Apache 2.0 | 13,177 GB | 2,891399 |
| Xylolabs gemma-4-26B-A4B-it MLX 4-bit | 26B totales / 4B activos | Hasta 256K (modelo base) | MLX safetensors | Apache 2.0 | 14,468 GB | 1,860242 |
| Xylolabs gemma-4-26B-A4B-it MLX 8-bit | 26B totales / 4B activos | Hasta 256K (modelo base) | MLX safetensors | Apache 2.0 | 26,811 GB | 0,743817 |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / 4B activos | Hasta 256K | Safetensors | Apache 2.0 | No disponible | Referencia |

La comparativa con modelos de otras familias (por ejemplo, otros MoE abiertos de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de fidelidad: con 3 bits, el acuerdo top-1 con BF16 cae al 51,30% en WikiText-2 y al 60,12% en chat, frente al 76,27% y 82,75% de la variante de 8 bits. El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- Riesgo de alucinacion incrementado: la divergencia KL de 2,89 sobre WikiText-2 indica una distribucion de salida notablemente desplazada respecto al modelo original, lo que puede aumentar errores factuales y de formato en produccion.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon con `mlx-lm`; no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio.
- Idiomas: el repositorio no declara idiomas; el dato de mas de 140 idiomas proviene de la model card del modelo base y no se ha verificado para esta cuantizacion, donde los idiomas de menor representacion pueden degradarse mas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y la model card enlaza a la licencia de Gemma 4; conviene revisar ambas antes de un despliegue comercial.
- Advertencia de Hugging Face: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; las cifras de tamano proceden del autor.
- Sin datos de despliegue en servidor: no hay informacion sobre throughput, latencia ni compatibilidad con motores de inferencia de servidor, lo que limita su uso en produccion a gran escala.
- Capacidades de audio: la model card del modelo base indica soporte de audio solo en E2B, E4B y 12B, por lo que la variante 26B A4B no lo incluye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
