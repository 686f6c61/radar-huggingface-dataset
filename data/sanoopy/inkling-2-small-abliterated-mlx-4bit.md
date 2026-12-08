# sanoopy/Inkling-2-Small-abliterated-MLX-4bit

## Resumen

Inkling-2-Small-abliterated-MLX-4bit es una derivacion del modelo multimodal Inkling-2-Small de Thinking Machines, publicada por el usuario sanoopy. Se trata de un pack de pesos en formato MLX cuantizado a 4 bits, al que se le ha aplicado la edicion de "abliteration" de rango 2 publicada por OpenUncensored sobre el modelo original. El objetivo es reducir la tasa de rechazos (refusals) del modelo base manteniendo la mayor parte de sus capacidades, en un formato optimizado para ejecucion en Apple Silicon.

El modelo es de tipo Mixture-of-Experts (MoE) con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Cuenta con 126.230.587.392 parametros totales segun los safetensors del repositorio, aunque al ser MoE solo una fraccion de ellos se activa por token (dato de parametros activos no disponible en la informacion proporcionada). La ventana de contexto, los idiomas y los detalles de entrenamiento originales no se detallan en la model card de esta derivacion.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal de gran tamano, una edicion de abliteration quirurgica documentada tensor a tensor, y una cuantizacion MLX 4-bit orientada a hardware de Apple. La model card es inusualmente transparente sobre el proceso de parcheo, incluyendo un manifiesto con SHA-256 de los tensores modificados, lo que facilita la auditoria de la derivacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text) |
| Parametros totales | 126.230.587.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (afin 4-bit g64 en atencion; nvfp4 o mxfp8 en expertos) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo original Inkling-2-Small es un transformer MoE multimodal con torre de vision, segun se deduce de la pipeline image-text-to-text y de las referencias a "vision tower" en la model card. La derivacion aqui descrita no entrena el modelo: parte del pack cuantizado `mlx-community/Inkling-2-Small-4bit` y aplica una edicion de abliteration de rango 2 sobre un conjunto definido de proyecciones de salida. Concretamente, se reemplazan 226 tensores correspondientes a `self_attn.o_proj` y `mlp.experts.down_proj` en las capas 9 a 47 (39 capas), junto con sus escalas y sesgos, y el `global_scale` por experto en las 31 capas nvfp4.

Cada tensor reemplazado se de-cuantiza a fp32, se edita como W' = W - s · Q·Qᵀ·W (rango 2, con fuerza por capa) y se re-cuantiza en su propio esquema. Las proyecciones de entrada de atencion, el router, los embeddings, las normas y la torre de vision permanecen intactos. De los 97 shards del pack, 58 son byte-identicos al base (enlaces simbolicos a los blobs originales) y 39 contienen los tensores parcheados. El repositorio incluye un `PATCH_MANIFEST.json` con la lista de tensores parcheados por shard, la revision de origen y el SHA-256 del `edit.pt` utilizado. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes y texto combinados (image-text-to-text), con soporte de entrada de imagen mediante `--image` en `mlx_lm generate`.
- Razonamiento multimodal basado en la arquitectura MoE del modelo original.
- Capacidad de seguir instrucciones conversacionales multi-turno.
- Reduccion de rechazos respecto al modelo base gracias a la edicion de abliteration.
- No se documenta soporte explicito de tool calling, function calling, agentes o multi-step reasoning en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo `language: en`.

## Casos de uso

- Prototipado local en Apple Silicon: el pack MLX 4-bit permite ejecutar un modelo MoE de 126 mil millones de parametros en hardware de Apple, lo que facilita experimentacion sin GPU dedicada.
- Investigacion sobre abliteration: el manifiesto de parcheo y los SHA-256 permiten reproducir y auditar el efecto de la edicion de rango 2 sobre las proyecciones de salida, util para estudiar tecnicas de reduccion de refusals.
- Generacion de descripciones de imagenes: al ser image-text-to-text, puede usarse para captioning o analisis visual en ingles, con la torre de vision intacta del modelo base.
- Evaluacion comparativa de censura: util para comparar la tasa de rechazos frente al modelo base en el mismo conjunto de prompts, ya que solo difieren en las proyecciones parcheadas.
- Asistente conversacional sin filtros para entornos controlados: adecuado para pruebas internas donde se requiere baja tasa de rechazo, siempre con revision humana.
- Docencia y divulgacion sobre cuantizacion MLX: el repositorio ilustra como se combinan cuantizacion 4-bit, esquemas nvfp4/mxfp8 y ediciones de bajo rango en un mismo pack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 380,8 GB, por lo que se requiere un Mac con memoria unificada muy alta (del orden de 400 GB o mas) para cargar el pack completo en 4 bits.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra o superiores) con memoria unificada suficiente; no es compatible de forma nativa con CUDA.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano del pack y por el formato MLX.
- Opciones de despliegue: `mlx-lm` (con la build que incluye el PR #2061) o `mlx-serve`; no aplica vLLM, llama.cpp ni TGI de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sanoopy/Inkling-2-Small-abliterated-MLX-4bit | 126,2 B (MoE) | no disponible | MLX 4-bit safetensors | Apache-2.0 | Abliterated, solo Apple Silicon |
| mlx-community/Inkling-2-Small-4bit | 126,2 B (MoE) | no disponible | MLX 4-bit safetensors | Apache-2.0 | Base sin editar, mismo layout |
| OpenUncensored/Inkling-2-Small-Uncensored | 126,2 B (MoE) | no disponible | no disponible | Apache-2.0 | Delta de abliteration de origen |
| thinkingmachines/Inkling-2-Small | 126,2 B (MoE) | no disponible | no disponible | Apache-2.0 | Modelo original de Thinking Machines |

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no los elimina, y conlleva una ligera perdida de capacidad general; conviene evaluar con prompts propios.
- El modelo solo declara soporte de ingles, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo original no documentados en esta derivacion.
- El pack esta disenado exclusivamente para Apple Silicon y MLX; no es portable a CUDA sin conversion.
- El tamano del repositorio (380,8 GB) y los 126 mil millones de parametros totales exigen hardware con memoria unificada muy elevada.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el usuario.
- La model card advierte de que la edicion afecta solo a proyecciones de salida y no a la torre de vision ni al router, por lo que el comportamiento multimodal puede diferir del texto.

## Enlaces

- Hugging Face: https://huggingface.co/sanoopy/Inkling-2-Small-abliterated-MLX-4bit
- Modelo base (pack MLX): https://huggingface.co/mlx-community/Inkling-2-Small-4bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Delta de abliteration: https://huggingface.co/OpenUncensored/Inkling-2-Small-Uncensored
