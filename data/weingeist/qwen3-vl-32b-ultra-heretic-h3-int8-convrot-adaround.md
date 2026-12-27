# weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound

## Resumen

`weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound` es una cuantizacion INT8 de un text encoder derivado de Qwen3-VL-32B-Instruct, adaptado como codificador de texto para MiniMax H3 en los entornos ComfyUI y SwarmUI. El modelo parte de los pesos bfloat16 sin cuantizar de H3 y aplica optimizacion Prodigy-AdaRound sobre cada capa lineal cuantizada, manteniendo los embeddings y la primera capa en bfloat16 protegido. El resultado es un unico archivo `.safetensors` con metadatos `comfy_quant`, listo para su carga directa como text encoder de MiniMax H3.

La cadena de derivacion parte de Qwen3-VL-32B-Instruct, pasa por una version abliterada y sin censura ("Ultra-Heretic 32B") de llmfan46, se extraen las capas H3 mediante el encoder de ethanfel y finalmente se cuantiza con la herramienta `convert_to_quant` v1.4.2+ de silveroxides y rockerBOO. La cuantizacion usa `--int8 --scaling_mode row` junto con rotacion Hadamard (`--convrot --convrot-group-size 256`) y AdaRound, una combinacion disenada para mejorar la coherencia espacial 3D, la consistencia anatomica y las texturas finas en flujos de generacion de imagen y video.

El modelo es relevante para usuarios de ComfyUI y SwarmUI que necesitan un text encoder INT8 de alta precision para MiniMax H3 sin renunciar a la calidad de los embeddings de entrada. El repo ocupa 28.1 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3-VL-32B-Instruct), adaptado como text encoder de MiniMax H3 |
| Parametros totales | 32B (segun el identificador del modelo base Qwen3-VL-32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con scaling mode row, rotacion Hadamard ConvRot (group size 256) y AdaRound; embeddings y capa 0 en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo con metadatos `comfy_quant`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-32B-Instruct, un transformer multimodal de 32.000 millones de parametros. Sobre esa base se aplico una abliteracion ("Ultra-Heretic 32B", de llmfan46) que elimina las direcciones de rechazo del modelo original, y posteriormente se extrajeron las capas H3 mediante el encoder de ethanfel para su uso como text encoder de MiniMax H3 en ComfyUI y SwarmUI.

La cuantizacion se realizo con `convert_to_quant` v1.4.2+ usando `--int8 --scaling_mode row --convrot --convrot-group-size 256 --qwen_vlm --comfy_quant --save-quant-metadata --low-memory`. La innovacion tecnica principal es la proteccion de las capas de entrada en bfloat16 (`model.embed_tokens.weight` y `model.layers.0`), que evita la perdida de precision en la representacion inicial de tokens, combinada con optimizacion Prodigy-AdaRound y rotacion Hadamard en cada capa lineal cuantizada para reducir el error de cuantizacion en dimensiones espaciales. No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de lenguaje natural, heredados de Qwen3-VL-32B-Instruct.
- Comprension de imagenes y contenido visual, propia de la familia Qwen3-VL.
- Actuacion como text encoder de MiniMax H3 para pipelines de generacion de imagen y video en ComfyUI y SwarmUI.
- Integracion nativa con ComfyUI (carpeta `models/text_encoders`) y SwarmUI (carpeta `Models/clip`).
- Compatibilidad con flujos de Turbo LoRA para previsualizacion rapida.
- Comportamiento sin censura ("uncensored") derivado de la abliteracion Ultra-Heretic.
- Soporte de cuantizacion INT8 con metadatos `comfy_quant` para carga directa en ComfyUI.

## Casos de uso

- Generacion de imagen en ComfyUI: el modelo se coloca en `ComfyUI/models/text_encoders` y se selecciona como text encoder de MiniMax H3; sus embeddings en bfloat16 protegido preservan la fidelidad del prompt en la generacion.
- Generacion de video con MiniMax H3 en SwarmUI: se carga en `SwarmUI/Models/clip` y se usa con los ajustes recomendados de 20 pasos, `res_multistep` y `sgm_uniform` para obtener la mejor calidad sin Turbo LoRA.
- Previsualizacion rapida con Turbo LoRA: el encoder es compatible con flujos Turbo LoRA, lo que permite iterar sobre prompts con menor coste de muestreo antes de lanzar la generacion final.
- Post-procesado de retratos: tras la generacion, el flujo recomendado aplica Face-refine (`max_face_height: 110`, `blend: 0.7`) y RelayVSR X2 (`detail: 0.5-0.6`) para mejorar la consistencia anatomica y las texturas finas.
- Investigacion sobre cuantizacion de modelos: el modelo sirve como referencia reproducible de la combinacion INT8 + ConvRot + AdaRound con embeddings protegidos en bfloat16, documentada con el comando `ctq` completo.
- Evaluacion de modelos abliterados: permite estudiar el efecto de la abliteracion Ultra-Heretic sobre un encoder multimodal de 32B en tareas de generacion condicionada por texto.
- Despliegue en entornos con VRAM limitada: al ser INT8 con un unico archivo safetensors, reduce el espacio en disco y memoria frente a los pesos bfloat16 originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 28.1 GB en disco, lo que da una referencia del peso en INT8 mas embeddings en bfloat16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de 28.1 GB sugiere que no cabe en GPUs de consumo de 24 GB sin offload.
- Opciones de despliegue: ComfyUI y SwarmUI como destinos principales; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound | 32B | no disponible | Apache 2.0 | safetensors INT8 | Text encoder H3 para ComfyUI/SwarmUI con AdaRound y ConvRot |
| ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot | 32B | no disponible | no disponible | safetensors INT8 | Modelo base directo de esta cuantizacion; sin AdaRound ni embeddings protegidos |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | 32B | no disponible | no disponible | no disponible | Base abliterada sin cuantizar de la que derivan las variantes H3 |
| Qwen3-VL-32B-Instruct | 32B | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen sin abliteracion ni adaptacion H3 |

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo del modelo original, por lo que puede generar contenido que el modelo base rechazaria; es responsabilidad del usuario aplicar filtros y politicas de contenido en produccion.
- La cuantizacion INT8 introduce error numerico respecto a los pesos bfloat16; aunque AdaRound y ConvRot lo mitigan, no es equivalente al modelo sin cuantizar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El modelo esta disenado especificamente como text encoder de MiniMax H3 en ComfyUI y SwarmUI; su uso fuera de ese pipeline no esta documentado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica del rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterado y los pesos H3 extraidos pueden tener condiciones adicionales no reflejadas en esta ficha.
- La fecha de creacion del repo (2026-12-26) y la libreria `minimax-h3` indican un ecosistema muy reciente; la documentacion y el soporte pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound
- Modelo base (abliteracion): https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Modelo base (encoder H3): https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
