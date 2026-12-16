# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer causal de 27.000 millones de parametros desarrollado por Qwen (Alibaba) que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuerta, y que en su version original incluye codificador de vision y cabecera MTP.

La cuantizacion emplea OBS/GPTQ con group_size=64 y un presupuesto efectivo de 3,99 bits por peso, lo que reduce el peso en disco a 13,401 GB (frente a los 15,495 GB de la variante de 4 bits del mismo autor). El codificador de vision y la cabecera MTP se eliminan, por lo que el resultado es un modelo solo de texto orientado a entornos con memoria limitada.

Su relevancia radica en que permite ejecutar un modelo de 27B con contexto nativo de 262.144 tokens (extensible hasta 1.010.000) en equipos Apple con memoria unificada moderada, a costa de una perdida medible de fidelidad frente a la referencia BF16 (88,78 % de top-1 en WikiText-2 y 6/7 en la comprobacion de respuestas, frente a 7/7 de la variante de 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base); dimension oculta 5120, FFN intermedio 17408 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3 bits OBS/GPTQ (group_size=64, 3,99 bits/peso efectivos); capas mixtas: embed_tokens y lm_head en 8 bits affine, v_proj e in_proj_{a,b} en 6 bits affine, resto de proyecciones de atencion y MLP en 3 bits affine, norms en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 3 shards: model-00001-of-00003.safetensors, model-00002-of-00003.safetensors, model-00003-of-00003.safetensors; 13,4 GB totales |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un modelo de lenguaje causal con codificador de vision (este ultimo eliminado en la cuantizacion). Su columna vertebral combina dos tipos de capa en un patron repetido 16 veces: tres bloques de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) seguidos de un bloque de Gated Attention (24 cabezas Q, 4 cabezas KV, dimension de cabeza 256, RoPE de dimension 64). El vocabulario es de 248.320 tokens con relleno. El modelo base fue entrenado en dos fases (preentrenamiento y postentrenamiento) e incluye una cabecera MTP entrenada con multiples pasos, que la cuantizacion descarta.

La cuantizacion de Xylolabs aplica cuantizacion OBS/GPTQ con group_size=64 y precision mixta por grupo de modulos: los modulos de mayor sensibilidad (embeddings, lm_head, v_proj y las proyecciones de entrada de la atencion lineal) se mantienen en 8 y 6 bits, mientras que el resto de proyecciones de atencion y MLP se comprimen a 3 bits. Las normas permanecen en bfloat16. El resultado son 3,99 bits por peso efectivos y un tamano de 13,401 GB. El autor advierte explicitamente que esta variante esta por debajo de 4,5 bits por peso y debe usarse en escenarios con memoria limitada, recomendando la variante de 4 bits cuando la memoria lo permita.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y codigo: el modelo base Qwen3.6 prioriza "agentic coding", con soporte declarado para flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion de razonamiento ("Thinking Preservation"): opcion del modelo base para retener contexto de razonamiento de mensajes historicos en desarrollo iterativo.
- Capacidades de agente y razonamiento multi-paso, segun las mejoras declaradas para Qwen3.6.
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no disponible en esta cuantizacion (el codificador de vision se elimina).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede generar y revisar codigo en un portatil o Mac Studio con memoria unificada, usando mlx-lm para inferencia y aprovechando el contexto de 262.144 tokens para cargar repositorios completos o varios ficheros en una sola ventana.
- Analisis de repositorios grandes: con contexto extensible hasta 1.010.000 tokens, es adecuado para tareas de razonamiento a nivel de repositorio (busqueda de simbolos, refactorizaciones guiadas, revision de cambios), siempre que el presupuesto de memoria lo permita.
- Desarrollo iterativo con preservacion de razonamiento: la opcion de retener contexto de razonamiento del modelo base reduce el coste de repetir el analisis en sesiones de depuracion o refactorizacion multi-turno.
- Procesamiento de documentos largos en local: resumenes, extraccion de informacion y preguntas sobre contratos, informes o libros tecnicos que superan la ventana de modelos de 8K-32K, sin enviar datos a la nube.
- Prototipado y evaluacion de agentes: al ser un modelo solo de texto y de licencia Apache 2.0, sirve como nucleo de agentes multi-paso en entornos de investigacion donde se necesita ejecucion local y reproducible.
- Despliegue en entornos con memoria limitada: la propia model card lo posiciona para uso con restricciones de memoria; es util en Mac con 16-24 GB de memoria unificada donde la variante de 4 bits (15,495 GB) no cabe con holgura.
- Generacion de texto en lote offline: tareas de etiquetado, clasificacion o generacion masiva en local donde el throughput no es critico y prima el coste cero de API.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia Qwen/Qwen3.6-27B en BF16 (step=1024), no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit (esta ficha) | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La variante de 3 bits pierde aproximadamente 9,2 puntos de top-1 en WikiText-2 respecto a BF16 y falla 1 de las 7 comprobaciones de respuesta, frente a 0 fallos en las variantes de 4, 6 y 8 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 13,401 GB; con overhead de KV cache y activaciones, se recomienda al menos 16 GB de memoria unificada para contextos cortos y 24 GB o mas para contextos largos.
- GPU recomendadas: el formato es MLX, por lo que el objetivo son chips Apple Silicon (series M1 a M4, en configuraciones Pro/Max/Ultra). No es ejecutable directamente en GPU NVIDIA o AMD sin conversion previa.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada; no aplica a GPU consumer NVIDIA en su formato actual.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), con soporte de carga directa desde Hugging Face. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta cuantizacion MLX concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B | 262.144 (ext. 1.010.000) | 13,401 GB | Apache 2.0 | MLX safetensors | Solo texto; 88,78 % top-1 en WikiText-2; 6/7 en answer check |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | 262.144 (ext. 1.010.000) | 15,495 GB | Apache 2.0 | MLX safetensors | Solo texto; 93,56 % top-1 en WikiText-2; 7/7 en answer check |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 (ext. 1.010.000) | no disponible | Apache 2.0 | safetensors Transformers | Referencia; incluye codificador de vision y MTP; compatible con Transformers, vLLM, SGLang, KTransformers |

La comparativa con modelos de otros fabricantes (Gemma4-31B, Claude 4.5 Opus, Qwen3.5-27B) aparece en la model card del modelo base, pero los datos de esa tabla no estan completos en la informacion proporcionada, por lo que no se reproducen aqui.

## Limitaciones y advertencias

- Perdida de fidelidad notable: con 3,99 bits por peso, la top-1 en WikiText-2 cae al 88,78 % y la comprobacion de respuestas falla 1 de 7 casos; el propio autor desaconseja esta variante salvo por restricciones de memoria.
- Sin vision ni MTP: el codificador de vision y la cabecera MTP se eliminan, por lo que no hay capacidades multimodales ni decodificacion especulativa con MTP.
- Solo texto: cualquier caso de uso con imagenes requiere el modelo base completo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo en tareas de razonamiento largo.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento en castellano antes de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.6-27B y las condiciones de uso de Qwen.
- Ecosistema restringido: al ser MLX, no es directamente desplegable en vLLM, SGLang o llama.cpp; requiere Apple Silicon o conversion.
- Contexto extensible a 1.010.000 tokens: no se documenta el coste de memoria de KV cache a esa longitud, que puede exceder la memoria disponible en equipos consumer.
- Modelo con pocas descargas (245) y sin likes: no hay validacion comunitaria extensa de la calidad de esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit/blob/main/BENCHMARKS.md
