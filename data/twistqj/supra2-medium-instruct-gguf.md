# twistqj/Supra2-Medium-Instruct-GGUF

## Resumen

Supra2-Medium-Instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo SupraLabs/Supra2-Medium-Instruct, publicado por el usuario twistqj. El modelo base es un modelo instructivo extremadamente pequeno, con 25.383.296 parametros totales (aproximadamente 25 millones), orientado a conversacion y generacion de texto en ingles. El repositorio no contiene pesos nuevos: su valor anadido es la conversion a formato GGUF para su uso con llama.cpp y derivados, junto con una evaluacion empirica de la degradacion por cuantizacion.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de escala "tiny" que puede ejecutarse en hardware muy modesto. Por otro, incluye una comparativa de cuantizaciones (F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q2_K, Q2_0) con metricas de perplejidad y de exactitud en hellaswag, que resulta util como referencia metodologica sobre hasta que punto se puede comprimir un modelo de este tamano sin destruirlo.

El modelo base esta etiquetado con el tag "qwen3", lo que sugiere una arquitectura derivada de la familia Qwen3, aunque no se dispone de detalles tecnicos confirmados sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag "qwen3" sugiere una base derivada de Qwen3, sin confirmar) |
| Parametros totales | 25.383.296 (aproximadamente 25,4 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q4_0, Q2_K, Q2_0 (segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales del modelo base en formato no especificado |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SupraLabs/Supra2-Medium-Instruct. El tag "qwen3" presente en el repositorio apunta a una posible derivacion de la familia Qwen3, pero no se confirma ni el tipo de atencion, ni el esquema de normalizacion, ni si emplea componentes tipo MoE o densos. Con 25 millones de parametros, se trata de un modelo de escala muy reducida, propio de experimentos de destilacion o de modelos de juguete para pruebas de pipeline.

Tampoco hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El repositorio de cuantizaciones no aporta informacion sobre el entrenamiento; unicamente documenta el proceso de cuantizacion y su impacto medido en calidad.

La innovacion tecnica documentada en este repositorio es la evaluacion sistematica de cuantizaciones: se comparan siete variantes con `llama-perplexity` sobre el conjunto wikitest-2 y con exactitud normalizada en 10.000 tareas de hellaswag del split de validacion. Este tipo de evaluacion es poco habitual en repositorios de quants y permite decidir con datos que nivel de compresion es aceptable.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a formato instruct/chat.
- Respuesta a instrucciones y turnos de conversacion (etiquetas chat e instruct en el repositorio).
- Generacion de texto basica; por el tamano del modelo, la coherencia es limitada y decrece rapidamente con la longitud de la salida.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.

## Casos de uso

- Pruebas de pipeline de cuantizacion: el repositorio sirve como banco de pruebas para validar flujos de conversion a GGUF y medir degradacion con `llama-perplexity`. Su tamano reducido permite iterar en minutos sobre hardware de gama baja.
- Despliegue en dispositivos embebidos o CPU: con 25 millones de parametros, el modelo cabe holgadamente en memoria y puede ejecutarse en Raspberry Pi o telefonos moviles mediante llama.cpp, para demos de generacion de texto offline.
- Educacion y docencia: util para explicar el efecto de la cuantizacion en la calidad de un modelo, comparando las curvas de perplejidad entre F16, Q4_K_M y Q2_K publicadas en la model card.
- Generacion de texto corto y plantillas: tareas de autocompletado o respuestas de una o dos frases en ingles donde no se requiera alta fidelidad factual.
- Prototipado rapido de interfaces de chat: permite montar un endpoint conversacional de bajo coste para validar la integracion de UI y backend antes de sustituir el modelo por uno mayor.
- Benchmarking comparativo de herramientas: sirve para contrastar el comportamiento de llama.cpp, Ollama u otros runners en un modelo de referencia minusculo, aislando el efecto del runtime del de la calidad del modelo.
- Filtrado de descarte: por su baja calidad, puede usarse como generador de negativos o de ejemplos de baja calidad en tareas de curacion de datos.

## Benchmarks y rendimiento

Los unicos datos publicados son los del repositorio de cuantizaciones, medidos con `llama-perplexity` sobre 10.000 tareas de hellaswag (validacion) y sobre wikitest-2.

Exactitud normalizada en hellaswag (umbral de azar: 25%):

| Cuantizacion | acc_norm | IC 95% inferior | IC 95% superior |
|---|---|---|---|
| F16 | 28,33 | 27,46 | 29,22 |
| Q4_K_M | 28,23 | 27,36 | 29,12 |
| Q2_K | 28,45 | 27,57 | 29,34 |
| Q2_0 | 25,51 | 24,67 | 26,37 |

Perplejidad en wikitest-2:

| Cuantizacion | PPL | Margen |
|---|---|---|
| F16 | 38,08 | 0,30 |
| Q8_0 | 38,07 | 0,30 |
| Q6_K | 38,19 | 0,30 |
| Q4_K_M | 40,27 | 0,31 |
| Q4_0 | 42,23 | 0,33 |
| Q2_K | 69,64 | 0,54 |
| Q2_0 | 164.469,27 | 1.230,42 |

Interpretacion: Q8_0 y Q6_K son practicamente indistinguibles de F16 en perplejidad; Q4_K_M pierde unas 2,2 unidades de PPL pero mantiene la exactitud en hellaswag dentro del ruido; Q2_K degrada fuertemente la perplejidad (69,6) aunque conserva la exactitud en hellaswag; Q2_0 esta degenerado (PPL de 164.469 y exactitud compatible con el azar). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. En F16, 25,4 M de parametros equivalen a unos 51 MB de pesos; Q4_K_M ronda los 15-20 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria, incluidas GTX 1050, GTX 1650, RTX 3050 o superiores. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos diez anos, y tambien en iGPU y en dispositivos moviles.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints (tag "endpoints_compatible"), y cualquier runtime que soporte GGUF.
- Latencia y throughput: no se publican mediciones. Por el tamano, se espera inferencia en el orden de milisegundos por token en CPU moderna y muy por debajo en GPU, pero no hay datos confirmados.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de la misma categoria en la informacion proporcionada. Como referencia de escala, se puede situar frente a otros modelos "tiny" habituales en el ecosistema GGUF, aunque sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Supra2-Medium-Instruct (este repo) | 25,4 M | No disponible | Apache 2.0 | GGUF |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (segun su model card) | Apache 2.0 | Safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun su model card) | Apache 2.0 | Safetensors, GGUF |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens (segun su model card) | Apache 2.0 | Safetensors, GGUF |

Los datos de los modelos alternativos provienen de sus model cards publicas y no de una evaluacion conjunta; no se ha realizado comparacion directa de rendimiento.

## Limitaciones y advertencias

- Calidad muy limitada: con 25 millones de parametros, la coherencia es baja incluso en F16, y la exactitud en hellaswag (28,3%) apenas supera el azar (25%).
- Q2_0 inutilizable: la model card lo describe como degenerado, con perplejidad de 164.469 y exactitud compatible con el azar. No debe usarse en produccion.
- Q2_K conserva hellaswag pero degrada la perplejidad de 38 a 69,6; su uso implica una perdida sustancial de fluidez.
- Riesgo alto de alucinacion y de incoherencia en respuestas largas; no es adecuado para tareas factuales.
- Solo ingles declarado; no hay soporte multilingue documentado.
- No se documentan sesgos, pero al no conocerse el dataset de entrenamiento no se puede evaluar su sesgo de forma rigurosa.
- Longitud de contexto desconocida; no se debe asumir una ventana amplia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no documenta procedencia de datos ni proceso de alineacion, lo que traslada riesgo de compliance al usuario.
- El repositorio es una cuantizacion de terceros (twistqj), no el modelo oficial; para uso en produccion conviene verificar contra el repositorio original de SupraLabs.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/twistqj/Supra2-Medium-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-Medium-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset hellaswag: https://huggingface.co/datasets/Rowan/hellaswag
