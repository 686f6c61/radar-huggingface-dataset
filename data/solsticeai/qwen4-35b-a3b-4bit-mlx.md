# SolsticeAI/Qwen4-35B-A3B-4bit-MLX

## Resumen

Qwen4-35B-A3B-4bit-MLX es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de vision, disenado para tareas de image-text-to-text, conversacion y razonamiento multimodal. La cuantizacion reduce el peso de los pesos a 32,14 GB distribuidos en 7 shards, lo que facilita su ejecucion en hardware Apple Silicon mediante la libreria MLX.

El modelo base emplea una arquitectura `qwen4_moe` con atencion transformer y un mecanismo de expertos enrutados, ademas de una tabla n-gram/engram integrada en el modelo de lenguaje. La version cuantizada mantiene los routers y las puertas de expertos compartidos en 8 bits, mientras que la torre de vision permanece en BF16, preservando asi la calidad de las representaciones visuales. Esta pensado para desarrolladores que quieran desplegar un modelo multimodal de gran tamano en equipos con memoria unificada de Apple.

La relevancia actual de esta ficha radica en que es una de las pocas cuantizaciones MLX disponibles para un modelo MoE multimodal de esta escala, y en que permite ejecutar localmente un modelo de 55.964.637.075 parametros totales en formato de 4 bits. No obstante, el autor advierte que no hay resultados de calidad de generacion publicados para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE multimodal con torre de vision) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | affine 4-bit, group size 64 (routers y puertas de expertos en 8-bit; torre de vision en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32,14 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con capacidad multimodal, que combina un modelo de lenguaje con una torre de vision para tareas image-text-to-text. La arquitectura incluye una tabla n-gram/engram integrada en el modelo de lenguaje, que en esta cuantizacion se ha cuantizado con el mismo modo que el resto de pesos. Los routers y las puertas de expertos compartidos se mantienen en 8 bits por defecto de `mlx-vlm`, y la torre de vision permanece en BF16. El checkpoint cuantizado contiene los 3263 tensores del layout BF16 original, excluyendo los tensores MTP (multi-token prediction).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documenta en la informacion proporcionada ninguna innovacion adicional como decodificacion especulativa: de hecho, el autor indica explicitamente que esta cuantizacion no incluye drafter MTP y que nada en el repositorio habilita decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento de imagenes y texto (image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento multimodal: el modelo puede recibir imagenes junto con instrucciones textuales.
- Soporte de arquitectura MoE con enrutamiento de expertos, lo que permite activar solo una fraccion de los parametros por token.
- Capacidad de ejecucion local en Apple Silicon mediante MLX.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido (thinking mode).
- No se documenta soporte de audio.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en equipos Apple Silicon con memoria unificada suficiente, gracias a la cuantizacion de 4 bits y a la libreria MLX. Es adecuado para prototipos y demos que requieran privacidad de datos sin enviar imagenes a la nube.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando la torre de vision con el modelo de lenguaje, en un entorno local.
- Chat conversacional bilingue ingles-chino: el modelo soporta ambos idiomas de forma nativa, lo que lo hace util para atencion al cliente o soporte tecnico en entornos con esos dos idiomas.
- Investigacion en cuantizacion MLX: sirve como referencia para estudiar el impacto de la cuantizacion affine 4-bit con group size 64 en modelos MoE multimodales, comparando con el modelo base BF16.
- Desarrollo de aplicaciones de vision-lenguaje en macOS: integracion mediante `mlx-vlm` en pipelines de Python para tareas de descripcion de imagenes, respuesta a preguntas visuales o generacion de texto guiada por imagen.
- Evaluacion de arquitecturas MoE multimodales: util para investigadores que quieran medir el comportamiento de un MoE de ~56B parametros totales en hardware de consumo Apple, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion y que la comprobacion realizada se limita a integridad de shards, numero de tensores, presencia del bloque de cuantizacion en `config.json` y coincidencia de sha256 y tamano con la build de origen.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos cuantizados ocupan 32,14 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead de activaciones y cache KV. En la practica, se recomienda un Mac con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (series M2 Max, M2 Ultra, M3 Max, M3 Ultra o superiores). No esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada; no en GPUs de consumo NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: `mlx-vlm` (obligatorio, ya que `mlx-lm` no soporta la arquitectura `qwen4_moe`). El autor proporciona comandos de generacion via `python -m mlx_vlm.generate` y API de Python con `load` y `generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-4bit-MLX | 55.964.637.075 | no disponible | safetensors MLX 4-bit | apache-2.0 | Hugging Face, 53 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | no disponible | no disponible | safetensors MLX | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para comparar con modelos de otros autores. No se dispone de informacion sobre parametros activos ni resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay resultados de calidad de generacion publicados para esta cuantizacion; el autor solo verifico integridad de archivos y coincidencia con la build de origen.
- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo base BF16, especialmente en tareas de razonamiento complejo o vision.
- Solo soporta ingles y chino de forma documentada; no se garantiza un rendimiento adecuado en castellano.
- Requiere `mlx-vlm` con soporte de `qwen4_moe`; `mlx-lm` no es compatible con esta arquitectura.
- El tokenizer requiere `trust_remote_code`, lo que implica ejecutar codigo del repositorio.
- No incluye drafter MTP ni habilita decodificacion especulativa, por lo que no se beneficia de esa optimizacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las condiciones de la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El numero de descargas (53) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- GGUF (llama.cpp): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
