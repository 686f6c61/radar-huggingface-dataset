# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

Gemma 4 E4B IT es un modelo multimodal de Google DeepMind, parte de la familia Gemma 4 publicada en 2026. Esta ficha cubre la version cuantizada a 3 bits en formato MLX publicada por Xylolabs bajo el identificador `Xylolabs/gemma-4-E4B-it-MLX-3bit`, una conversion de los pesos oficiales `google/gemma-4-E4B-it` orientada a ejecucion en Apple Silicon con memoria limitada. El modelo base procesa texto, imagen, video y audio, y genera texto, con una ventana de contexto de 128K tokens para los modelos pequenos de la familia.

La relevancia de esta publicacion concreta es la cuantizacion: Xylolabs aplica OBS/GPTQ con un mapa de precision por capas (embedding a 6 bits, proyecciones de atencion a 6 bits, MLP gate/up a 3 bits, down_proj a 4 bits, normas en BF16) para reducir el peso del repositorio a 3,7 GB manteniendo una tasa de acierto del 77,42% en top-1 sobre WikiText-2 respecto a la referencia BF16. Es una opcion practica para desarrolladores que quieran probar un modelo multimodal de la familia Gemma 4 en un portatil Mac sin recurrir a la version de 8 bits (7,9 GB) o 4 bits (5,3 GB).

El modelo hereda las capacidades de la familia: modo de razonamiento configurable, soporte nativo de function calling, rol de sistema y soporte multilingue en mas de 140 idiomas. La licencia es Apache 2.0 tanto para el modelo base como para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video, audio) de la familia Gemma 4; variante E4B |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 3 bits mixta por capas: 3-bit affine (MLP gate/up, embed_tokens_per_layer), 4-bit affine (MLP down_proj), 6-bit affine (atencion q/k/v/o, embed_tokens), 8-bit affine (proyecciones per-layer), BF16 (RMSNorm y layer_scalar) |
| Idiomas soportados | mas de 140 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante E4B es multimodal nativa: procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio, y genera texto. Incorpora modo de razonamiento configurable, soporte nativo del rol `system` y function calling. La model card del modelo base no detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion OBS/GPTQ sobre los pesos BF16 de `google/gemma-4-E4B-it` (commit `4ecc2ba63bca`) y los convierte al formato MLX. La innovacion tecnica esta en el mapa de precision por capas y en el uso de clipping L2-MSE mas ALS para las capas de embedding, que segun el autor reduce el MSE un 29,6% en `embed_tokens_per_layer`. El resultado son pesos de 3,715 GB que caben en equipos con memoria unificada modesta.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen (aspect ratio y resolucion variables), video y audio.
- Generacion de codigo y soporte de function calling nativo.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte nativo del rol de sistema para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Conversacion multi-turno con ventana de contexto de 128K tokens.

## Casos de uso

- Asistente local en portatil Mac: con 3,7 GB de pesos, el modelo se ejecuta en memoria unificada de 8-16 GB mediante `mlx_lm`, lo que permite un asistente conversacional privado sin conexion.
- Procesamiento de documentos con imagenes: al aceptar imagen de entrada, se puede usar para extraer informacion de capturas, facturas o diagramas en un flujo local con contexto largo.
- Transcripcion y analisis de audio: la variante E4B soporta audio de forma nativa, util para resumir reuniones o generar notas a partir de grabaciones en local.
- Agente con tool calling: el soporte nativo de function calling permite integrarlo en pipelines que consulten APIs o bases de datos en pasos multiples.
- Generacion de codigo asistida en el editor: con 128K de contexto puede recibir varios ficheros y devolver parches, siempre que el desarrollador acepte la perdida de precision de la cuantizacion a 3 bits.
- Prototipado rapido en Apple Silicon: util para validar prompts y flujos antes de pasar a la version de 4 u 8 bits, o al modelo BF16 en servidor.
- Clasificacion y etiquetado de contenido multilingue: los mas de 140 idiomas del modelo base permiten tareas de moderacion o categorizacion en varios idiomas.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por Xylolabs, medidas en `mlx-lm` contra la referencia BF16 (`bos=2`) sobre WikiText-2 (80x512), chat en texto plano (38x512) y prosa reservada (40x512). La comprobacion de respuestas usa decodificacion greedy con `enable_thinking=False` (BF16 = 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta publicacion) | 3,715 | 0,290100 | 77,42% | 0,225526 | 83,02% | 0,255459 | 81,05% | 7/7 |
| MLX 4-bit | 5,282 | 0,041469 | 91,37% | 0,026450 | 94,22% | 0,034664 | 93,12% | 7/7 |
| MLX 8-bit | 7,930 | 0,007639 | 96,38% | 0,004035 | 97,72% | 0,007378 | 97,13% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 3,715 GB; con overhead de ejecucion en MLX conviene disponer de al menos 6-8 GB de memoria unificada.
- Cabe en Apple Silicon consumer: Mac con chip M1/M2/M3/M4 y 8 GB o mas de memoria unificada; recomendable 16 GB para contexto largo.
- No esta pensado para GPU CUDA: el formato es MLX, especifico de Apple Silicon. Para NVIDIA habria que usar los pesos oficiales o cuantizaciones GGUF/AWQ de otras fuentes.
- Despliegue: `mlx_lm` (CLI `mlx_lm.generate` y API Python). No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-it-MLX-3bit | no disponible (E4B) | 128K | Apache 2.0 | MLX safetensors | 3,715 GB |
| Xylolabs gemma-4-E4B-it-MLX-4bit | no disponible (E4B) | 128K | Apache 2.0 | MLX safetensors | 5,282 GB |
| Xylolabs gemma-4-E4B-it-MLX-8bit | no disponible (E4B) | 128K | Apache 2.0 | MLX safetensors | 7,930 GB |
| google/gemma-4-E4B-it (BF16) | no disponible (E4B) | 128K | Apache 2.0 | safetensors | no disponible |

La comparativa relevante es entre niveles de cuantizacion del mismo modelo: la version de 3 bits sacrifica fidelidad (top-1 de 77,42% frente a 96,38% de la de 8 bits) a cambio de un 53% menos de peso. Para comparativas con otros modelos de la misma categoria (p. ej. Llama, Qwen o Mistral en tamano pequeno), no hay datos de benchmarks de tareas en la informacion disponible.

## Limitaciones y advertencias

- Perdida de precision notable: la divergencia KL de 0,290 en WikiText-2 y el top-1 de 77,42% implican degradacion frente a BF16; no es adecuada para tareas que requieran alta fidelidad.
- Riesgo de alucinacion: inherente al modelo base y acentuado por la cuantizacion agresiva a 3 bits en las capas MLP gate/up.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni en CPU x86 sin conversion.
- Idiomas: la model card del modelo base declara mas de 140 idiomas, pero no hay evaluacion especifica de la cuantizacion por idioma; el rendimiento en idiomas distintos del ingles puede degradarse mas.
- La model card no detalla sesgos conocidos del modelo base; se recomienda evaluar en el dominio de uso antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Google por si imponen condiciones adicionales de atribucion.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo a partir del tamano de los pesos cuantizados.
- Fecha de publicacion y actualizacion (diciembre de 2026) con solo 42 descargas: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
