# Xylolabs/gemma-4-26B-A4B-it-MLX-3bit

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind publicado en la familia Gemma 4, disenado para tareas de generacion de texto, codigo, razonamiento y comprension de imagen con soporte nativo de function calling. Su nombre indica una arquitectura Mixture-of-Experts (MoE) de unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que lo situa en el rango de "medium models" de la familia, con una ventana de contexto de hasta 256K tokens.

El modelo que describe esta ficha es la version cuantizada a 3 bits en formato MLX publicada por Xylolabs (ID `Xylolabs/gemma-4-26B-A4B-it-MLX-3bit`), derivada de `google/gemma-4-26B-A4B-it`. Xylolabs aplica una cuantizacion OBS (Optimal Brain Surgeon) con un mapa de precision por capas (precision map) que mantiene las proyecciones de atencion y el router en 8 bits, los embeddings en 6 bits, las primeras y ultimas capas MoE en 4 bits, los expertos intermedios en 3 bits y la torre de vision y los parametros de normalizacion en BF16/FP32. El resultado es un repo de 13,2 GB pensado para ejecucion local con `mlx-lm` en hardware Apple Silicon.

Es relevante porque permite ejecutar un MoE multimodal de 26B totales con contexto largo en equipos con memoria unificada limitada, a cambio de una perdida notable de fidelidad frente a BF16 (segun las mediciones del autor, top-1 de 51,30% en WikiText-2 y KL de 2,891). La cuantizacion se ofrece bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, capas de atencion y router en 8 bits; 30 capas con 128 expertos (indicado en el precision map) |
| Parametros totales | 26B (segun denominacion del modelo; no se proporciona desglose verificado) |
| Parametros activos | 4B (segun denominacion "A4B"; no se publica cifra exacta verificada) |
| Longitud de contexto | Hasta 256K tokens para los modelos medianos de Gemma 4 (dato de la familia, no especifico de esta cuantizacion) |
| Tipos de cuantizacion | Cuantizacion mixta por capas: 8-bit affine (group_size=64) en atencion y router; 6-bit affine (group_size=64) en embeddings; 4-bit affine (group_size=64) en MLP de capas 0-2 y 27-29; 3-bit affine (group_size=64) en MLP de capas 3-26 y expertos switch_glu; BF16/FP32 en vision_tower, embed_vision y parametros norm/scale |
| Idiomas soportados | Mas de 140 idiomas segun la familia Gemma 4 (no se detalla para esta cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts. El 26B A4B usa MoE: 30 capas con 128 expertos que se activan parcialmente por token (de ahi "A4B", unos 4.000 millones de parametros activos). El precision map publicado por Xylolabs enumera las estructuras `language_model.model.layers.*.self_attn.*`, `router.proj`, `experts.switch_glu.*`, `embed_tokens`, `vision_tower` y `embed_vision`, lo que confirma tanto el componente MoE como la torre de vision del modelo multimodal.

El modelo base es instruction-tuned (`-it`) y forma parte de una familia que incluye modos de razonamiento configurables ("thinking modes"), soporte nativo de system prompt y function calling para flujos agénticos. La model card de la familia indica que los modelos medianos soportan 256K tokens de contexto y mas de 140 idiomas. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni metodologia de RLHF/DPO del modelo base; la model card de Xylolabs no detalla el procedimiento de calibracion OBS mas alla de indicar que es OBS y el mapa de precision resultante.

La cuantizacion emplea precision mixta: los modulos sensibles (atencion, router, embeddings, torre de vision, primeros y ultimos bloques MLP) se mantienen en mayor precision, mientras que los expertos intermedios se comprimen a 3 bits. La model card reporta mediciones de fidelidad frente a BF16 en WikiText-2, chat y texto held-out usando `mlx-lm` sobre NVIDIA H200.

## Capacidades

- Generacion de texto y razonamiento con modos de "thinking" configurables (herencia de la familia Gemma 4).
- Comprension de imagen (pipeline `image-text-to-text`), con soporte de relacion de aspecto y resolucion variable segun la familia; el precision map confirma la presencia de `vision_tower` y `embed_vision`.
- Soporte de video y audio limitado a otros tamanos de la familia (E2B, E4B, 12B); no indicado para 26B A4B.
- Programacion y capacidades agénticas mejoradas, con function calling nativo.
- Soporte nativo de system prompt.
- Multilingue: mas de 140 idiomas segun la familia (no verificado para esta cuantizacion).
- Instrucciones conversacionales ("-it"); el tag `conversational` aparece en el repo.

## Casos de uso

- Asistente local en Mac con memoria unificada moderada: gracias a los 13,2 GB del repo, se puede cargar con `mlx-lm` en equipos Apple Silicon con 16-24 GB de memoria unificada para tareas conversacionales de uso personal o prototipado.
- Comprension de imagenes en escritorio: el pipeline `image-text-to-text` permite describir capturas, leer graficos y responder preguntas sobre imagenes en local, util para flujos privados donde no se quiere enviar datos a la nube.
- Agentes con function calling en local: el soporte nativo de herramientas y system prompt permite construir agentes que ejecuten acciones sobre herramientas locales (sistema de archivos, APIs internas) sin depender de servicios externos.
- Razonamiento con contexto largo en documentos: la ventana de hasta 256K tokens del modelo base facilita analisis de documentacion extensa o codigo de gran tamano cuando la cuantizacion 3-bit resulta aceptable.
- Generacion de codigo asistida en entornos con poca memoria: util como copiloto local cuando no es posible servir una version BF16 o 8-bit, aceptando menor fidelidad.
- Prototipado rapido de aplicaciones multimodales en macOS: el quickstart de una sola linea con `mlx_lm.generate` permite iterar rapidamente sobre prompts e integraciones antes de migrar a una cuantizacion superior.
- Evaluacion comparativa de cuantizaciones: los ficheros de 3, 4, 6 y 8 bits publicados por el autor permiten medir el impacto de la compresion en tareas concretas antes de elegir despliegue.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de fidelidad frente a BF16 en WikiText-2, chat y texto held-out, medidas con `mlx-lm` sobre NVIDIA H200. No son benchmarks de tarea (MMLU, HumanEval, GSM8K), sino divergencia KL y concordancia top-1 respecto a la referencia BF16.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 13,177 | 2,891399 | 51,30% | 2,380369 | 60,12% | 2,499309 | 56,50% |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% |
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano del repo: 13,2 GB; el fichero de pesos de la cuantizacion 3-bit reporta 13,177 GB, por lo que la inferencia requiere memoria unificada o VRAM superior a esa cifra mas el overhead de KV cache y runtime.
- Entorno de ejecucion previsto: `mlx-lm` sobre Apple Silicon (memoria unificada). Es habitual que un modelo de este tamano quepa en Mac con 32 GB de memoria unificada; con 16 GB puede resultar ajustado segun longitud de contexto, aunque no se especifica cifra en la informacion disponible.
- GPUs recomendadas: no se especifican para este formato; el formato MLX esta orientado a Apple Silicon. El autor midio fidelidad en una NVIDIA H200 (hardware de servidor), pero eso no implica soporte de ejecucion en CUDA sin conversiones adicionales.
- Posibilidad de ejecucion en GPU de consumo: no indicado para CUDA. En Apple Silicon con memoria unificada es donde el formato MLX tiene sentido.
- Opciones de despliegue: `mlx-lm` (libreria indicada por el autor). No consta soporte directo para vLLM, llama.cpp u Ollama con estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa entre cuantizaciones del mismo modelo base publicadas por el autor:

| Modelo | Tamano | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-MLX-3bit` | 13,177 GB | hasta 256K (familia) | Apache 2.0 | MLX / safetensors | Hugging Face (488 descargas) |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-4bit` | 14,468 GB | hasta 256K (familia) | Apache 2.0 | MLX / safetensors | Hugging Face |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` | 21,647 GB | hasta 256K (familia) | Apache 2.0 | MLX / safetensors | Hugging Face |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-8bit` | 26,811 GB | hasta 256K (familia) | Apache 2.0 | MLX / safetensors | Hugging Face |
| `google/gemma-4-26B-A4B-it` (BF16) | no disponible | hasta 256K (familia) | Apache 2.0 | safetensors | Hugging Face |

La 3-bit es la opcion mas pequena (el "below 4.5 bits per weight" de la model card), con mayor divergencia KL y menor concordancia top-1. La 4-bit apenas ocupa 1,3 GB mas y mejora el top-1 unos 8-9 puntos porcentuales; la 6-bit y 8-bit son considerablemente mas fieles pero duplican el espacio.

## Limitaciones y advertencias

- Fidelidad reducida: la medicion de la propia model card muestra top-1 de 51,30% en WikiText-2, 60,12% en chat y 56,50% en held-out respecto a BF16, con KL entre 2,38 y 2,89. No es un modelo equivalente al original.
- La cuantizacion 3-bit se recomienda explicitamente para uso con memoria limitada; para produccion de calidad, el autor publica variantes de mayor precision.
- Contexto: la cifra de 256K corresponde a la familia Gemma 4; no se especifica si la cuantizacion 3-bit mantiene la misma ventana funcional. En entornos con memoria justa, la longitud efectiva puede quedar limitada por la KV cache.
- Idiomas: el soporte de mas de 140 idiomas proviene de la documentacion de la familia, no de una evaluacion de esta cuantizacion; la degradacion 3-bit puede afectar de forma desigual a idiomas menos representados.
- Sesgos: no se proporciona informacion especifica sobre sesgos en la model card de la cuantizacion; los modelos de la familia Google Gemma traen sus propios avisos y politicas de uso.
- Alucinacion: sin datos especificos; la perdida de precision frente a BF16 puede incrementar errores en tareas de razonamiento y codigo.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0; conviene revisar los terminos del modelo base de Google (documentacion de licencia de Gemma 4) para uso comercial.
- Dependencia de ecosistema: el formato MLX limita la ejecucion a entornos macOS/Apple Silicon con `mlx-lm`; no hay soporte indicado para vLLM, TGI, llama.cpp ni Ollama.
- No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) que permitan evaluar capacidades reales tras la cuantizacion.
- El recuento de parametros totales y activos se infiere del nombre del modelo; la model card no publica cifras verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guia de model zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
