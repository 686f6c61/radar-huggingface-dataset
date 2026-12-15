# ourstar/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF

## Resumen

`ourstar/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF` es una cuantizacion en formato GGUF (Q4_K_M) de `DreamFast/gemma-3-12b-it-heretic-v2`, un modelo derivado de Gemma 3 12B Instruct de Google al que se ha aplicado una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las restricciones de contenido. El repositorio ha sido generado mediante el espacio GGUF-my-repo de ggml.ai, que convierte checkpoints de Hugging Face a GGUF usando llama.cpp.

El modelo resultante esta pensado para ejecucion local en CPU/GPU con llama.cpp, Ollama u otros runtimes compatibles con GGUF, y aparece etiquetado por el autor con usos relacionados con generacion de video (LTX-2, ComfyUI) como text encoder, ademas de generacion de texto general. Los metadatos del Hub indican 11.766.034.176 parametros y un tamano de repositorio de 7,3 GB, coherente con una cuantizacion de 4 bits de un modelo de ~12B.

Es relevante ahora porque muestra la tendencia creciente de modelos derivados "uncensored" distribuidos en GGUF para consumo local, aunque conviene tratarlo como un artefacto derivado no oficial, con las advertencias de licencia y seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 12B Instruct; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | 11.766.034.176 (~11,8B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card sugiere `-c 2048` en el ejemplo de llama-server, pero no confirma el maximo) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otros tipos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (archivo `gemma-3-12b-it-heretic-v2-q4_k_m.gguf`) |
| Tamano del repositorio | 7,3 GB |
| Libreria / runtime | transformers, llama.cpp, GGUF |
| Modelo base | DreamFast/gemma-3-12b-it-heretic-v2 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un Gemma 3 12B Instruct (arquitectura transformer decoder-only de Google) al que se ha aplicado "abliteration", una tecnica de edicion de pesos que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones. El resultado es un modelo "uncensored" con menor tendencia a negarse a responder. El autor del derivado lo etiqueta como "heretic" y "abliteration".

La cuantizacion Q4_K_M se ha realizado con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, que aplica cuantizacion de 4 bits con mezcla de bloques K-quant. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia abliteration y la cuantizacion.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 12B Instruct (no verificados en esta ficha).
- Modo "uncensored": menor probabilidad de rechazo ante peticiones sensibles gracias a la abliteration.
- Uso como text encoder en pipelines de generacion de video (etiquetas `ltx-2`, `comfyui`, `video-generation`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada (aunque Gemma 3 base es multimodal, esta cuantizacion GGUF se declara solo como text-generation).

## Casos de uso

- Generacion de texto local en ingles: ejecucion en equipos de consumo con llama.cpp u Ollama gracias a la cuantizacion Q4_K_M de ~7,3 GB, adecuada para portatiles con 8-16 GB de RAM/VRAM.
- Text encoder en pipelines de generacion de video: las etiquetas `ltx-2`, `comfyui` y `video-generation` indican que el autor lo orienta a servir de codificador de prompts en flujos de ComfyUI con LTX-2.
- Prototipado de asistentes conversacionales sin filtros corporativos: util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, no para produccion orientada a usuarios finales.
- Experimentacion con tecnicas de abliteration: permite comparar el comportamiento del modelo "heretic" frente al Gemma 3 original en tareas de rechazo y seguridad.
- Generacion de codigo y textos tecnicos en entornos offline: al ser GGUF, funciona sin conexion en estaciones de trabajo con GPU consumer.
- Evaluacion de cuantizacion: sirve para medir la perdida de calidad de Q4_K_M frente al checkpoint original en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~7,3 GB para el archivo Q4_K_M; en la practica se recomienda al menos 8 GB de VRAM o RAM libre para cargar el modelo completo, y 10-12 GB para margen de contexto y overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (cualquiera con >=8 GB de VRAM puede ejecutarlo con llama.cpp).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090).
- Despliegue: llama.cpp (CLI y servidor), Ollama (importando el GGUF), y otros runtimes compatibles con GGUF; no se recomienda vLLM/TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ourstar/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF | ~11,8B | no disponible | GGUF Q4_K_M | gemma | Derivado uncensored de Gemma 3 12B |
| DreamFast/gemma-3-12b-it-heretic-v2 | ~11,8B | no disponible | safetensors (presumible) | gemma | Checkpoint original sin cuantizar |
| google/gemma-3-12b-it | ~12B | no disponible | safetensors | gemma | Modelo oficial de Google, con filtros de seguridad |
| Gemma 3 12B en otras cuantizaciones GGUF (Q5_K_M, Q8_0) | ~11,8B | no disponible | GGUF | gemma | Mayor calidad a cambio de mas VRAM |

## Limitaciones y advertencias

- La abliteration elimina filtros de rechazo: el modelo puede generar contenido sensible, ofensivo o peligroso con mayor facilidad; no es apto para produccion orientada a usuarios sin capas de moderacion adicionales.
- Riesgo de alucinacion y degradacion de calidad por la cuantizacion Q4_K_M frente al checkpoint original.
- Solo declara soporte de ingles (`en`); el rendimiento en castellano no esta garantizado.
- La licencia `gemma` (Gemma Terms of Use) impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue.
- Es un artefacto derivado no oficial: el autor del repositorio no es Google ni el autor del modelo base, y la trazabilidad de la cuantizacion depende de GGUF-my-repo.
- El README menciona `Medvedko/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF` como repo de referencia, mientras que el ID del Hub es `ourstar/...`; puede tratarse de un fork o renombrado, lo que anade incertidumbre sobre el mantenimiento.
- Las etiquetas de video (`ltx-2`, `comfyui`) no estan respaldadas por documentacion tecnica en la model card; su uso como text encoder debe validarse empiricamente.
- No hay informacion sobre contexto maximo real, tool calling ni capacidades multimodales en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ourstar/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/DreamFast/gemma-3-12b-it-heretic-v2
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Repositorio citado en el README: https://huggingface.co/Medvedko/gemma-3-12b-it-heretic-v2-Q4_K_M-GGUF
