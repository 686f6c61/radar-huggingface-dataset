# nlight/gemma-4-e2b-text-mixed-4-6bit

## Resumen

`nlight/gemma-4-e2b-text-mixed-4-6bit` es una cuantizacion en formato MLX del modelo base `google/gemma-4-E2B`, publicada por el usuario nlight y orientada exclusivamente a generacion de texto en Apple Silicon. El autor ha eliminado por completo los pesos de vision y audio del modelo original, dejando una variante "text in, text out" de 3,2 GB que conserva los 4.647.449.891 parametros del checkpoint safetensors subyacente.

La innovacion principal de esta build es una cuantizacion mixta: la tabla de embeddings por capa (`embed_tokens_per_layer`, que segun el autor representa la mitad del modelo) se cuantiza a 4 bits, mientras que el resto de pesos cuantizados se mantienen a 6 bits con tamano de grupo 64. Esta estrategia reduce el peso en disco y memoria frente a una cuantizacion uniforme de 6 bits, a costa de una mayor perdida de precision en la capa de embeddings.

Se trata de un modelo base, no de un modelo de chat: continua texto en lugar de seguir instrucciones, y requiere el token `<bos>` que anade el tokenizer. Su relevancia practica es acotada: es un artefacto de cuantizacion para inferencia local en Mac con MLX, con licencia Apache 2.0 y sin descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E2B; no se detalla en la model card) |
| Parametros totales | 4.647.449.891 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4 bits en `embed_tokens_per_layer`, 6 bits en el resto (group size 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, libreria MLX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la model card proporcionada. El nombre "E2B" y la existencia de una tabla `embed_tokens_per_layer` sugieren una arquitectura de tipo transformer con embeddings por capa, pero no se confirma ni el tipo exacto de atencion, ni si es un modelo denso o MoE, ni el numero de capas o dimensiones ocultas. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion y conversion: esta build parte de `mlx-community/gemma-4-e2b-8bit` (no de los pesos en precision completa), se le aplica la cuantizacion mixta 4/6 bits descrita y se eliminan los modulos de vision y audio. No se especifica si se realizo calibracion adicional, evaluacion de perplejidad tras la cuantizacion ni verificacion de degradacion respecto al checkpoint de 8 bits.

## Capacidades

- Generacion y continuacion de texto en modo base (no instrucciones, no chat).
- Razonamiento y conocimiento general heredados del modelo base, sujetos a la perdida de precision de la cuantizacion mixta.
- Sin soporte de vision: los pesos multimodales han sido eliminados explicitamente.
- Sin soporte de audio: los pesos de audio han sido eliminados explicitamente.
- Tool calling / function calling: no disponible (no es un modelo de instrucciones).
- Agentes y razonamiento multi-paso: no disponible en esta variante base.
- Capacidades multilingues: no documentadas en la model card.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado de autocompletado en Mac: usar `mlx_lm.generate` con `--ignore-chat-template` para continuar frases en local, aprovechando que el modelo funciona como completador de texto puro sin necesidad de plantilla de chat.
- Evaluacion de tecnicas de cuantizacion: comparar la perplejidad y la calidad de salida de esta build mixta 4/6 bits frente a `mlx-community/gemma-4-e2b-8bit` para medir el coste real de cuantizar los embeddings a 4 bits.
- Generacion de texto en entornos con memoria unificada limitada: los 3,2 GB del repo permiten cargar el modelo en Macs con 8-16 GB de RAM, algo inviable con el checkpoint de 8 bits.
- Fines educativos y de investigacion: estudiar el comportamiento de un modelo base en tareas de continuacion de texto sin las capas de alineacion de un modelo de chat.
- Pruebas de integracion con MLX: validar pipelines de inferencia en Apple Silicon antes de escalar a checkpoints mayores o a modelos de instrucciones.
- Generacion offline de texto de relleno o sintetico en flujos de trabajo donde no se requiere seguir instrucciones ni mantener conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones con el checkpoint de 8 bits del que deriva.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,2 GB de pesos mas overhead de inferencia; en la practica, entre 4 y 6 GB de memoria unificada para contexto corto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 8 GB o mas de memoria unificada, aunque 16 GB es recomendable para contextos largos.
- GPU NVIDIA: no aplicable a este formato; para A100, H100 o RTX 4090 habria que usar el checkpoint original o una cuantizacion GGUF/AWQ equivalente.
- Opciones de despliegue: `mlx-lm` (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nlight/gemma-4-e2b-text-mixed-4-6bit | 4.647.449.891 | no disponible | 4/6 bits mixta (MLX) | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community/gemma-4-e2b-8bit (modelo de partida) | no disponible | no disponible | 8 bits | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (modelo original) | no disponible | no disponible | Precision completa | Licencia Gemma 4 | Hugging Face |

La comparativa se limita a los tres checkpoints citados en la model card. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo como asistente requiere tecnicas de prompting propias de modelos base.
- Requiere el token `<bos>`; el tokenizer lo anade automaticamente, pero omitirlo o usar plantillas de chat produce salidas degeneradas.
- La cuantizacion mixta degrada especialmente la tabla de embeddings (4 bits), lo que puede afectar a la calidad en vocabularios amplios o idiomas poco representados; no se documenta evaluacion de esta perdida.
- Eliminacion de vision y audio: cualquier caso de uso multimodal es imposible con este checkpoint.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles.
- Riesgo de alucinacion inherente a un modelo base sin alineacion; no apto para produccion sin filtros y evaluacion previa.
- Licencia Apache 2.0 declarada, pero con enlace a la licencia de Gemma 4 de Google: conviene verificar los terminos de uso comercial del modelo base antes de desplegarlo.
- Solo compatible con MLX/Apple Silicon; no hay pesos GGUF ni safetensors genericos para otros runtimes.
- Sin descargas registradas ni comunidad que valide la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/nlight/gemma-4-e2b-text-mixed-4-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Checkpoint de partida: https://huggingface.co/mlx-community/gemma-4-e2b-8bit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
