# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

Gemma 4 12B es un modelo multimodal de Google DeepMind que forma parte de la familia Gemma 4, publicada bajo licencia Apache 2.0. Esta ficha concreta describe la versión cuantizada a 8 bits en formato MLX publicada por Xylolabs, derivada del modelo base `google/gemma-4-12B`. La conversión omite las torres de visión y audio, por lo que el artefacto resultante es un modelo de generación de texto puro optimizado para `mlx-lm` en hardware Apple Silicon.

El modelo base emplea una arquitectura densa (no MoE) de aproximadamente 11.900 millones de parámetros, con soporte nativo de razonamiento mediante modos de pensamiento configurables y una ventana de contexto que la model card upstream describe como de hasta 256K tokens para la familia, aunque la guía de hardware de esta conversión recomienda 32K en la práctica. La cuantización a 8 bits reduce el peso a 12,652 GB, manteniendo una divergencia KL de 0,004048 frente a los pesos BF16 en WikiText-2 y un 97,451% de acuerdo top-1.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 12B en un Mac con 24 GB de memoria unificada con pérdida de calidad muy baja respecto al original. Es una opción interesante para desarrolladores que quieran inferencia local de calidad en portátiles y equipos de sobremesa de Apple sin depender de GPU dedicadas ni de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4); esta conversión solo incluye pesos de texto |
| Parámetros totales | 11.907.350.272 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K en el modelo base según la model card upstream; la guía de hardware de esta conversión recomienda 32K |
| Tipos de cuantización | 8 bits (esta versión); existe variante 4 bits y GGUF del mismo autor |
| Idiomas soportados | más de 140 según la model card upstream; no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm` 0.32.2) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, diseñada por Google DeepMind con variantes densas y MoE. La familia incorpora procesamiento multimodal nativo (texto, imagen, vídeo y audio en los tamaños E2B, E4B y 12B) sin codificadores separados, es decir, un enfoque «encoder-free». Los modelos están entrenados con modos de pensamiento configurables que permiten activar o desactivar el razonamiento explícito en tiempo de inferencia. La model card upstream no detalla el número exacto de tokens de entrenamiento ni la composición del dataset para el 12B, y remite al informe técnico (arXiv:2607.02770) para esos datos.

Esta conversión concreta, realizada por Xylolabs, aplica cuantización de 8 bits sobre los pesos BF16 del modelo original, eliminando las torres de visión y audio. El resultado es un artefacto exclusivamente de texto. La model card del autor reporta métricas de fidelidad frente a BF16: KL de 0,004048 y acuerdo top-1 del 97,451% en WikiText-2, y KL de 0,003660 y 97,873% en un conjunto held-out. No se documenta en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

## Capacidades

- Generación de texto en más de 140 idiomas según la model card upstream.
- Razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generación de código y resolución de problemas matemáticos, según la descripción de la familia Gemma 4.
- Capacidades multimodales (imagen, vídeo y audio) en el modelo base, pero **no disponibles en esta conversión MLX**, que omite las torres correspondientes.
- Contexto largo: hasta 256K tokens en el modelo base; la guía práctica de esta conversión sugiere 32K.
- No se documenta en la información disponible soporte explícito de tool calling o function calling para esta conversión.
- No se documenta en la información disponible soporte de agentes o razonamiento multi-paso más allá del modo de pensamiento del modelo base.

## Casos de uso

- Asistente de texto local en Mac: ejecutar el modelo con `mlx-lm` en un Mac mini M4 de 24 GB o superior para tareas de redacción, resumen y preguntas-respuestas, aprovechando que el artefacto de 12,7 GB cabe en memoria unificada.
- Procesamiento por lotes de documentos largos: usar la ventana de contexto extendida (hasta 32K recomendados en esta conversión) para resumir informes, extraer entidades o clasificar textos extensos sin trocear en exceso.
- Generación de código en local para desarrolladores: el modelo base está orientado a tareas de código; esta conversión permite autocompletado y explicación de fragmentos en un portátil Apple sin conexión.
- Prototipado de aplicaciones multilingües: con más de 140 idiomas en el modelo base, sirve para validar flujos de traducción o atención al cliente en varios idiomas antes de pasar a producción.
- Investigación y evaluación de cuantizaciones: el repositorio incluye métricas de fidelidad (KL, top-1) frente a BF16, útil para estudiar el impacto de la cuantización a 8 bits en tareas reales.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar datos sensibles sin enviarlos a servicios externos, siempre que se acepte la licencia Apache 2.0.
- Educación y demostraciones: servir un modelo de 12B en hardware de consumo para talleres o clases sobre inferencia local con MLX.

## Benchmarks y rendimiento

La model card del autor proporciona métricas de fidelidad de la cuantización frente a los pesos BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,004048 | 97,451% | 0,003660 | 97,873% | 6/7 |
| MLX 4-bit | 6,896 GB | 0,054240 | 91,422% | 0,053412 | 91,608% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta conversión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,7 GB para los pesos en 8 bits; se necesita margen adicional para el contexto y el runtime de MLX.
- Hardware recomendado según la model card del autor: Mac mini M4 con 24 GB, Mac Studio M5 Max (36, 48, 64 o 128 GB), Mac Studio M5 Ultra (96, 256 o 512 GB).
- Para equipos de 16 GB, el autor recomienda la variante de 4 bits (6,9 GB) con contexto de 32K.
- Cabe en GPU de consumo Apple Silicon con 24 GB o más de memoria unificada; no se documenta soporte para GPU NVIDIA en esta conversión (formato MLX).
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate`; el autor también publica pesos GGUF en `Xylolabs/gemma-4-12B-GGUF` para otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-12B-MLX-8bit | 11,9B | 256K (base); 32K recomendado | MLX safetensors 8-bit | Apache 2.0 | Solo texto; métricas de fidelidad publicadas |
| Xylolabs/gemma-4-12B-MLX-4bit | 11,9B | 256K (base); 32K recomendado | MLX safetensors 4-bit | Apache 2.0 | Menor tamaño (6,9 GB), mayor pérdida (top-1 91,4%) |
| google/gemma-4-12B | 11,9B | 256K | safetensors BF16 | Apache 2.0 | Modelo base multimodal completo (texto, imagen, audio, vídeo) |
| Xylolabs/gemma-4-12B-GGUF | 11,9B | 256K (base) | GGUF | Apache 2.0 | Alternativa para llama.cpp y otros runtimes |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Esta conversión elimina las torres de visión y audio: no es multimodal, a pesar de que el modelo base sí lo es.
- La ventana de contexto real recomendada por el autor es de 32K, muy por debajo de los 256K del modelo base; usar contextos mayores puede degradar el rendimiento o agotar memoria.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad para esta conversión.
- Sesgos: no se detallan en la información disponible; se recomienda consultar el informe técnico del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio por las obligaciones de atribución de la conversión.
- Dependencia de `mlx-lm==0.32.2`: versiones distintas pueden no cargar los pesos correctamente.
- Solo para hardware Apple Silicon; no es desplegable en GPU NVIDIA sin recurrir a la variante GGUF.
- Las métricas de fidelidad (KL, top-1) son sobre WikiText-2 y un conjunto held-out, no sobre tareas downstream; el «answer check» de 6/7 indica que al menos una respuesta de prueba falló frente a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- GitHub de Google Gemma: https://github.com/google-gemma
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
