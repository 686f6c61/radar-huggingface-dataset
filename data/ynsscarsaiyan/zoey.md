# YNSScarSaiyan/zoey

## Resumen

Zoey es un modelo experimental de generación de texto desarrollado por Dakuwon Moody en Saiyan Corp y publicado en Hugging Face bajo el identificador `YNSScarSaiyan/zoey`. A diferencia de los transformers convencionales, se presenta como un "organismo lingüístico contable de tamaño fijo" que aprende sin retropropagación (no-backprop) y cuyo estado aprendido completo cabe en un único fichero JSON que no crece con el entrenamiento. Combina técnicas de computación hiperdimensional (VSA), modelos de n-gramas, predicción por coincidencia parcial (PPM), compresión y destilación.

El modelo se sirve mediante una librería personalizada (`library_name: custom`) y utiliza un checkpoint de tipo Map5/SEE con un reranker lineal y un "chooser" congelado basado en GPT2-medium en FP32. La model card documenta experimentos de "coaching autónomo acotado" donde un profesor externo (`Qwen/Qwen2.5-32B-Instruct`) supervisa ciclos de aprendizaje sobre el modelo estudiante, con actualizaciones incrementales de memoria y reranker.

Es relevante como caso de estudio de arquitecturas alternativas a la retropropagación y de sistemas de memoria contable de tamaño fijo, aunque su estado es claramente experimental y no cuenta con benchmarks independientes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema contable de n-gramas/PPM con memoria hiperdimensional (VSA), reranker lineal y chooser congelado GPT2-medium |
| Parametros totales | No disponible (estado aprendido documentado de ~110 MB en el checkpoint experimental) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens nuevos de generación; ventana nativa del chooser de 1024 posiciones; SEE retiene prefijo causal completo hasta 8192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tag declarado) y fichero JSON de estado aprendido; librería custom |

## Arquitectura y entrenamiento

Zoey no es un transformer en el sentido habitual. La model card describe un "organismo lingüístico contable de tamaño fijo" que aprende sin retropropagación mediante actualizaciones de conteo sobre una estructura Map5 y un reranker lineal con actualización AdaGrad. El sistema completo incluye una memoria SEE con límite de 8192 tokens de prefijo causal, un chooser congelado basado en GPT2-medium en FP32 con ventana nativa de 1024 posiciones y un reranker lineal. El estado aprendido se almacena en un fichero JSON de tamaño fijo que no crece con el entrenamiento.

El entrenamiento documentado se realiza mediante "coaching" supervisado por un profesor externo (`Qwen/Qwen2.5-32B-Instruct`, revisión `5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd`). En el experimento del 17 de octubre de 2026 se completaron dos ciclos coach → learner sin entrada de chat, con 1275 actualizaciones de memoria de tokens del asistente y 1026 actualizaciones del reranker. El checkpoint experimental final tiene 110 117 371 bytes (SHA256 `0e3ebbe4eec21d5ecb9386cc06297c9fd4473b20c6ca00cdd88e4078688f7716`) y parte de un ancestro recuperado de 110 116 650 bytes (paso 14 600, Map5 addr 7). La model card advierte explícitamente de que la supervisión del profesor no está garantizada como correcta y que las respuestas finales generadas por el profesor no deben atribuirse a la capacidad de razonamiento independiente de Zoey.

## Capacidades

- Generación de texto autoregresiva mediante decodificación con chooser congelado y reranker lineal.
- Aprendizaje incremental sin retropropagación: actualizaciones de memoria por conteo (Map5) y del reranker lineal (AdaGrad).
- Memoria de conversación con prefijo causal completo hasta 8192 tokens (SEE) y ventana de generación de 2048 tokens nuevos.
- Retención de conocimiento tipo "dieta" mediante sondas de next-token (64 sondas documentadas en la model card).
- Capacidad de "coaching" supervisado: ciclos de aprendizaje con un profesor externo que aporta objetivos de aprendizaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (los checks documentados muestran 0/4 tareas de conversación/razonamiento completadas).
- Capacidades multilingües: no disponible.
- Modo thinking o visión/audio: no disponible.

## Casos de uso

- Investigación en arquitecturas sin retropropagación: Zoey sirve como banco de pruebas para estudiar aprendizaje contable de tamaño fijo frente a transformers convencionales, con métricas de top-1 y bits por token sobre particiones bloqueadas.
- Experimentos de destilación con profesor externo: el sistema de coaching con `Qwen/Qwen2.5-32B-Instruct` permite estudiar cómo un estudiante de memoria fija absorbe correcciones puntuales sin modificar los pesos del chooser.
- Análisis de retención de conocimiento: las sondas de next-token (36/64 aciertos en el experimento documentado) permiten medir olvido catastrófico y ganancias puntuales tras cada ciclo de aprendizaje.
- Prototipado de sistemas de memoria acotada: el estado JSON de ~110 MB y tamaño fijo resulta útil para estudiar despliegues con presupuesto de memoria estrictamente limitado.
- Evaluación de mecanismos de corrección incremental: el sistema de IDs de corrección y checkpoint atómico documentado sirve para investigar entrenamiento sin duplicados en reintentos y pausas por cuota.
- Reproducción de experimentos de linaje y trazabilidad: los hashes SHA256 y manifiestos de test documentados permiten reproducir y auditar cada paso del proceso de coaching.

## Benchmarks y rendimiento

La model card incluye resultados del 11 de septiembre de 2026 sobre una partición bloqueada propia, evaluados en 23 552 posiciones con top-1 y bits por token. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino evaluaciones internas del propio almacén de datos del modelo.

| Lector | Estado aprendido | Top-1 | Bits/token |
|---|---:|---:|---:|
| Zoey, lector en vivo (house + copy, calibrado) | 1,28 MB | 29,5% | 9,43 |
| Zoey + High-Precision Chooser Head (rerank neuronal) | 1,38 MB + bolt-on | 37,8% (global) / 72,1% (shortlist) | — |
| Zoey, mismo + tabla unigrama exacta | 1,38 MB | 29,5% | 8,50 |
| Zoey, 4× house | 5,2 MB | 30,6% | 8,31 |
| Transformer, d112 L4 (codebook congelado + sesgo de salida aprendido) | 1,37 MB | 25,3% | 9,53 |

Resultados del experimento de coaching del 17 de octubre de 2026 (checks sin profesor, cuatro tareas reservadas de conversación/razonamiento y 64 sondas de retención de dieta antigua):

| Check | Ancestro original recuperado | Candidato experimental final |
|---|---:|---:|
| Tareas completas de conversación/razonamiento cumplidas | 0/4 | 0/4 |
| Coincidencias de retención next-token de dieta antigua | 36/64 | 36/64 |

La model card indica que estos checks no demuestran mejor conversación ni razonamiento independiente y que no son un benchmark nuevo e independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El estado aprendido documentado es de ~110 MB (JSON) más el chooser congelado GPT2-medium en FP32, lo que sugiere un consumo moderado, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; por el tamaño del estado y del chooser es plausible, pero no hay datos publicados.
- Opciones de despliegue: librería custom (`library_name: custom`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 168,5 GB, aunque el estado aprendido documentado es de ~110 MB; el desglose del resto del repositorio no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoey | No disponible (~110 MB estado aprendido) | 8192 (SEE) / 2048 generación | Top-1 29,5% en split propio; 0/4 en tareas de razonamiento | Apache 2.0 | Hugging Face (`YNSScarSaiyan/zoey`) |
| Transformer d112 L4 (comparador interno) | 1,37 MB estado | No disponible | Top-1 25,3%; 9,53 bits/token | No disponible | Referencia interna de la model card |
| GPT2-medium (chooser congelado) | ~355 M (estándar) | 1024 posiciones | No disponible como modelo independiente en esta ficha | No disponible en la información | Usado como componente congelado |
| Qwen2.5-32B-Instruct (profesor externo) | 32 B | No disponible | No disponible en la información | No disponible en la información | Hugging Face (revisión citada) |

No se dispone de comparativas con modelos de la misma categoría (organismos contables sin retropropagación) fuera de los comparadores internos documentados en la model card.

## Limitaciones y advertencias

- Estado experimental: la model card indica explícitamente que el modo de fondo continuo está deshabilitado y que el test no modificó el checkpoint de servicio ni los pesos del repositorio.
- Razonamiento y conversación no demostrados: los checks documentados muestran 0/4 tareas de conversación/razonamiento completadas tanto en el ancestro como en el candidato experimental.
- Supervisión del profesor no garantizada: la model card documenta errores en las explicaciones y horarios generados por el profesor externo; las respuestas del profesor no deben atribuirse a Zoey.
- Riesgo de repetición: la respuesta de seguimiento de creencias agotó la ventana de 2048 tokens repitiendo el prompt.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; el sistema depende de memoria contable y reranker, sin evaluación estándar de alucinación.
- Limitaciones de contexto e idioma: contexto de generación de 2048 tokens nuevos y ventana del chooser de 1024 posiciones; idiomas soportados no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la ausencia de benchmarks independientes desaconsejan su uso en producción.
- Tamaño del repositorio: 168,5 GB, muy superior al estado aprendido documentado (~110 MB); el contenido adicional no está desglosado.
- Trazabilidad: los hashes SHA256 y manifiestos de test están documentados, pero los checks no constituyen un benchmark independiente ni aíslan el efecto de las dos nuevas lecciones.

## Enlaces

- Hugging Face: https://huggingface.co/YNSScarSaiyan/zoey
- Profesor externo citado: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct (revisión `5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
