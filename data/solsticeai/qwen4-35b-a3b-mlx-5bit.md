# SolsticeAI/Qwen4-35B-A3B-MLX-5bit

## Resumen

Qwen4-35B-A3B-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen (Alibaba) y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y lenguaje, pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX. El checkpoint es una copia independiente del directorio `5bit/` del repositorio multi-cuant de SolsticeAI, con los ficheros en la raiz para que las herramientas y las estadisticas de descarga de Hugging Face lo traten como un repositorio de modelo normal.

El modelo base Qwen4-35B-A3B combina un transformer MoE con una torre de vision, lo que lo habilita para tareas image-text-to-text (pipeline declarado). La cuantizacion reduce el peso de los pesos a 39,07 GB distribuidos en 8 shards, manteniendo los routers y las compuertas de expertos compartidos en 8 bits y la torre de vision en BF16, segun los valores por defecto de mlx-vlm. La licencia es Apache-2.0, la misma que el modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en equipos Apple Silicon con memoria unificada, algo que las versiones BF16 dificilmente permiten en hardware de consumo. No obstante, el propio autor advierte de que no se han publicado resultados de calidad de generacion para esta cuantizacion concreta, por lo que su evaluacion practica queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con torre de vision; transformer con expertos |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit, group size 64 (routers y compuertas de expertos compartidos en 8-bit; torre de vision en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 39,07 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal identificado como `qwen4_moe`, con una torre de vision separada que se mantiene en BF16 tras la cuantizacion. El checkpoint incluye los 3263 tensores del layout BF16 original, excluyendo los tensores MTP (multi-token prediction); esta cuantizacion no incluye drafter MTP y no habilita decodificacion especulativa. La tabla de n-gramas/engram del modelo de lenguaje tambien se cuantiza con el mismo modo que el resto de pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card proporcionada solo describe el proceso de cuantizacion. La cuantizacion se realizo con `mlx-vlm` y el repositorio incluye un directorio `reproduce/` con la receta, scripts, versiones de paquetes y logs del build. El autor indica que la verificacion previa a la publicacion consistio en comprobar la presencia de todos los shards, los 3263 tensores, el bloque de cuantizacion en `config.json` y la coincidencia de sha256 y tamano con el build de origen.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text) gracias a la torre de vision.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no verificados en esta cuantizacion).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto y responder en el mismo flujo, aprovechando MLX sobre Apple Silicon con memoria unificada; adecuado para prototipos de asistencia visual sin conexion.
- Analisis de documentos con capturas o diagramas: al combinar vision y lenguaje, permite extraer informacion de imagenes de documentos tecnicos y resumirla en ingles o chino.
- Desarrollo de aplicaciones de escritorio en macOS: la integracion con `mlx-vlm` permite invocar el modelo desde Python en un Mac, util para herramientas internas de clasificacion o descripcion de imagenes.
- Investigacion sobre cuantizacion: el repositorio incluye la receta de reproduccion, lo que lo convierte en un punto de partida para estudiar el impacto de la cuantizacion 5-bit affine en un MoE multimodal.
- Generacion de codigo asistida en local: si el modelo base conserva sus capacidades de codigo, podria usarse en editores o scripts sobre hardware Apple, aunque no hay verificacion publicada para esta cuantizacion.
- Traduccion y conversacion bilingue ingles-chino: el modelo declara soporte para ambos idiomas, util para tareas de traduccion o atencion en esos dos idiomas.
- Experimentacion con despliegue en hardware de consumo: al ocupar 39,07 GB, puede caber en equipos Apple con memoria unificada de 64 GB o superior, permitiendo pruebas de inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 39,07 GB; se necesita memoria adicional para el contexto y las activaciones, por lo que se recomienda un minimo de 48-64 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (familias M-series Pro, Max y Ultra); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas de memoria unificada; en configuraciones de 32 GB no es viable por el tamano de los pesos.
- Opciones de despliegue: `mlx-vlm` (obligatorio; `mlx-lm` no soporta esta arquitectura), con CLI `python -m mlx_vlm.generate` o API Python `mlx_vlm.load` y `mlx_vlm.generate`. Requiere `trust_remote_code` para el tokenizer de Qwen4; hay ficheros de tokenizer compatibles con Jinja en `tokenizer-compat/`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MLX-5bit | 55,96B (segun safetensors) | no disponible | Apache-2.0 | MLX safetensors 5-bit | Cuantizacion MLX para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nominal) | no disponible | Apache-2.0 | safetensors BF16 | Modelo original sin cuantizar |
| SolsticeAI/Qwen4-35B-A3B-GGUF | mismo modelo base | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-cuant) | mismo modelo base | no disponible | Apache-2.0 | MLX varios bits | Repositorio con todos los cuants MLX |

## Limitaciones y advertencias

- No hay resultados publicados de calidad de generacion para esta cuantizacion; el autor solo verifico la integridad de los ficheros.
- La cuantizacion 5-bit puede degradar la calidad respecto al modelo BF16, especialmente en tareas de razonamiento o vision; no se ha medido esa degradacion.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta especificada en la informacion disponible.
- Requiere `mlx-vlm` con soporte para `qwen4_moe`; `mlx-lm` no es compatible, lo que limita las opciones de despliegue.
- Necesita `trust_remote_code` para el tokenizer, lo que implica ejecutar codigo del repositorio.
- No incluye tensores MTP ni drafter, por lo que no hay decodificacion especulativa disponible.
- El modelo esta orientado a hardware Apple Silicon; no es utilizable en GPU NVIDIA sin conversion de formato.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se heredan los del modelo base, no documentados aqui.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-cuant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- GGUF (llama.cpp): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
