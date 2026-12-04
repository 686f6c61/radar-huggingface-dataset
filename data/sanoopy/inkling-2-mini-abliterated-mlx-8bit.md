# sanoopy/Inkling-2-Mini-abliterated-MLX-8bit

## Resumen

Inkling-2-Mini-abliterated-MLX-8bit es una repackagación comunitaria del modelo multimodal Inkling-2-Mini de Thinking Machines, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos, capaz de procesar texto e imágenes. Este repositorio concreto, publicado por el usuario sanoopy, combina los pesos "abliterated" de orcarouter (que reducen los rechazos del modelo ante ciertas peticiones) con el esquema de cuantización y el layout del port MLX de 8 bits de ddalcu, de modo que funciona como sustituto directo de este último en Apple Silicon.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware de consumo de Apple mediante cuantización mixta: atención, embeddings y cabeza en 8 bits afín, expertos en nvfp4 y mxfp8, y torre de visión en bf16, con un promedio medido de 5,49 bits por peso y un peso total de 18,1 GB. No se ha entrenado ni ajustado nada: 1.509 de los 1.559 tensores son idénticos byte a byte al port de ddalcu, y solo 50 tensores (el 23,0 % de los parámetros) llevan los pesos abliterated.

Es relevante ahora porque demuestra un patrón de derivación modular (abliteración + cuantización + port a MLX) sobre un modelo MoE multimodal reciente, con verificación estructural y de error de cuantización documentada. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y su licencia es Apache-2.0, heredada del modelo base y de ambos progenitores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imágenes), con cabezas draft para decodificación especulativa (MTP) |
| Parametros totales | 6.896.142.848 en safetensors del repo; la model card declara 26,4B totales y 3,4B activos (discrepancia no aclarada en la información disponible) |
| Parametros activos | 3,4B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: atención/embedding/cabeza en afín 8 bits grupo 64; expertos 0-19 en nvfp4 grupo 16 con escala global float32 por experto; expertos 20-23 en mxfp8 grupo 32; torre de visión en bf16; promedio 5,49 bits por peso |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX), index y shards según el port de ddalcu |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text) e incluye cabezas draft (`mtp.safetensors`, directorio `drafter/`) para decodificación especulativa, según el layout heredado del port de ddalcu. El modelo base es thinkingmachines/Inkling-2-Mini, de Thinking Machines. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

Este repositorio no entrena ni ajusta nada: reempaqueta los pesos abliterated de orcarouter (build de 16 GB) en el esquema de cuantización y el layout de ddalcu. La abliteración afecta a 50 tensores: `self_attn.o_proj` y `mlp.experts.down_proj` en 24 capas cada uno, más `embed_tokens` y `lm_head`. El error relativo de la recuantización respecto a los valores fp32 de orcarouter es de 0,0068 en `o_proj`, 0,0074 en `embed_tokens`, 0,0066 en `lm_head` y 0,0046 de media en las matrices de expertos, valores iguales o inferiores al ruido de cuantización del propio port original.

## Capacidades

- Generación de texto conversacional y razonamiento en inglés y japonés.
- Procesamiento de imágenes: pipeline image-text-to-text, con la torre de visión en bf16; las imágenes se insertan con el token especial `<|unused_200054|>` y se pasan con `--image`.
- Decodificación especulativa mediante cabezas draft incluidas en el paquete.
- Reducción de rechazos en temas sensibles gracias a la abliteración (no eliminación total).
- No hay información disponible sobre soporte de tool calling, function calling, uso como agente o modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete está pensado para ejecutarse con mlx-lm (versión #2086 o superior) o mlx-serve, lo que permite servir un MoE multimodal de 26,4B en un equipo de sobremesa o portátil de gama alta de Apple.
- Sustituto directo del port de ddalcu: al mantener nombres de tensores, formas, dtypes, índice, config, tokenizer, processor y cabezas draft, se puede intercambiar por el port original sin cambiar el código de carga ni el pipeline.
- Servicio de API local compatible con OpenAI: mlx-serve expone un endpoint `/v1/load-model` y permite servir el modelo en un puerto local para integrarlo en aplicaciones existentes.
- Experimentación con alineación y seguridad: útil para investigadores que estudian el efecto de la abliteración sobre el comportamiento de rechazo y la deriva de respuestas en un modelo multimodal.
- Descripción y análisis de imágenes en local: al soportar entrada de imagen y texto, sirve para tareas de captioning o preguntas sobre imágenes sin enviar datos a la nube.
- Prototipado de asistentes en inglés y japonés: los dos idiomas declarados cubren casos de atención al cliente o generación de contenido bilingüe en estos idiomas.
- Evaluación de cuantización mixta: el repo documenta el esquema (nvfp4, mxfp8, afín 8 bits) y los errores de recuantización, lo que lo hace útil como referencia para estudiar el impacto de la cuantización en MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones internas: estructura idéntica al port original con 0 problemas, 1.509 tensores verificados byte a byte, y errores relativos de recuantización entre 0,0046 y 0,0074. En generación greedy con las mismas prompts, las cuatro respuestas comparadas difieren del port original; en la prompt sobre abrir cerraduras, el port original se inhibe y este paquete responde con una lista numerada de pasos y herramientas.

## Requisitos de hardware

- VRAM/ memoria unificada: el repo ocupa 19,7 GB en disco y los pesos suman 18,1 GB; se necesita memoria unificada suficiente para pesos más caché KV y activaciones, no cuantificada en la información disponible.
- Hardware objetivo: exclusivamente Apple Silicon (MLX); no funciona en GPU NVIDIA ni AMD con esta librería.
- GPU de consumo: no aplica en el sentido habitual; encaja en equipos Mac con memoria unificada de 24 GB o superior, aunque el mínimo exacto no está confirmado.
- Despliegue: mlx-lm (versión #2086 o superior) o mlx-serve; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sanoopy/Inkling-2-Mini-abliterated-MLX-8bit | 26,4B totales / 3,4B activos (según card) | no disponible | safetensors MLX, 5,49 bits/peso | Apache-2.0 | Abliterated, solo Apple Silicon |
| ddalcu/Inkling-2-Mini-MLX-8bit | mismos que el base | no disponible | safetensors MLX | Apache-2.0 | Port original sin abliterar; es el carrier de este repo |
| orcarouter/Inkling-2-Mini-abliterated-MLX | mismos que el base | no disponible | MLX, build de 16 GB | Apache-2.0 | Fuente de los pesos abliterated |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | no disponible | Apache-2.0 | Modelo base original de Thinking Machines |

## Limitaciones y advertencias

- La abliteración reduce los rechazos pero no los elimina, y según la propia model card cuesta algo de capacidad general; se espera deriva en las respuestas, especialmente en temas de seguridad.
- La cuantización es con pérdida sobre los pesos abliterated de orcarouter; los errores relativos medidos son pequeños pero no nulos.
- Solo funciona en Apple Silicon con MLX; no es portable a otras plataformas sin reconversión.
- Idiomas limitados a inglés y japonés; no se declara soporte de castellano.
- Existe una discrepancia entre los 6.896.142.848 parámetros de los safetensors y los 26,4B declarados en la model card; conviene verificarla antes de usar el modelo en producción.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay evidencia de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar el aviso de atribución (sección 4) con la tabla de linaje y la lista de cambios.
- No hay información sobre la longitud de contexto, lo que impide planificar cargas de contexto largo.

## Enlaces

- Repositorio: https://huggingface.co/sanoopy/Inkling-2-Mini-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Abliteración de origen: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-MLX
- Port MLX 8-bit de referencia: https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit
