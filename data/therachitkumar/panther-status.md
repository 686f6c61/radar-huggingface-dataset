# therachitkumar/panther-status

## Resumen

Panther es un proyecto de investigación centrado en la cuantización de modelos de lenguaje para ejecución en hardware de bajos recursos, concretamente la Raspberry Pi 5. No se trata de un modelo de lenguaje nuevo con pesos propios, sino de un método de compresión que genera ficheros GGUF optimizados para un presupuesto de memoria RAM determinado. El repositorio `therachitkumar/panther-status` actúa como panel de seguimiento en vivo de los "concursos" que enfrentan la cuantización de Panther contra los presets nativos de llama.cpp sobre el mismo presupuesto de memoria.

Cada concurso toma un modelo base (Qwen2.5 de 1,5B y 7B, InternLM2.5 de 20B, Mistral de 22B y 24B, y variantes de 14B), lo cuantiza con una estrategia propia que asigna un tipo de cuantización distinto a cada matriz y aplica redondeo con compensación de error, búsqueda genética y destilación, y lo compara con el mejor preset de llama.cpp que quepa en el mismo presupuesto. El veredicto se emite sobre preguntas reservadas de GSM8K con intervalos de confianza del 95 %.

La relevancia del proyecto es práctica: demuestra que es posible obtener ganancias medibles de precisión (hasta +9,05 puntos en el caso de 1,5B a 1 GiB) manteniendo el modelo dentro de presupuestos de RAM muy ajustados en un dispositivo de un solo placa. El repositorio de estado no contiene pesos de modelo descargables ni una model card convencional; es un registro de resultados experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (proyecto de cuantizacion; los modelos base son transformers densos: Qwen2.5, InternLM2.5, Mistral) |
| Parametros totales | No disponible (depende del modelo base: 1,5B, 7B, 14B, 20B, 22B, 24B) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Propietaria: un tipo por matriz, de IQ1_S a Q8_0 (14 tipos), con redondeo compensado en error, busqueda genetica y destilacion de escalas de bloque y normas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo desde cero. El pipeline descrito en la model card consta de siete etapas: almacenamiento del original en 16 bits junto con su matriz de importancia sobre texto de calibración y el modelo completo en cada uno de 14 tipos de cuantización; estimación barata del daño por matriz y tipo; generación de referencias (el original responde GSM8K y se registran sus probabilidades de siguiente palabra y qué preguntas acierta); construcción de los presets de llama.cpp cercanos al presupuesto como competidor; búsqueda genética sobre genomas que asignan un tipo a cada matriz dentro del presupuesto de RAM, puntuados por "flips" más diez veces el "drift" respecto a las respuestas del original, con mutación, cruce y propuestas del solver, parando en meseta entre 30 y 70 iteraciones; destilación de los tres mejores candidatos entrenando escalas de bloque y normas para imitar al original, con una guarda que exige no ser menos preciso que el preset; y empaquetado del fichero ganador para la Raspberry Pi, que reporta su RAM real y velocidad.

La innovación técnica reside en la granularidad de la asignación de tipos por matriz (frente a presets uniformes de llama.cpp), el uso de la matriz de importancia y del redondeo con compensación de error, y la optimización mediante búsqueda genética guiada por una métrica compuesta de flips y drift medida sobre las respuestas del modelo original. La destilación final ajusta únicamente escalas de bloque y normas, no los pesos completos.

## Capacidades

- Generación de texto y razonamiento aritmético heredados del modelo base, evaluados sobre GSM8K.
- Cuantización extrema viable: produce ficheros funcionales en presupuestos desde 1 GiB (modelos de 1,5B) hasta 7 GiB (modelos de 14B a 24B).
- Asignación heterogénea de tipos de cuantización por matriz, con 14 tipos disponibles (IQ1_S a Q8_0).
- Búsqueda genética automatizada con criterio de parada por meseta.
- Destilación de escalas de bloque y normas para reducir la divergencia respecto al original.
- Medición de calidad mediante flips (cambio de acierto/fallo) y drift (divergencia en probabilidades de siguiente palabra).
- Validación estadística con intervalos de confianza del 95 % sobre conjuntos de selección y de test reservados.
- Despliegue en Raspberry Pi 5 con medición de RAM pico real y velocidad de decodificación y prefill.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue de LLM en Raspberry Pi 5 con RAM limitada: el proyecto genera ficheros GGUF que caben en presupuestos de 1 a 7 GiB y reporta RAM pico real medida (por ejemplo, 0,706 GiB para Qwen2.5-1.5B a 1 GiB, o 4,680 GiB para Qwen2.5-14B a 5 GiB), lo que permite planificar el despliegue con margen.
- Inferencia en el borde sin GPU: con velocidades de decodificación de 9,89 t/s para 1,5B y de 0,67 a 1,11 t/s para modelos de 14B a 24B, es adecuado para tareas por lotes o asistentes de baja concurrencia en dispositivos de un solo placa.
- Evaluación comparativa de estrategias de cuantización: el pipeline documenta cómo enfrentar una cuantización propia contra los presets de llama.cpp con veredicto estadístico, útil para equipos que quieran replicar la metodología.
- Investigación sobre compresión de modelos: la combinación de matriz de importancia, redondeo compensado, búsqueda genética y destilación de escalas sirve como referencia metodológica para trabajos de cuantización extrema (por debajo de 3 bits por peso).
- Selección de modelo base para presupuesto fijo: la tabla de veredictos permite decidir qué familia y tamaño ofrece mejor relación precisión/RAM; por ejemplo, 22B a 5 GiB logra +5,21 puntos frente a IQ1_S, mientras que 20B a 5 GiB empata.
- Monitorización de experimentos largos: el panel se actualiza cada 30 segundos y registra eventos con marca temporal, útil como plantilla para publicar el progreso de entrenamientos o búsquedas de larga duración.
- Reproducción de resultados en hardware real: los bundles empaquetados se descargan en la Pi, que publica su RAM y velocidad reales, cerrando el ciclo entre predicción y medición.

## Benchmarks y rendimiento

Los resultados publicados corresponden a precisión sobre GSM8K (preguntas reservadas) frente al preset de llama.cpp que cabe en el mismo presupuesto. La columna "flips" indica el porcentaje de preguntas cuyo acierto cambia respecto al original.

| Concurso | Veredicto | Diferencia (puntos) [IC 95 %] | Flips ours / preset |
|---|---|---|---|
| 1.5B @ 1 GiB | WIN | +9,05 [+7,59, +10,51] | 19,84 / 28,94 |
| 7B @ 3 GiB | WIN | +2,25 [+0,78, +3,68] | 17,57 / 19,79 |
| 7B @ 5 GiB | WIN | +1,54 [+0,27, +2,80] | 11,02 / 8,01 |
| 14B @ 5 GiB | WIN | +5,97 [+4,42, +7,51] | 17,32 / 22,25 |
| 20B @ 5 GiB | TIE | +0,46 [-0,42, +1,34] | 30,55 / 30,76 |
| 22B @ 5 GiB | WIN | +5,21 [+3,55, +6,89] | 26,25 / 30,85 |
| 14B @ 7 GiB | TIE | +0,35 [-0,81, +1,51] | 10,03 / 9,66 |
| 20B @ 7 GiB | TIE | +0,89 [-0,03, +1,86] | 11,51 / 12,17 |
| 24B @ 7 GiB | TIE | +0,71 [-0,79, +2,22] | 15,05 / 18,19 |
| 22B @ 7 GiB | TIE | +1,35 [-0,16, +2,85] | 15,74 / 16,83 |

Precisión absoluta en los tests reservados reportados: 7B a 5 GiB, 71,35 frente a 69,81 del preset (original 70,42); 7B a 3 GiB, 66,95 frente a 64,69 (original 70,42); 22B a 5 GiB, 57,19 frente a 51,98 (original 74,48). El concurso 32B @ 7 GiB fue descartado según el README del proyecto.

Mediciones reales en Raspberry Pi 5 (4 hilos, configuración 256/64):

| Bundle | Decodificacion (t/s) | Prefill (t/s) | RAM pico (GiB) | RAM predicha (GiB) |
|---|---|---|---|---|
| qwen2.5-1.5b-instruct-b1-v2 | 9,89 | 14,37 | 0,706 | 1,004 |
| qwen2.5-14b-instruct-b5-v2 | 1,11 | 1,58 | 4,680 | 4,951 |
| qwen2.5-14b-instruct-b7-v2 | 0,94 | 1,25 | 6,760 | 7,031 |
| internlm2.5-20b-chat-b5-v2 | 0,86 | 1,13 | 4,735 | 5,024 |
| internlm2.5-20b-chat-b7-v2 | 0,78 | 1,06 | 6,656 | 6,946 |
| mistral-22b-instruct-b5-v2 | 0,72 | 0,94 | 4,727 | 5,024 |
| mistral-22b-instruct-b7-v2 | 0,67 | 0,90 | 6,632 | 6,931 |
| mistral-24b-instruct-b7-v2 | 0,74 | 0,98 | 6,715 | 6,931 |

## Requisitos de hardware

- Hardware objetivo: Raspberry Pi 5, con 4 hilos de ejecución y configuración de 256/64 en las pruebas publicadas.
- RAM: los bundles están diseñados para presupuestos de 1, 3, 5 y 7 GiB. La RAM pico real medida queda por debajo de la predicha en todos los casos (por ejemplo, 4,680 GiB reales frente a 4,951 predichos en 14B a 5 GiB).
- GPU: no se documenta uso de GPU; el proyecto está orientado a CPU en dispositivos de un solo placa. No hay datos de VRAM para A100, H100 o RTX 4090.
- Cabe en hardware de consumo por definición, pero con expectativas de rendimiento muy bajas: decodificación de 0,67 a 1,11 t/s para modelos de 14B a 24B y de 9,89 t/s para 1,5B.
- Despliegue: formato GGUF, compatible con llama.cpp y presumiblemente con Ollama y otras herramientas que consuman GGUF; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: prefill de 0,90 a 1,58 t/s en modelos grandes y 14,37 t/s en 1,5B. Se observan episodios de throttling térmico (`throttled=0xe0000`) en varias ejecuciones.

## Comparativa con modelos similares

La comparación relevante no es con otros modelos, sino con los presets de cuantización de llama.cpp sobre los mismos modelos base y presupuesto de RAM.

| Alternativa | Presupuesto | Diferencia frente a Panther | Resultado |
|---|---|---|---|
| llama.cpp IQ2_S | 1,5B @ 1 GiB | Panther +9,05 puntos | Panther gana |
| llama.cpp IQ2_S | 7B @ 3 GiB | Panther +2,25 puntos | Panther gana |
| llama.cpp Q4_K_S | 7B @ 5 GiB | Panther +1,54 puntos | Panther gana |
| llama.cpp IQ2_XXS | 14B @ 5 GiB | Panther +5,97 puntos | Panther gana |
| llama.cpp IQ1_S | 22B @ 5 GiB | Panther +5,21 puntos | Panther gana |
| llama.cpp IQ3_S | 14B @ 7 GiB | Diferencia +0,35 puntos | Empate |
| llama.cpp IQ2_S | 20B @ 7 GiB | Diferencia +0,89 puntos | Empate |
| llama.cpp IQ2_XXS | 24B @ 7 GiB | Diferencia +0,71 puntos | Empate |

No se dispone de comparación con otros métodos de cuantización (AWQ, GPTQ, bitsandbytes) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un panel de estado, no un modelo publicable: no incluye pesos descargables ni una model card con especificaciones de uso.
- No se especifica licencia, lo que impide determinar si el uso comercial es posible. Los modelos base subyacentes (Qwen2.5, InternLM2.5, Mistral) tienen licencias propias que habría que respetar por separado.
- La evaluación se limita a GSM8K; no hay datos de MMLU, HumanEval ni otras tareas, por lo que la generalización de las ganancias a otros dominios no está demostrada.
- Los empates en varios concursos (14B, 20B, 22B y 24B a 7 GiB; 20B a 5 GiB) indican que la ventaja no es universal y depende del modelo base y del presupuesto.
- El drift respecto al original es considerable en presupuestos muy ajustados: 22B a 5 GiB obtiene 57,19 frente a 74,48 del original, una pérdida de más de 17 puntos pese a ganar al preset.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al operar con cuantizaciones por debajo de 3 bits por peso, es esperable degradación adicional en tareas distintas de la aritmética evaluada.
- Rendimiento en Raspberry Pi 5 muy bajo para modelos grandes (menos de 1,2 t/s de decodificación), con throttling térmico observado en varias ejecuciones.
- El panel se actualiza cada 30 segundos y refleja un estado en curso; los resultados pueden cambiar y algunos experimentos aparecen como fallidos o descartados (por ejemplo, QAT de 14B a 7 GiB y el concurso 32B @ 7 GiB).
- No hay información sobre longitud de contexto soportada ni sobre idiomas más allá de los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/therachitkumar/panther-status
- Repositorio del proyecto en GitHub: https://github.com/RachitKumar205/panther
- Sección "How it works" del proyecto: https://github.com/RachitKumar205/panther#how-it-works
