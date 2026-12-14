# RanYunQing/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario RanYunQing a partir del trabajo de cuantización de AtomicChat. Se trata de una variante "uncensored" (abliterated) del modelo original, es decir, se ha aplicado una técnica de abliteration para eliminar los mecanismos de rechazo de respuestas que incorpora el modelo base tras su entrenamiento con alineamiento. El objetivo declarado es ofrecer un modelo que no rechace peticiones que el original sí bloquearía, manteniendo el resto de capacidades del modelo de partida.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B), lo que lo sitúa en la categoría de modelos eficientes en inferencia pese a su tamaño total. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (visión y texto). La licencia es Apache 2.0.

La relevancia de esta ficha radica en que documenta una cuantización comunitaria de un modelo reciente, con múltiples formatos de cuantización (desde IQ2_XXS hasta Q8_0), pensada para ejecución local mediante llama.cpp y con un LoRA de reparación opcional que mejora la eficiencia de generación. No obstante, la información pública disponible es limitada y muchos datos técnicos del modelo base no están confirmados en la documentación proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; multimodal (image-text-to-text) |
| Parametros totales | 35B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según denominación A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; además safetensors en BF16, NVFP4 y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional de inferencia comparable a un modelo denso de ~3B pese a la capacidad total. El pipeline declarado (image-text-to-text) indica que el modelo acepta entradas multimodales de imagen y texto, aunque no se detalla en la información disponible la arquitectura exacta del codificador visual ni la composición del dataset de entrenamiento del modelo base.

Sobre esta base, el publicador ha aplicado una técnica de abliteration para eliminar los rechazos, generando la variante "Uncensored". La model card documenta una versión v6 con un "Repair LoRA" de rango 8 que se aplica en tiempo de inferencia para corregir la degradación introducida por la abliteration. Según los datos del autor, esta combinación reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de finalización en 2.400 comparaciones pareadas sobre ocho formatos GGUF, con una precisión agregada de 2.067/2.400 (86,13 %) frente a 2.025/2.400 (84,38 %) de la versión anterior. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidades típicas del modelo base; no confirmadas explícitamente en la información disponible).
- Modo "uncensored": no aplica los rechazos del modelo original ante peticiones que este bloquearía, según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución local mediante llama.cpp y la aplicación Atomic Chat.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo frente al original, comparando respuestas y midiendo el efecto de la abliteration en dominios controlados.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación y clasificadores de contenido, ya que genera respuestas que el modelo base bloquearía y sirve como caso adversario.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles donde el modelo original rechazaría la petición.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en equipos con VRAM limitada mediante llama.cpp, con el LoRA de reparación para reducir la verbosidad.
- Procesamiento de documentos con imagen y texto: al ser multimodal, puede emplearse para tareas de descripción o extracción sobre capturas e imágenes combinadas con instrucciones textuales.
- Pruebas comparativas de cuantización: los ocho formatos publicados permiten medir el impacto de la cuantización en calidad y velocidad sobre el mismo conjunto de 300 preguntas documentado por el autor.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento comparando la versión anterior con la v6 más el Repair LoRA sobre 300 preguntas por formato (2.400 comparaciones pareadas en total). No son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas internas del autor.

| Formato | Tokens medios (antiguo → nuevo) | Ahorro | Segundos medios (antiguo → nuevo) | Ahorro | Aciertos / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4 % | 7,80 → 6,28 | 19,4 % | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3 % | 7,59 → 6,21 | 18,2 % | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8 % | 6,87 → 5,44 | 20,8 % | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1 % | 6,45 → 5,35 | 17,1 % | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3 % | 6,31 → 5,73 | 9,3 % | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1 % | 6,68 → 5,41 | 19,0 % | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0 % | 6,58 → 5,33 | 18,9 % | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7 % | 6,38 → 5,58 | 12,5 % | 254 → 259 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que las cuantizaciones van de 23 GB a 60 GB en disco, según el formato. La cuantización IQ2_XXS (~23 GB) es la más ligera y la Q8_0 (~60 GB) la más pesada. La VRAM necesaria para inferencia debe añadir el contexto y los buffers de llama.cpp a estos valores; no se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las cuantizaciones de 23-30 GB pueden caber en GPUs consumer de gama alta (RTX 4090, 24 GB) solo con formatos IQ2/IQ3 y contexto reducido; los formatos Q5-Q8 requieren GPUs profesionales (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU consumer: solo las cuantizaciones más bajas (IQ2_XXS, IQ2_XS, IQ3_S) y con margen ajustado en tarjetas de 24 GB; el resto requiere mayor VRAM.
- Opciones de despliegue: llama.cpp (llama-server), aplicación Atomic Chat, y API alojada en aimlapi.com. Los safetensors (BF16, NVFP4, FP8) permiten otros motores, pero no se detallan en la información disponible.
- Latencia y throughput: la model card reporta tiempos medios de finalización de 5,3 a 6,3 segundos por respuesta con la v6 más Repair LoRA en las pruebas del autor; no se especifica el hardware empleado, por lo que no es posible extrapolar throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF y safetensors en HF | Variante abliterated con Repair LoRA |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | HF | Modelo original con rechazos; referencia de calidad |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) más allá del modelo base.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada al público sin filtros externos.
- El autor reporta que el modelo original rechazó 19 de 20 prompts dañinos, mientras que esta variante no rechazó ninguno de los 20 dañinos ni de los 20 seguros; esto evidencia una pérdida total del mecanismo de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos.
- La cuantización introduce degradación adicional; los formatos IQ2 tienen menor precisión (242-251 aciertos sobre 300) que Q4-Q8 (259-267).
- El LoRA de reparación debe corresponder a la versión v6 de los GGUF; usar el LoRA original con los GGUF v6 es incorrecto según la model card.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/RanYunQing/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Safetensors BF16 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Resultados de métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Resultados v6 + Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- Release anterior: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/220263cd4e7087d6f95292b1facd6445b2326a07
- Build GGUF 1.5: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
