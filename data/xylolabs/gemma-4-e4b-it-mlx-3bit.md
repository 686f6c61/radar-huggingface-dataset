# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX de `google/gemma-4-E4B-it`, el modelo multimodal de tamano pequeno (variante E4B, con soporte nativo de audio) de la familia Gemma 4 de Google DeepMind. La conversión la firma Xylolabs, que aplica un esquema de cuantización mixta por grupos de capas (OBS/GPTQ) para conservar la mayor parte de la calidad del modelo BF16 de referencia dentro de un tamaño de repositorio de 3,7 GB.

El modelo base resuelve tareas de generación de texto, razonamiento, código y comprensión multimodal (texto, imagen, vídeo y audio en las variantes E2B, E4B y 12B), con una ventana de contexto de hasta 128K tokens en los modelos pequeños de la familia y soporte de más de 140 idiomas. Incluye modos de razonamiento configurables y function calling nativo.

Su relevancia radica en que permite ejecutar un modelo del tamaño E4B con calidad cercana a la referencia en equipos Apple Silicon con memoria limitada: a 3,715 GB de pesos, es la opción viable para portátiles y estaciones con poca RAM unificada, a costa de una divergencia KL media de 0,257 frente al BF16 en los conjuntos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyecciones por capa (`embed_tokens_per_layer`, `per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`); el modelo base es de la familia Gemma 4 y la cuantización es OBS/GPTQ de precisión mixta |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros de la ficha de HF está sin verificar) |
| Parametros activos | No aplica / no disponible (el repositorio no indica variante MoE para E4B) |
| Longitud de contexto | 128K tokens en los modelos pequeños de la familia Gemma 4 (E4B) |
| Tipos de cuantizacion | 3 bits (esquema mixto: 3, 4, 6 y 8 bits según grupo de capas; `group_size` de 64 o 128) |
| Idiomas soportados | No disponibles a nivel de este repositorio; el modelo base Gemma 4 declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`) |

Detalle de la precisión por capa declarada por el autor:

| Grupo de capas | Precision |
|---|---|
| `language_model.model.embed_tokens` (tied lm_head) | 6-bit affine, group_size=128 (L2-MSE clip + ALS) |
| `language_model.model.embed_tokens_per_layer` | 3-bit affine, group_size=128 (L2-MSE clip + ALS, −29,6 % MSE) |
| `per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection` | 8-bit affine, group_size=64 |
| `layers.*.self_attn.{q,k,v,o}_proj` | 6-bit affine, group_size=64 |
| `layers.*.mlp.down_proj` | 4-bit affine, group_size=128 |
| `layers.*.mlp.{gate,up}_proj` | 3-bit affine, group_size=128 |
| `RMSNorm weights & layer_scalar` | BF16 |

## Arquitectura y entrenamiento

La familia Gemma 4 de Google DeepMind ofrece variantes Dense y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). El modelo base E4B es un transformer orientado a ejecución en dispositivo, con proyecciones específicas por capa (`per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`) y embeddings por capa (`embed_tokens_per_layer`), además de atención estándar con proyecciones q/k/v/o. Los modelos pequeños de la familia están diseñados para ejecutarse en portátiles y dispositivos móviles.

La cuantización de este repositorio aplica un esquema OBS/GPTQ con precisión mixta: cuantiza agresivamente a 3 bits los `gate/up_proj` del MLP y los `embed_tokens_per_layer`, mantiene atención y embeddings principales a 6 bits, los `down_proj` a 4 bits y las proyecciones por capa a 8 bits, dejando las normalizaciones y `layer_scalar` en BF16. El autor reporta el uso de recorte L2-MSE y ALS (alternating least squares) para reducir el error de cuantización. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables (`enable_thinking` en la API de chat) y código.
- Comprensión multimodal de imagen con soporte de relación de aspecto y resolución variables, y vídeo (en el modelo base Gemma 4).
- Entrada de audio nativa en las variantes E2B, E4B y 12B del modelo base.
- Function calling nativo y capacidades agénticas orientadas a agentes autónomos.
- Multilingüismo en más de 140 idiomas (según el modelo base).
- Prompt de sistema nativo.
- Salida de solo texto.
- Ejecución en Apple Silicon mediante la librería `mlx` / `mlx-lm`.

## Casos de uso

- Asistente local en portátil Apple Silicon con 8-16 GB de memoria unificada: el peso de 3,715 GB permite cargar el modelo junto con la caché KV de una ventana de contexto media, algo inviable con el BF16 o el 8-bit en esas máquinas.
- Generación de código integrada en editores y agentes de programación: el modelo base tiene function calling nativo, y la cuantización conserva 7/7 en las comprobaciones de respuesta frente al BF16, por lo que sirve para completar y refactorizar código en entornos de desarrollo de escritorio.
- Atención al cliente multilingüe: los más de 140 idiomas del modelo base y un contexto de hasta 128K tokens permiten mantener conversaciones multi-turno con historial e instrucciones de sistema largas.
- Procesamiento de documentos con imagen: la entrada multimodal permite describir capturas, diagramas y páginas escaneadas, con la advertencia de que la cuantización a 3 bits puede degradar la fidelidad en textos pequeños de la imagen.
- Prototipado rápido y evaluación de agentes: el repositorio permite levantar un endpoint local de chat con un solo comando `mlx_lm.generate`, útil para pruebas de prompts y validación de flujos agénticos antes de pasar a un modelo mayor.
- Transcripción o resumen de audio con salida de texto: la entrada de audio nativa del E4B permite resumir notas de voz y reuniones sin depender de un modelo de ASR separado.
- Inferencia offline y privacidad: al ejecutarse localmente en MLX, el contenido no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 de referencia medidas en `mlx-lm` sobre WikiText-2 (`80x512`), chat en texto plano (`38x512`) y prosa reservada (`40x512`), con decodificación voraz y `enable_thinking=False` en las comprobaciones de respuesta.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42 % | 0,225526 | 83,02 % | 0,255459 | 81,05 % | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37 % | 0,026450 | 94,22 % | 0,034664 | 93,12 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38 % | 0,004035 | 97,72 % | 0,007378 | 97,13 % | no disponible |

No se han publicado resultados de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 3,715 GB; con la caché KV y el overhead de ejecución, se recomienda disponer de al menos 5-6 GB de memoria unificada para contextos cortos y más a medida que crece la ventana.
- GPU recomendadas: Apple Silicon (series M1 a M4) es el objetivo de la librería MLX. No se indica compatibilidad con CUDA en este repositorio.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada; no está pensado para tarjetas NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y el run guide del Model Zoo de Xylolabs; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio ocupa 3,7 GB en disco.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs gemma-4-E4B-it-MLX-3bit | 3,715 GB | 128K (base) | MLX safetensors | Apache 2.0 | Escenario de memoria muy limitada; KL media 0,257 |
| Xylolabs gemma-4-E4B-it-MLX-4bit | 5,282 GB | 128K (base) | MLX safetensors | Apache 2.0 | Mejor fidelidad (top-1 de 91-94 %) con 1,6 GB más |
| Xylolabs gemma-4-E4B-it-MLX-8bit | 7,930 GB | 128K (base) | MLX safetensors | Apache 2.0 | Top-1 de 96-98 %; requiere más memoria |
| google/gemma-4-E4B-it (BF16) | no disponible | 128K | safetensors | Apache 2.0 | Referencia de calidad; tamaño de pesos no indicado en la información disponible |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una divergencia notable frente al BF16: top-1 de 77,42 % en WikiText-2 y KL medio de aproximadamente 0,257. Para tareas sensibles a la precisión (código, extracción de datos, multimodal con texto fino), la variante 4-bit o superior es preferible.
- La cuantización mixta con pesos a 3 bits en `embed_tokens_per_layer` y `gate/up_proj` puede degradar más el rendimiento en idiomas distintos del inglés, dado que el modelo base declara más de 140 idiomas pero no hay evaluación por idioma.
- Riesgo de alucinación propio de los modelos de razonamiento pequeños, que puede verse acentuado por el error de cuantización.
- La cuantización se ha validado con `enable_thinking=False`; el comportamiento en modo de pensamiento activado no está evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Gemma 4 y las notas de atribución que el autor enlaza.
- Formato exclusivo MLX: no es directamente ejecutable en servidores CUDA sin conversión adicional, y el ecosistema de despliegue está limitado a `mlx-lm`.
- El autor advierte de que el recuento de parámetros del repositorio está sin verificar y recomienda no inferir el tamaño de los pesos ni la VRAM a partir de él.
- No hay evaluación de seguridad ni de sesgos publicada para esta cuantización concreta.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E4B-it-MLX-3bit](https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit)
- [Hugging Face: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Hugging Face: Xylolabs/gemma-4-E4B-it-MLX-4bit](https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit)
- [Hugging Face: Xylolabs/gemma-4-E4B-it-MLX-8bit](https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Informe tecnico de Gemma 4 (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Coleccion de Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [Google Gemma en GitHub](https://github.com/google-gemma)
