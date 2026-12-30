# weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound

## Resumen

`weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound` es una cuantizacion INT8 de un text encoder multimodal derivado de Qwen3-VL-32B, adaptado como encoder de texto para MiniMax H3 en flujos de ComfyUI y SwarmUI. Lo publica el usuario weingeist el 26 de diciembre de 2026 y parte de dos modelos base: la version abliterada de 32 mil millones de parametros de llmfan46 y los pesos bfloat16 de ethanfel empaquetados para H3.

El modelo resuelve el problema de ejecutar un encoder de 32B en GPUs de consumo dentro de pipelines de generacion de imagen y video, manteniendo precision suficiente para coherencia espacial y texturas finas. Para ello aplica cuantizacion INT8 con rotacion de Hadamard (ConvRot, tamano de grupo 256) y optimizacion AdaRound capa por capa, dejando las capas de embedding y la primera capa del transformer en bfloat16 sin cuantizar.

Su relevancia es practica: se distribuye como un unico fichero `.safetensors` de 28,1 GB con metadatos `comfy_quant`, listo para cargarse en ComfyUI o SwarmUI, y conserva la licencia Apache 2.0 del modelo original. La arquitectura subyacente es la de Qwen3-VL-32B (transformer denso con codificador visual), aunque los datos concretos de contexto y composicion del entrenamiento no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal Qwen3-VL-32B (text encoder para MiniMax H3) |
| Parametros totales | 32B (segun el nombre del modelo y la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 con ConvRot (Hadamard, grupo 256) y AdaRound; capas 0 y embeddings en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico fichero con metadatos `comfy_quant`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 de `Qwen3-VL-32B-Instruct-ultra-uncensored-heretic` (version abliterada de Qwen3-VL-32B), reconstruida a partir de los pesos bfloat16 que ethanfel preparo para MiniMax H3. La arquitectura es la de Qwen3-VL, un transformer multimodal con torre de vision, aunque la version publicada aqui se emplea en ComfyUI y SwarmUI como encoder de texto de H3, no como modelo generativo autonomo.

El proceso de cuantizacion se realizo con `convert_to_quant` v1.4.2 o superior y la bandera `--qwen_vlm`, que preserva en bfloat16 las capas de entrada (`model.embed_tokens.weight` y `model.layers.0`). Cada capa lineal cuantizada paso por optimizacion Prodigy-AdaRound combinada con rotacion de Hadamard (`--convrot --convrot-group-size 256`), escalado por filas y generacion de metadatos de cuantizacion (`--save-quant-metadata`). El autor atribuye a este esquema mejoras de coherencia espacial 3D, consistencia anatomica y textura superficial fina frente a builds INT8 anteriores. No se especifican datos de entrenamiento, token count, composicion del dataset ni si hubo RLHF o DPO. La marca "ultra uncensored heretic" procede de la version abliterada de llmfan46, es decir, la eliminacion de direcciones de rechazo del modelo original, no de un proceso de RLHF documentado aqui.

## Capacidades

- Generacion y comprension de texto con el modelo base Qwen3-VL-32B (razonamiento, codigo, matematicas).
- Capacidades multimodales heredadas del base Qwen3-VL (torre de vision), aunque el uso documentado es como text encoder de MiniMax H3.
- Integracion directa en ComfyUI (`ComfyUI/models/text_encoders`) y SwarmUI (`SwarmUI/Models/clip`).
- Compatibilidad con flujos de MiniMax H3 en ComfyUI, tanto con sampling de 20 pasos con `res_multistep` + `sgm_uniform` sin Turbo LoRA como con workflows Turbo LoRA para previsualizacion rapida.
- Recomendaciones de post-procesado asociadas: Face-refine (`max_face_height: 110`, `blend: 0.7`) y RelayVSR X2 (`detail: 0.5-0.6`).
- Respuestas sin filtros de rechazo gracias al proceso de abliteracion del modelo base.
- Soporte de tool calling, function calling, agentes y modo thinking: no documentado en la model card.

## Casos de uso

- Generacion de imagen en ComfyUI: colocar el `.safetensors` en `ComfyUI/models/text_encoders` y seleccionarlo como encoder de MiniMax H3 para sampling de 20 pasos con `res_multistep` + `sgm_uniform`; la cuantizacion INT8 reduce VRAM manteniendo calidad.
- Generacion de video con MiniMax H3 en SwarmUI: cargar el fichero en `SwarmUI/Models/clip` y usarlo como text encoder en pipelines H3, donde la precision AdaRound favorece la coherencia espacial y temporal.
- Refinado de retratos: combinar el modelo con Face-refine (`max_face_height: 110`, `blend: 0.7`) y RelayVSR X2 (`detail: 0.5-0.6`) para tareas de mejora facial y de detalle en imagenes generadas.
- Previsualizacion rapida en produccion: usar el modelo con Turbo LoRA para iteraciones de baja latencia antes de lanzar el render final con el sampling completo.
- Experimentacion con modelos sin censura: al derivar de una version abliterada, sirve para investigacion sobre comportamiento de modelos multimodal sin alineamiento y estudio de sesgos residuales.
- Reproduccion de cuantizaciones: el comando `ctq` documentado permite reconstruir la cuantizacion a partir de los pesos bfloat16 de H3, util para auditar el proceso o generar variantes con otros grupos de ConvRot.
- Despliegue como text encoder multimodal en entornos de investigacion: su condicion de 32B cuantizado a INT8 permite cargarlo en GPUs de 24-48 GB para pruebas de prompts complejos con vocabulario amplio, siempre con las limitaciones de contexto no documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 28,1 GB en INT8 (mas bfloat16 en capas de entrada), por lo que se necesita del orden de 30-40 GB de VRAM para carga completa mas activaciones, aunque el autor uso `--low-memory` en la generacion del fichero.
- GPU recomendadas: A100 40/80 GB, H100, A6000 48 GB o RTX 6000 Ada; en consumer, RTX 4090 24 GB solo con tecnicas de offload o carga parcial.
- Cabe en consumer GPU: una RTX 4090 de 24 GB no puede cargar los 28,1 GB del fichero completos; requiere descarga a disco o RAM.
- Opciones de despliegue: ComfyUI, SwarmUI y cualquier runtime que lea `safetensors` con metadatos `comfy_quant`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica que `res_multistep` + `sgm_uniform` en 20 pasos ofrece la mejor calidad sin Turbo LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Uso | Licencia |
|---|---|---|---|---|---|
| weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound | 32B | safetensors (comfy_quant) | INT8 ConvRot + AdaRound | Text encoder H3 en ComfyUI/SwarmUI | Apache 2.0 |
| ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot | 32B | safetensors | INT8 ConvRot (build anterior) | Text encoder H3 | Apache 2.0 (derivado) |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | 32B | safetensors | BF16 | Modelo multimodal general abliterado | Apache 2.0 (derivado) |
| Qwen/Qwen3-VL-32B-Instruct | 32B | safetensors | BF16 | Modelo multimodal general | Apache 2.0 |

La ficha de ethanfel corresponde al build INT8 ConvRot previo al esquema AdaRound y capas de entrada protegidas en bfloat16 de esta publicacion.

## Limitaciones y advertencias

- La model card no documenta longitud de contexto, idiomas soportados ni benchmarks; no debe asumirse rendimiento equivalente al Qwen3-VL-32B original.
- Al ser un derivado cuantizado y abliterado, hay riesgo de alucinacion y de degradacion en tareas de matematicas y codigo que dependen de la precision numerica original.
- La abliteracion elimina el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido sensible; debe usarse con filtros y politicas de contenido en produccion.
- No se documentan especificaciones del proceso de cuantizacion en capas de atencion, solo en lineales, ni evaluaciones de perplejidad frente al BF16.
- El fichero unico de 28,1 GB no cabe en GPUs de 24 GB en carga completa; requiere 40 GB o tecnicas de offload.
- No se documenta soporte para runtimes distintos de ComfyUI/SwarmUI (vLLM, llama.cpp, Ollama, TGI).
- El numero de descargas (854) y el creado (26-12-2026) indican un modelo reciente y poco validado por la comunidad; no hay evidencia publica de estabilidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de las versiones base abliteradas no se detallan mas alla de la misma licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weingeist/Qwen3-VL-32B-Ultra-Heretic-H3-INT8-ConvRot-AdaRound
- Modelo base (abliterado): https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Modelo base H3 INT8 ConvRot: https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot
- Pesos BF16 de H3: https://huggingface.co/ethanfel/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot/blob/main/qwen3vl_32b_h3_ultra_uncensored_heretic_bf16.safetensors
- Qwen3-VL-32B Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct/tree/main
- Herramienta de cuantizacion convert_to_quant: https://github.com/silveroxides/convert_to_quant
