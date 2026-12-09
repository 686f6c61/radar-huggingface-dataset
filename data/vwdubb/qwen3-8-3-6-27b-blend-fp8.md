# vwdubb/Qwen3.8-3.6-27B-blend-FP8

## Resumen

Qwen3.8-3.6-27B-blend-FP8 es una cuantizacion en FP8 del modelo Qwen3.8-3.6-27B-blend, un merge lineal 50/50 de dos checkpoints de la familia Qwen: Qwen3.6-27B y Qwen3.8-27B. El modelo original fue preparado por JetBrains como derivado no oficial de los modelos Qwen de Alibaba Cloud, y esta version concreta ha sido publicada por el usuario vwdubb en Hugging Face mediante la libreria compressed-tensors. El resultado es un modelo multimodal de tipo image-text-to-text con 27.781 millones de parametros, pensado para ejecucion local en transformers.

La relevancia de este modelo radica en su enfoque de eficiencia: el merge busca combinar las capacidades de dos generaciones distintas de Qwen en un unico checkpoint, y la cuantizacion FP8 reduce el peso en disco y los requisitos de memoria respecto al BF16 original (66,8 GB de repositorio). JetBrains publica evaluaciones internas de eficiencia de tokens en tareas de codigo, orientadas a su producto Junie Local, lo que situa al modelo en el nicho de asistentes de programacion autoalojados.

No se dispone de informacion sobre el proceso de cuantizacion especifico mas alla de la etiqueta compressed-tensors, ni de datos de idiomas soportados, benchmarks publicados en esta ficha concreta o detalles de contexto. La model card heredada del modelo base describe el merge, pero no las caracteristicas del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5; detalles no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base ofrece BF16, GGUF, MLX 4-bit y MTP MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion FP8 via compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un merge lineal por interpolacion de parametros con acumulacion en float32: 0,5 * Qwen/Qwen3.6-27B + 0,5 * Qwen/Qwen3.8-27B, usando las revisiones 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9 y 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0 respectivamente. La configuracion, el tokenizer, el processor y la plantilla de chat se heredan de Qwen3.8-27B. No se realizo entrenamiento adicional ni fine-tuning, ni se utilizaron datos de entrenamiento nuevos para crear el derivado: el proceso consistio unicamente en el merge de checkpoints y, en esta version, en la cuantizacion a FP8.

La arquitectura subyacente corresponde a la familia qwen3_5 con pipeline image-text-to-text, es decir, un modelo capaz de procesar imagenes y texto. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. El modelo base incluye variantes MTP (multi-token prediction) en formato MLX, lo que sugiere soporte de decodificacion especulativa en el ecosistema, pero no se confirma para este checkpoint FP8.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text), segun el pipeline declarado.
- Procesamiento de imagenes junto con texto de entrada, heredado de la configuracion de Qwen3.8-27B.
- Razonamiento y generacion de codigo: el modelo base se evalua en el benchmark interno de codigo de 100 tareas de JetBrains, orientado a asistencia de programacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card base menciona configuraciones de razonamiento con ajustes distintos, pero no se detalla el mecanismo (etiquetas think) para este checkpoint.
- Eficiencia de tokens: el modelo base se presenta con resultados de eficiencia de tokens en tareas de codigo, relevante para agentes que generan muchas llamadas.

## Casos de uso

- Asistente de codigo autoalojado: el modelo puede integrarse en entornos de desarrollo local para autocompletado, explicacion y refactorizacion de codigo, aprovechando que JetBrains lo evalua en un benchmark interno de 100 tareas de programacion y que su cuantizacion FP8 reduce los requisitos de memoria frente al BF16.
- Analisis de capturas de pantalla y diagramas: al ser image-text-to-text, puede recibir imagenes junto a texto para describir interfaces, extraer texto de diagramas o interpretar errores visuales en un flujo de soporte tecnico.
- Documentacion tecnica asistida: generacion de documentacion a partir de fragmentos de codigo e imagenes de arquitectura, con la ventaja de un checkpoint de 27,8B parametros que cabe en GPUs de gama alta consumer en FP8.
- Pipeline de revision de pull requests: el modelo puede resumir cambios y detectar patrones problematicos en diffs, aunque la ausencia de datos confirmados de tool calling limita la automatizacion completa.
- Prototipado de agentes conversacionales multimodales: util para experimentar con entradas de imagen y texto en un entorno transformers estandar, sin depender de APIs externas.
- Investigacion sobre merges de modelos: sirve como caso de estudio reproducible de interpolacion lineal de checkpoints y de cuantizacion FP8 con compressed-tensors, dado que el manifiesto de merge esta publicado.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible sugiere su uso en infraestructuras de inferencia gestionadas que aceptan safetensors FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint FP8. La model card del modelo base referencia una grafica de tareas completadas frente a tokens de salida en el benchmark interno de 100 tareas de codigo de JetBrains, pero no se proporcionan cifras numericas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 28 GB solo para pesos (27,78B parametros a 1 byte por parametro), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 32-40 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) no es suficiente para FP8 completo sin offloading, y se requeririan dos GPUs o cuantizaciones adicionales.
- Cabe en consumer GPU: no de forma directa en 24 GB; si en configuraciones multi-GPU o con cuantizacion GGUF/MLX del modelo base (disponibles en el repositorio de JetBrains).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con compressed-tensors; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este checkpoint FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vwdubb/Qwen3.8-3.6-27B-blend-FP8 | 27,78B | no disponible | Apache 2.0 | Hugging Face, FP8 |
| JetBrains/Qwen3.8-3.6-27B-blend (BF16) | 27,78B | no disponible | Apache 2.0 | Hugging Face, BF16 |
| JetBrains/Qwen3.8-3.6-27B-blend-GGUF | 27,78B | no disponible | Apache 2.0 | Hugging Face, GGUF |
| JetBrains/Qwen3.8-3.6-27B-blend-MLX-4bit | 27,78B | no disponible | Apache 2.0 | Hugging Face, MLX 4-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta afiliado, patrocinado ni respaldado por Alibaba Cloud ni Alibaba Group.
- Al ser un merge lineal sin entrenamiento adicional, puede heredar inconsistencias entre los dos checkpoints originales; no se han publicado evaluaciones independientes de calidad.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- La cuantizacion FP8 puede degradar ligeramente la calidad respecto al BF16; no se han publicado metricas de esa degradacion.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de uso aceptable recuerda que el uso para infringir derechos de propiedad intelectual de terceros puede violar la ley.
- El modelo tiene solo 24 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- La fecha de creacion (2026-09-26) y actualizacion (2026-10-18) indican un artefacto reciente; conviene verificar el manifiesto de merge antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/Qwen3.8-3.6-27B-blend-FP8
- Modelo base BF16: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend
- Variante GGUF: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend-GGUF
- Variante MLX 4-bit: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend-MLX-4bit
- Variante MTP MLX 4-bit: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend-MTP-MLX-4bit
- Model card de Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Model card de Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de JetBrains sobre Junie Local: https://blog.jetbrains.com/junie/2026/09/smarter-local-al/
- Resumen de datos de entrenamiento de Qwen: https://qwen.ai/training-data-summary
