# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

Gemma-4-E4B-it-MLX-3bit es una cuantización de 3 bits del modelo instructivo google/gemma-4-E4B-it, publicada por Xylolabs en formato MLX para su ejecución nativa en Apple Silicon. El modelo base lo desarrolla Google DeepMind dentro de la familia Gemma 4, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, video y audio en los modelos pequenos. Esta version concreta mantiene la arquitectura y capacidades del original, pero reduce el peso de los pesos a 3.7 GB mediante una mezcla de precisiones por capa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7.463 millones de parametros totales en equipos con memoria unificada limitada (MacBook, Mac mini) manteniendo una calidad util: la model card reporta un 77,42% de coincidencia top-1 en WikiText-2 y un 83,02% en chat, frente al BF16 de referencia. Es, por tanto, una opcion practica para desarrollo local, prototipado de agentes y despliegue en dispositivo, aunque con una perdida de fidelidad notable respecto a las cuantizaciones de 4 y 8 bits del mismo autor.

La cuantizacion emplea Full-Hessian Block-OBS de dos pasadas combinado con GPTQ intra-bloque, una tecnica de compresion post-entrenamiento que reconstruye bloques de pesos para minimizar el error de reconstruccion. El resultado se distribuye bajo licencia Apache 2.0 y requiere la libreria mlx-lm para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 (variante E4B, densa segun la familia; no se detalla en la informacion disponible si esta variante concreta es MoE) |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de Gemma 4, segun la model card del modelo base) |
| Tipos de cuantizacion | 3 bits mixto: 3-bit affine (group_size=128) en gate/up_proj y embed_tokens_per_layer; 4-bit affine (group_size=128) en down_proj; 6-bit affine en q/k/v/o_proj (group_size=64) y embed_tokens (group_size=128); 8-bit affine (group_size=64) en proyecciones per-layer; RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | no disponibles en esta ficha; el modelo base Gemma 4 declara mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer multimodal de Google DeepMind que procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio (el audio esta soportado nativamente en E2B, E4B y 12B). La familia combina variantes densas y MoE; los modelos pequenos (E2B y E4B) estan disenados para ejecucion en dispositivo y disponen de una ventana de contexto de 128K tokens, frente a los 256K de los modelos medianos. Gemma 4 incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol system y function calling.

Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento sobre google/gemma-4-E4B-it (commit 4ecc2ba63bca). La tecnica combina Full-Hessian Block-OBS de dos pasadas con reconstruccion de bloques y GPTQ intra-bloque, y asigna precisiones distintas por grupo de capas (mapa de precision detallado en la tabla anterior). El embed_tokens_per_layer usa 3 bits con clipping L2-MSE y ALS, con una reduccion declarada del 29,6% en MSE. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo.
- Razonamiento con modos de pensamiento configurables (etiquetas think), desactivables para decodificacion greedy.
- Capacidades multimodales heredadas del modelo base: entrada de imagen, video y audio, con salida de texto.
- Soporte nativo de function calling y construccion de agentes autonomos.
- Soporte nativo del rol system para conversaciones estructuradas.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores de Gemma, segun la model card del modelo base.
- Multilingue: mas de 140 idiomas en el modelo base (no verificado en esta cuantizacion).
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran probar un modelo instructivo multimodal de 7.460 millones de parametros en un MacBook con 8-16 GB de memoria unificada, usando mlx_lm.generate con un unico comando.
- Asistentes de escritorio con privacidad: al ejecutarse en local sin llamadas a API, es adecuado para procesar documentos y conversaciones sensibles en equipos de trabajo.
- Agentes con function calling en entornos de desarrollo: el soporte nativo de tool calling y rol system permite construir flujos de automatizacion que invocan herramientas externas sin salir del portatil.
- Analisis de imagenes y audio en dispositivo: la herencia multimodal del modelo base permite clasificar o describir capturas y clips cortos en aplicaciones de escritorio, siempre que la perdida de precision de la cuantizacion de 3 bits sea aceptable.
- Generacion de codigo asistida en local: util para autocompletado y explicacion de fragmentos en editores, con la ventaja de no requerir GPU dedicada.
- Educacion y experimentacion: entorno de bajo coste para investigadores que necesiten estudiar el comportamiento de modelos cuantizados a 3 bits frente a sus referencias de 4 y 8 bits.
- Chatbot de atencion al cliente en prototipos: con 128K de contexto (heredado del base) puede gestionar conversaciones largas, aunque para produccion convendria validar la calidad con la cuantizacion de 4 bits.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, medidos en mlx-lm contra la referencia BF16 exacta (control self-KL 0.000000, bos=2) sobre WikiText-2 (80x512), chat en texto plano (38x512) y prosa reservada (40x512). La comprobacion de respuestas usa decodificacion greedy con thinking desactivado.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42% | 0,225526 | 83,02% | 0,255459 | 81,05% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37% | 0,026450 | 94,22% | 0,034664 | 93,12% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38% | 0,004035 | 97,72% | 0,007378 | 97,13% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3,7 GB para los pesos en 3 bits, mas overhead de activaciones y contexto; en la practica conviene disponer de 8 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante la libreria MLX; no es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo Apple con memoria unificada de 8-16 GB; en GPUs NVIDIA no se puede ejecutar directamente con este formato.
- Despliegue: mlx-lm (comando mlx_lm.generate), con soporte de servidor local de mlx-lm para APIs compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-it-MLX-3bit | 7.463 M | 128K (base) | MLX safetensors | Apache 2.0 | 3,7 GB; top-1 WikiText-2 77,42% |
| Xylolabs gemma-4-E4B-it-MLX-4bit | 7.463 M | 128K (base) | MLX safetensors | Apache 2.0 | 5,3 GB; top-1 WikiText-2 91,37% |
| Xylolabs gemma-4-E4B-it-MLX-8bit | 7.463 M | 128K (base) | MLX safetensors | Apache 2.0 | 7,9 GB; top-1 WikiText-2 96,38% |
| google/gemma-4-E4B-it (BF16) | 7.463 M | 128K | safetensors | Apache 2.0 | Referencia sin cuantizar; requiere mucha mas memoria |

## Limitaciones y advertencias

- Perdida de calidad significativa frente a 4 y 8 bits: la divergencia KL en WikiText-2 es de 0,290 frente a 0,041 del 4-bit y 0,0076 del 8-bit; el top-1 cae al 77,42% frente al 91,37% y 96,38% respectivamente.
- Riesgo de alucinacion y de degradacion en tareas de razonamiento largo o codigo, no medido en los benchmarks publicados.
- La cuantizacion mixta asigna solo 3 bits a gate/up_proj y a embed_tokens_per_layer, lo que puede afectar de forma desigual a distintas capacidades.
- Solo ejecutable en Apple Silicon con MLX; no hay versiones GGUF ni CUDA de esta cuantizacion concreta.
- El modelo base declara mas de 140 idiomas, pero no se ha verificado el rendimiento multilingue tras la cuantizacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible; se recomienda evaluar antes de usar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la licencia de Gemma 4 enlazada por Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizacion 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
