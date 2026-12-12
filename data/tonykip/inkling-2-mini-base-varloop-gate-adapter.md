# Tonykip/inkling-2-mini-base-varloop-gate-adapter

## Resumen

`Tonykip/inkling-2-mini-base-varloop-gate-adapter` es un adaptador de investigación publicado por el usuario Tonykip sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base`, desarrollado por Thinking Machines Lab. No es un modelo nuevo entrenado desde cero, sino un conjunto de checkpoints y scripts de reproducción que documentan un estudio de interpretabilidad mecánica sobre el comportamiento de bucle (looping) interno de la arquitectura Inkling-2. El adaptador entrena únicamente el 0,1077 % de los parámetros del modelo base (28.422.144 de 26.386.412.544), congelando el resto.

El hallazgo central del trabajo es que el modelo base, cuando se le fuerza a ejecutar más pasadas de bucle de las que vio en preentrenamiento (K = 3 fijo), entra en un atractor de ciclo límite de período 3 en lugar de converger. El adaptador, que solo modifica las compuertas de mensaje entre bucles (`message_input.query` y los 48 módulos `q/k/v/mlp_message_gate`), convierte ese oscilador en un punto fijo convergente y permite ejecutar el modelo con K = 4..8 pasadas, mejorando la precisión en tareas de razonamiento multi-salto.

La relevancia del artefacto es doble: por un lado, demuestra que es posible desbloquear cómputo en tiempo de inferencia (test-time compute) con un ajuste mínimo de parámetros; por otro, publica sondas de interpretabilidad que transfieren de forma zero-shot entre el modelo base y su versión post-entrenada con RL (`Inkling-2-Mini`). El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y MoE, base Inkling-2-Mini-Base |
| Parametros totales | 26.386.412.544 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador de 145 tensores fp32) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini-Base es un transformer con bucles (looped transformer) que reutiliza un bloque de capas un número fijo de pasadas K = 3 durante el preentrenamiento (`is_varloop: false`). La arquitectura incluye un preludio, un cuerpo con capas de atención y mezcla de expertos (MoE), un bloque final denominado Coda (capas 18..23) y 48 módulos `Inkling2LoopMessageGate` que transmiten el estado entre pasadas consecutivas. El estudio identifica además un reloj interno de 16 coordenadas (con `d_2027` como coordenada principal y `d_2230` en antifase) que se reinicia en cada pasada múltiplo de 3.

El adaptador congela el 99,8923 % de los pesos (todos los expertos MoE, router, atención, convoluciones, embeddings, Prelude y Coda) y entrena solo `message_input.query` (110.592 parámetros) más los 48 módulos de compuerta `q/k/v/mlp_message_gate` (28.311.552 parámetros). La desviación relativa de pesos resultante es del 0,71 % (`||Delta W|| / ||W_0||`). No se especifican en la información disponible el número de tokens de entrenamiento del adaptador, la composición del dataset ni si hubo RLHF o DPO; el dataset asociado es `Tonykip/inkling-2-mini-loop-dynamics-audit`, que contiene trayectorias de activaciones.

## Capacidades

- Generación de texto y razonamiento multi-salto (multi-hop) con cómputo variable en tiempo de inferencia (K = 4..8 pasadas).
- Ejecución de bucles adicionales más allá del régimen de preentrenamiento (K = 3) sin divergencia, gracias a la conversión del atractor periódico en punto fijo.
- Sondas de interpretabilidad (probe/NLA) que leen estados internos del modelo y transfieren zero-shot entre el modelo base y la versión post-entrenada con RL.
- Detección silenciosa de contenido latente en el modelo (tarea Taboo) antes de la generación de la respuesta.
- Separación de seguridad pre-generación (experimento FORTRESS) entre entradas benignas y adversarias.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecánica: el adaptador y el dataset asociado permiten reproducir el análisis de dinámica de bucles y de las coordenadas del reloj interno sobre el modelo base.
- Estudio de cómputo en tiempo de inferencia: sirve para experimentar con el número de pasadas K como variable de control y medir su efecto en precisión sobre tareas de razonamiento.
- Auditoría de seguridad de modelos: la sonda de separación pre-generación (FORTRESS) puede emplearse para detectar intenciones adversarias antes de que el modelo emita una respuesta.
- Evaluación de transferencia entre modelos: las sondas entrenadas sobre el modelo base permiten analizar qué cambia tras 2,2 billones de tokens de RL en la versión post-entrenada.
- Reproducción de experimentos académicos: los scripts incluidos permiten replicar los resultados de multi-hop y de los benchmarks GPQA Diamond y MMLU-Pro.
- Desarrollo de técnicas de ajuste eficiente: el patrón de entrenar solo compuertas entre bucles (0,1077 % de parámetros) puede servir de referencia para desbloquear capacidades latentes en otros modelos con arquitecturas similares.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 160 problemas multi-hop a ciegas (`MultiHop-160`) y sobre GPQA Diamond + MMLU-Pro:

| Benchmark y condicion | K=1 | K=2 | K=3 | K=4 | K=5 | K=6 | K=7 | K=8 |
|---|---|---|---|---|---|---|---|---|
| MultiHop-160, base sin guiado | 18,1 % | 38,8 % | 55,6 % | 43,1 % | 23,8 % | 41,9 % | 34,4 % | 20,6 % |
| MultiHop-160, adaptador de compuertas | no disponible | no disponible | 55,62 % (nativo) | 75,62 % | 72,50 % | no disponible | no disponible | 65,00 % |
| GPQA Diamond + MMLU-Pro, adaptador | no disponible | no disponible | no disponible | 55,00 % (+12,5 pts) | no disponible | no disponible | no disponible | 55,00 % (+10,0 pts) |

Otros resultados citados: precisión del 100 % en 5-hop con K = 6 (frente al 40 % nativo) y del 85 % en 6-hop con K = 4 (frente al 25 % nativo). En la tarea Taboo doble ciego, la sonda alcanza un 20,0 % en posición 1 y un 60,0 % en Top-5 en la pasada 3, frente a azar en la sonda sin centrar.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base completo de 26.386 millones de parámetros para funcionar.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 52,8 GB solo para pesos, más memoria de activaciones y caché; no se dispone de cifras oficiales de VRAM total en la información proporcionada.
- GPU recomendadas: no disponibles en la información; por tamaño, el modelo base en bf16 no cabe en GPU de consumo de 24 GB sin cuantización.
- Despliegue: el código de ejemplo usa `transformers` con `Inkling2LoopForConditionalGeneration`, `device_map="cuda"` y la utilidad `enable_fast_causal_conv1d()` para activar una implementación precompilada de CUDA causal-conv1d v4. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base (Thinking Machines) | 26.386 M | no disponible | Looped transformer con MoE, K = 3 fijo | no disponible en la informacion | Hugging Face |
| Este adaptador (Tonykip) | 28,4 M entrenables (0,1077 %) | no disponible | Desbloqueo de bucles K = 4..8 sobre el base | apache-2.0 | Hugging Face |
| Inkling-2-Mini (Thinking Machines) | no disponible | no disponible | Version post-entrenada con 2,2 T tokens de RL | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es un adaptador de investigación, no un modelo listo para producción; su valor principal es reproducir un estudio de interpretabilidad.
- Los resultados de mejora (75,62 % en K = 4, 65,00 % en K = 8) provienen de 160 problemas multi-hop seleccionados por el autor; no hay validación independiente.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento multilingüe del adaptador.
- El adaptador solo modifica compuertas entre bucles; cualquier capacidad del modelo base que dependa de otros módulos queda intacta, pero tampoco se ve mejorada.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini-Base`, que no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Los resultados de la sonda Taboo y FORTRESS son experimentales y se miden sobre conjuntos pequeños (20-25 casos), por lo que su robustez estadística es limitada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Tonykip/inkling-2-mini-base-varloop-gate-adapter
- Dataset de auditoría de dinámica de bucles: https://huggingface.co/datasets/Tonykip/inkling-2-mini-loop-dynamics-audit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Modelo post-entrenado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
