# sanoopy/Inkling-2-Small-abliterated-MLX-4bit

## Resumen

Inkling-2-Small-abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Inkling-2-Small de Thinking Machines, a la que se ha aplicado una edicion de "abliteracion" de rango 2 para reducir la tasa de rechazos del modelo. El resultado es un pack de pesos de 126.230.587.392 parametros totales (arquitectura MoE, aunque el numero de parametros activos no se detalla en la informacion disponible) que acepta entradas de imagen y texto y genera respuestas conversacionales. El repositorio tiene un tamano de 380,8 GB y esta pensado exclusivamente para ejecutarse sobre Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de edicion post-entrenamiento selectiva: solo 39 de los 97 shards del pack base se modifican (226 tensores reemplazados, todos proyecciones de salida), mientras que 58 shards permanecen byte a byte identicos al original. Por otro, sirve como referencia de como se compone un modelo "uncensored" sobre una cuantizacion ya existente, con trazabilidad completa mediante un manifiesto de parches y hashes SHA-256.

El modelo se publica bajo licencia Apache-2.0 y solo declara soporte para ingles. No se han publicado resultados de benchmarks ni datos de entrenamiento en la informacion disponible, por lo que las secciones tecnicas se limitan a lo que el autor documenta explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 126.230.587.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afin g64 para atencion; nvfp4 o mxfp8 para expertos) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 97 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) y torre de vision, segun se deduce de la presencia de proyecciones `mlp.experts.down_proj` y de un "vision tower" mencionado como no modificado. La cuantizacion del pack base emplea esquemas mixtos: atencion en 4 bits afin con grupo de 64, y expertos en nvfp4 (31 capas) o mxfp8. Esta edicion no entrena el modelo: parte del pack `mlx-community/Inkling-2-Small-4bit` (revision `b87fc014a68214e1c852d24c23e9dbfde21369aa`) y aplica el delta de abliteracion publicado por `OpenUncensored/Inkling-2-Small-Uncensored` (revision `88a0173f32de078697b4cc66c8fff546aadad8a5`).

La edicion concreta consiste en reemplazar 226 tensores correspondientes a proyecciones de salida (`self_attn.o_proj` y `mlp.experts.down_proj`) en las capas 9 a 47 (39 capas). Cada tensor se de-cuantiza a fp32, se edita como W' = W - s · Q·Qᵀ·W (rango 2, con fuerza por capa) y se re-cuantiza en su propio esquema. Las proyecciones de entrada de atencion, el router, los embeddings, las normas y la torre de vision quedan intactos. El repositorio incluye `PATCH_MANIFEST.json` con la lista de tensores parcheados por shard, la revision de origen y el SHA-256 del fichero `edit.pt` utilizado. La herramienta de parcheo es `tools/patch_inkling2_abl.py` del repositorio `sanosano/mlx-model-ops`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes: pipeline image-text-to-text con soporte de entrada de imagen mediante `--image` en `mlx_lm generate` y el placeholder `<|unused_200054|>`.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de esta familia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo "abliterated": reduce la tasa de rechazos del modelo base mediante la edicion de proyecciones de salida, sin eliminarla por completo.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta integramente en Apple Silicon via MLX, lo que permite desplegar un asistente multimodal sin conexion a servicios en la nube y con los datos permaneciendo en el dispositivo.
- Analisis de imagenes en flujos de trabajo de escritorio: gracias al pipeline image-text-to-text, se puede integrar en herramientas que reciben capturas, diagramas o fotografias y generan descripciones o respuestas contextuales.
- Investigacion sobre alineacion y rechazos: el pack permite comparar el comportamiento del modelo base frente a la version abliterated sobre los mismos prompts, util para estudiar como la edicion de proyecciones de salida afecta a la tasa de rechazos y a la calidad general.
- Prototipado de aplicaciones multimodales en local: con 126.000 millones de parametros totales en 4 bits, el modelo cabe en equipos de gama alta con memoria unificada, lo que facilita iterar sobre prototipos sin depender de infraestructura GPU dedicada.
- Generacion de contenido creativo sin filtros estrictos: la reduccion de rechazos resulta util en tareas de escritura creativa, guiones o ficcion donde el modelo base podria negarse a responder.
- Evaluacion de cuantizaciones mixtas: el uso combinado de afin 4-bit g64, nvfp4 y mxfp8 en distintas partes del modelo lo convierte en un caso de estudio para medir el impacto de cada esquema de cuantizacion en la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 380,8 GB, aunque el pack de 4 bits puede requerir menos al cargarse; no se especifica el consumo exacto en la informacion disponible.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). No es compatible con CUDA ni con GPUs discretas convencionales.
- GPU recomendadas: equipos Apple con memoria unificada suficiente para alojar el pack (Mac Studio o MacBook Pro de gama alta); no se detalla el minimo exacto.
- Cabe en consumer GPU: no aplica en el sentido tradicional; requiere Apple Silicon, no tarjetas graficas de consumo tipo RTX.
- Opciones de despliegue: `mlx_lm` (con una build que soporte Inkling, fijada en la PR #2061 del repositorio de herramientas) o `mlx-serve`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-abliterated-MLX-4bit | 126,2 B (MoE) | no disponible | Apache-2.0 | MLX, Apple Silicon | Version abliterated en 4 bits |
| mlx-community/Inkling-2-Small-4bit | 126,2 B (MoE) | no disponible | Apache-2.0 | MLX, Apple Silicon | Pack base sin editar |
| OpenUncensored/Inkling-2-Small-Uncensored | 126,2 B (MoE) | no disponible | Apache-2.0 | Pesos completos | Delta de abliteracion de origen |
| thinkingmachines/Inkling-2-Small | 126,2 B (MoE) | no disponible | Apache-2.0 | Pesos originales | Modelo de origen |

## Limitaciones y advertencias

- La abliteracion reduce los rechazos pero no los elimina, y segun el propio autor tiene un coste pequeno en capacidad general; conviene evaluar sobre prompts propios antes de usar en produccion.
- Solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo editado.
- La edicion solo afecta a proyecciones de salida de capas 9 a 47; el resto del modelo (incluida la torre de vision y el router) es identico al pack base, por lo que los sesgos del modelo original persisten.
- Requiere hardware Apple Silicon y una build especifica de `mlx-lm`; no es portable a CUDA, vLLM, llama.cpp ni Ollama.
- El repositorio ocupa 380,8 GB, lo que exige almacenamiento considerable y memoria unificada elevada.
- Aunque la licencia es Apache-2.0, la responsabilidad sobre el contenido generado por una version sin filtros recae en el usuario.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del resultado del parcheo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanoopy/Inkling-2-Small-abliterated-MLX-4bit
- Modelo de origen: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Pack base MLX 4-bit: https://huggingface.co/mlx-community/Inkling-2-Small-4bit
- Delta de abliteracion: https://huggingface.co/OpenUncensored/Inkling-2-Small-Uncensored
- Herramienta de parcheo: https://github.com/sanosano/mlx-model-ops
