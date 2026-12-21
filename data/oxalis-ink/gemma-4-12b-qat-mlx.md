# oxalis-ink/gemma-4-12b-qat-mlx

## Resumen

`oxalis-ink/gemma-4-12b-qat-mlx` es una exportación cuantizada en formato MLX del modelo multimodal `google/gemma-4-12B-it-qat-q4_0-unquantized`, un modelo de la familia Gemma 4 de Google con 12 000 millones de parámetros nominales segun su denominacion. El autor, `oxalis-ink`, ha convertido los pesos del backbone de texto a cuantizacion afin 4-bit de MLX con `group_size=32`, manteniendo normas, escalares y capas de vision en `bfloat16`, y ha eliminado las capas de audio no utilizadas.

El resultado es un paquete listo para ejecutarse en el ecosistema MLX de Apple (Apple Silicon), con el backbone de texto en 4 bits y una arquitectura de vision en precision completa, lo que permite inferencia imagen-texto-a-texto en hardware de consumo. Ademas, incluye un drafter MTP (multi-token prediction) pre-cuantizado a 4 bits en `mtp/assistant-mlx-4bit/`, derivado de `google/gemma-4-12B-it-qat-q4_0-unquantized-assistant`, pensado para decodificacion especulativa mediante `MTPDrafterModelFactory`.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar Gemma 4 multimodal en Mac con MLX, con licencia Apache 2.0 y un tamano de repositorio de 7,9 GB. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la informacion publicada es escasa: no se detallan idiomas, benchmarks ni parametros exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), exportado con arquitectura MLX `gemma4_unified`; incluye drafter MTP para decodificacion especulativa |
| Parametros totales | 12 000 millones nominales (segun el nombre del modelo); recuento exacto no disponible |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX affine con `group_size=32` en el backbone de texto; `bfloat16` en normas, escalares y capas de vision; drafter MTP tambien en 4-bit MLX affine |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it-qat-q4_0-unquantized`, un modelo de la familia Gemma 4 de Google orientado a conversacion y a tareas imagen-texto-a-texto (`pipeline_tag: image-text-to-text`). La exportacion de `oxalis-ink` conserva la arquitectura `gemma4_unified` y aplica cuantizacion afin 4-bit de MLX con `group_size=32` a los pesos del backbone de texto, mientras que las capas de normalizacion, los escalares y el tower de vision permanecen en `bfloat16` para preservar precision en componentes sensibles.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Si se indica que el modelo base es una variante QAT (quantization-aware training) de Gemma 4, lo que sugiere que el proceso de cuantizacion se integro durante el entrenamiento para reducir la perdida de calidad. La exportacion elimina los pesos `audio_tower` y `embed_audio` y fija `audio_config` a `null`, por lo que el modelo resultante no procesa audio. Ademas, incorpora un drafter MTP de 23 capas cuantizadas (omitiendo pesos `centroids`) que habilita decodificacion especulativa mediante `MTPDrafterModelFactory`.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Procesamiento multimodal imagen-texto-a-texto: entrada de imagenes y texto, salida de texto.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct.
- Decodificacion especulativa mediante el drafter MTP incluido, orientada a reducir latencia en generacion autoregresiva.
- Ejecucion nativa en el ecosistema MLX (Apple Silicon).
- Capacidades de audio: no disponibles (capas de audio eliminadas en esta exportacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto en un entorno MLX sobre Apple Silicon, aprovechando la cuantizacion 4-bit para caber en memoria unificada de equipos de consumo y responder a consultas sobre el contenido visual.
- Descripcion y analisis de imagenes en flujos de trabajo personales o de investigacion: adecuado para prototipos de vision-lenguaje que requieran ejecucion local sin depender de APIs externas, gracias a la licencia Apache 2.0.
- Generacion de texto conversacional en aplicaciones de escritorio: el backbone de texto en 4-bit reduce el uso de memoria y permite integrar el modelo en aplicaciones nativas de macOS mediante MLX.
- Decodificacion especulativa en produccion local: el drafter MTP incluido permite acelerar la generacion en escenarios de baja latencia, cargandolo directamente con `MTPDrafterModelFactory`.
- Experimentacion con cuantizacion QAT: util para investigadores que quieran evaluar el impacto de la cuantizacion 4-bit affine (`group_size=32`) frente a los pesos `bfloat16` originales en tareas de vision-lenguaje.
- Base para fine-tuning o adaptacion en MLX: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en dominios concretos sobre hardware Apple.
- Evaluacion comparativa de exportaciones MLX: util para desarrolladores que comparen el rendimiento de exportaciones 4-bit frente a otras precisiones en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 7,9 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos; el consumo real en inferencia sera superior por el estado de activaciones y el contexto, aunque no se dispone de cifras exactas.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1, M2, M3, M4 y variantes Pro/Max/Ultra); no se especifican requisitos minimos concretos.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon; no se indica soporte para GPU NVIDIA en esta exportacion.
- Opciones de despliegue: MLX (libreria principal), con carga del drafter MTP mediante `MTPDrafterModelFactory`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| `oxalis-ink/gemma-4-12b-qat-mlx` | 12B nominales | No disponible | Imagen-texto-a-texto | Apache 2.0 | MLX safetensors 4-bit |
| `google/gemma-4-12B-it-qat-q4_0-unquantized` | 12B nominales | No disponible | Imagen-texto-a-texto | Apache 2.0 | Safetensors (base) |
| `google/gemma-4-12B-it-qat-q4_0-unquantized-assistant` | No disponible | No disponible | No disponible | Apache 2.0 | Safetensors (drafter MTP) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje; debe validarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia de Gemma 4 enlazada por el autor.
- La exportacion elimina las capas de audio, por lo que no hay soporte de audio.
- El modelo tiene 0 descargas y 0 likes, y la model card es minima; no hay evidencia publica de validacion o benchmarks.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Disenado para MLX/Apple Silicon; no se garantiza compatibilidad con otros entornos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oxalis-ink/gemma-4-12b-qat-mlx
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Drafter MTP: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
