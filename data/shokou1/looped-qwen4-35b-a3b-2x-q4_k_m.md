# Shokou1/LOOPED-Qwen4-35B-A3B-2X-Q4_K_M

## Resumen

LOOPED Qwen4-35B-A3B 2× Q4_K_M es una modificación de inferencia, no un modelo entrenado desde cero, construida sobre el modelo base Qwen/Qwen4-35B-A3B. El autor, Shokou1, publica un parche de runtime para llama.cpp que hace que el bloque de cuatro capas intermedias (índices 20 a 23, numeración desde cero) se ejecute dos veces en total, reutilizando los mismos pesos originales y manteniendo cachés de atención y estados recurrentes independientes por pasada. El resultado es un grafo que ejecuta 44 pasos de capa sobre 40 capas de parámetros almacenadas.

La propuesta se inscribe en la línea de investigación de "looped transformers" o recurrent-depth, inspirada en el informe de GLM-5.4 de Z.ai, que describe la repetición de 28 capas intermedias con entrenamiento continuado y compuertas de escritura aprendidas por token. La diferencia clave es que aquí no hay entrenamiento adicional: el bucle se aplica en tiempo de inferencia sobre pesos congelados, y el objetivo declarado es mejorar la eficiencia de tokens (menos tokens de salida para el mismo resultado) más que la precisión bruta.

El paquete se distribuye como GGUF cuantizado en Q4_K_M con un tamaño de repositorio de 37,3 GB y 55.518.065.792 parámetros totales según los safetensors del modelo base. Está pensado para inferencia local en configuraciones de 24 GB de VRAM y se etiqueta como investigación. La evidencia publicada por el propio autor es mixta: una mejora del 3,7% en tokens de salida en una tarea de reparación de código, pero un descenso de precisión en GPQA Diamond con el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), atención QSA y capas Gated DeltaNet; modificado con bucle de profundidad recurrente sobre las capas 20-23 |
| Parametros totales | 55.518.065.792 (modelo base, safetensors); el paquete GGUF Q4_K_M ocupa 37,3 GB |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, lo que sugiere aproximadamente 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); existen variantes Q3 en el mismo proyecto (2× Q3 y 3× Q3) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye cabecera MTP auxiliar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención QSA (con caché de claves/valores e índice propios) y capas Gated DeltaNet con estado recurrente y de convolución. Sobre esta arquitectura, el parche del autor introduce un bucle de profundidad: las capas 20 a 23 se ejecutan dos veces en total, compartiendo los pesos originales pero con cachés de atención y estados recurrentes separados para cada pasada. El grafo resultante ejecuta 44 pasos de capa manteniendo almacenadas las 40 capas de parámetros originales. El paquete incluye además una cabecera MTP (multi-token prediction) para decodificación especulativa, aunque la prueba de humo inicial la desactivó.

No hay entrenamiento adicional ni ajuste fino en esta variante: los pesos son los del Qwen4-35B-A3B original, cuantizados a Q4_K_M, y la modificación es puramente de runtime mediante un parche a llama.cpp. El autor cita como referencia el informe de GLM-5.4, que repite 28 capas intermedias con entrenamiento continuado y aprende una compuerta de escritura independiente por token y pasada para evitar la amplificación de normas de activación; el parche de Shokou1 aplica un bucle de pesos compartidos sin esa compuerta aprendida, lo que constituye una diferencia técnica relevante. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables, incluido el nivel `xhigh` con presupuestos de hasta 16.384 o 32.768 tokens de salida.
- Generación de código: el autor documenta un caso de reparación de código con seis pruebas superadas en ambas configuraciones (una y varias pasadas).
- Generación de SVG: el repositorio incluye un ejemplo de ilustración vectorial de 800 × 600 generada por el modelo.
- Soporte de decodificación especulativa mediante cabecera MTP incluida en el paquete, aunque desactivada en las pruebas publicadas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Capacidad de visión a nivel de arquitectura del modelo base, pero no operativa en este paquete (ver limitaciones).
- No se documenta soporte explícito de tool calling ni de uso como agente autónomo en la información disponible.

## Casos de uso

- Investigación sobre eficiencia de tokens: comparar el número de tokens de salida generados por la variante con bucle frente al modelo de una sola pasada en tareas de código o razonamiento, usando las trazas de prueba incluidas en el repositorio como punto de partida.
- Reparación de código asistida en local: el caso documentado de seis pruebas superadas con un 3,7% menos de tokens de salida sugiere su uso en pipelines de corrección de errores donde el coste por token importa, aunque conviene validar la tasa de acierto en el dominio propio.
- Experimentación con decodificación especulativa: la cabecera MTP incluida permite probar configuraciones de speculative decoding en llama.cpp sobre un modelo MoE cuantizado.
- Evaluación de técnicas de profundidad recurrente: el parche sirve como banco de pruebas para estudiar el efecto del bucle en modelos MoE sin reentrenar, comparando con las variantes 3× del mismo autor.
- Generación de gráficos vectoriales: el ejemplo del pelícano en bicicleta indica utilidad para producir SVG directamente, aprovechable en prototipado de ilustraciones técnicas.
- Despliegue local en estaciones de trabajo con 24 GB de VRAM: el etiquetado `24gb-vram` y el formato GGUF Q4_K_M apuntan a inferencia en una sola GPU de gama alta de consumo.
- Estudio de calibración y razonamiento: los datos de GPQA Diamond con y sin modo de pensamiento permiten analizar cómo interactúa el bucle con el esfuerzo de razonamiento.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los siguientes, y deben interpretarse con cautela porque las condiciones de decodificación difieren entre configuraciones.

| Prueba | Configuración | Resultado |
|---|---|---|
| GPQA Diamond (198 preguntas, sin pensamiento, temperatura 0, máximo 3 tokens, opciones en orden original) | Una pasada Q4 | 81/198 |
| GPQA Diamond (misma prueba) | Doble pasada a intensidad completa Q4 | 65/198 |
| GPQA Diamond (misma prueba) | Doble pasada a media intensidad Q4 | 73/198 |
| GPQA Diamond (12 preguntas seleccionadas, sin pensamiento) | Una pasada Q4 | 5/12 |
| GPQA Diamond (12 preguntas seleccionadas, sin pensamiento) | Doble pasada a media intensidad Q4 | 8/12 |
| GPQA Diamond (12 preguntas, `xhigh`, 16.384 tokens) | Una pasada Q4 | 8/12 |
| GPQA Diamond (12 preguntas, `xhigh`, 16.384 tokens) | Doble pasada a media intensidad Q4 | 9/12 |
| GPQA Diamond (12 preguntas, con recuento a 32.768 tokens en 3 casos limitados) | Una pasada Q4 | 11/12 |
| GPQA Diamond (12 preguntas, mismo recuento) | Doble pasada a media intensidad Q4 | 10/12 |
| Reparación de código (6 pruebas) | Una pasada frente a 3× Q4 | 6/6 en ambas; 8.557 frente a 8.888 tokens de salida (−3,7%) |

En la prueba completa de 198 preguntas, el análisis pareado del autor indica 19 preguntas que pasan de incorrectas a correctas y 35 que hacen lo contrario, con un valor p de McNemar bilateral sin corregir de 0,040 en dirección de pérdida de precisión. El autor señala que la comparación de 198 preguntas con pensamiento `xhigh` a intensidad completa sigue sin medirse.

## Requisitos de hardware

- VRAM estimada: el paquete está etiquetado para 24 GB de VRAM; el repositorio ocupa 37,3 GB, por lo que se requiere espacio en disco suficiente además de la memoria de GPU para cargar los pesos cuantizados.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el etiquetado de 24 GB encaja en tarjetas de gama alta de consumo como la RTX 4090 y en GPUs profesionales de 24 GB o más (A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, según la etiqueta `24gb-vram`, en tarjetas con 24 GB.
- Opciones de despliegue: llama.cpp con el parche de runtime incluido y el script `serve.py 2x-q4`; el paquete incluye lanzadores y comandos de construcción propios. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El bucle añade 4 pasos de capa al grafo (44 frente a 40), lo que implica un coste de cómputo adicional no cuantificado en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOOPED Qwen4-35B-A3B 2× Q4_K_M | 55.518.065.792 (base); Q4_K_M de 37,3 GB | No disponible | MoE con bucle de profundidad en runtime | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | No disponible | MoE híbrido QSA + Gated DeltaNet, una pasada | Apache 2.0 | Pesos originales en Hugging Face |
| LOOPED Qwen4-35B-A3B 3× Q4 (mismo autor) | Igual base; tres pasadas | No disponible | Bucle de profundidad triple | Apache 2.0 | GGUF en Hugging Face |
| GLM-5.4 (referencia citada) | No disponible | No disponible | Repetición de 28 capas intermedias con entrenamiento y compuertas de escritura | No disponible | No disponible |

La comparación con GLM-5.4 es solo conceptual: el informe de Z.ai describe un enfoque entrenado con compuertas por token, mientras que este paquete aplica el bucle sin entrenamiento ni compuertas. No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la información proporcionada para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- La evidencia publicada por el autor muestra una pérdida de precisión en GPQA Diamond sin modo de pensamiento (65/198 frente a 81/198), con un valor p sin corregir de 0,040; el bucle no mejora de forma uniforme el razonamiento.
- El beneficio de eficiencia de tokens documentado es pequeño (3,7%) y proviene de un único ejemplo de reparación de código, no de una evaluación sistemática.
- La comparación completa de 198 preguntas con pensamiento `xhigh` a intensidad completa no se ha medido, según el propio autor.
- El paquete no incluye el proyector de visión (`mmproj`); la etiqueta `image-text-to-text` describe la arquitectura del modelo base, no una capacidad operativa de este repositorio. La inferencia con imágenes no se ha probado en esta variante.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está documentado.
- No se especifican la longitud de contexto ni los parámetros activos del MoE en la información disponible.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Al ser un parche de runtime sobre pesos congelados sin compuertas de escritura aprendidas, existe riesgo de amplificación de normas de activación entre pasadas, problema que el informe de GLM-5.4 aborda explícitamente y que este paquete no documenta haber resuelto.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta variante; heredados del modelo base Qwen4-35B-A3B, sobre el que no se aportan datos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una modificación de investigación sin evaluación independiente, no se recomienda su uso en producción sin validación propia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-2X-Q4_K_M
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector de visión del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Referencia arXiv citada en las etiquetas: arxiv:2611.05724
