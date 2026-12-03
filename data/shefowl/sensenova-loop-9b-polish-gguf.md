# shefowl/SenseNova-Loop-9B-Polish-GGUF

## Resumen

SenseNova-Loop-9B-Polish-GGUF es una adaptación al polaco del modelo base SenseNova-Loop-9B, publicada por el usuario shefowl en Hugging Face. Se trata de un ajuste fino mediante un adaptador LoRA de rango 32 que se ha fusionado en los pesos finales y se distribuye en formato GGUF, cuantizado para su uso con llama.cpp. El objetivo declarado es corregir la calidad del polaco generado por el modelo base, cuyas respuestas en ese idioma adolecían de errores de casos gramaticales, concordancia de género, calcos del inglés y aparición ocasional de caracteres cirílicos.

El modelo conserva la arquitectura del base, un transformer con mecanismo de bucles (looped transformer) de aproximadamente 8.960 millones de parámetros, y mantiene sus capacidades de razonamiento mientras mejora sustancialmente la fluidez y corrección en polaco. Según la model card, el ajuste reduce entre un 20 % y un 66 % los errores lingüísticos por cada 100 palabras, dependiendo del juez automático empleado, y acerca el polaco a la calidad que el modelo base ya mostraba en alemán o francés.

La relevancia de esta ficha radica en dos factores: por un lado, es un ejemplo práctico de adaptación lingüística de bajo coste mediante LoRA sobre un modelo de razonamiento; por otro, su distribución en GGUF con calibración imatrix facilita el despliegue en hardware de consumo. No obstante, existe una advertencia importante: llama.cpp todavía no soporta de forma nativa esta arquitectura, por lo que es necesario compilar una pull request específica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) |
| Parámetros totales | 8.956.949.376 (aproximadamente 9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (con imatrix para Q6_K, Q5_K_M y Q4_K_M) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con bucles, en la que ciertas capas se reutilizan iterativamente para incrementar la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. Sobre esta base, el autor aplicó un ajuste fino supervisado mediante un adaptador LoRA de rango 32, entrenado específicamente con datos en polaco. El adaptador se fusionó posteriormente en los pesos del modelo, generando los archivos finales. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacable del proceso de cuantización es el uso de una matriz de importancia (imatrix) calculada sobre prompts en polaco con respuestas —ninguna de ellas perteneciente al conjunto de evaluación— y sobre las propias trazas de razonamiento del modelo. Esto permite que las cuantizaciones de baja precisión (Q6_K, Q5_K_M y Q4_K_M) preserven tanto la calidad del polaco como la capacidad de razonamiento. La divergencia KL respecto al modelo BF16 fusionado se midió sobre texto polaco no utilizado en entrenamiento ni calibración, con ventanas de 512 tokens: Q8_0 presenta una KLD de 0,0010, Q6_K de 0,0027, Q5_K_M de 0,0054 y Q4_K_M de 0,0169. El porcentaje de coincidencia en el token superior es del 99,0 %, 98,3 %, 97,8 % y 95,8 % respectivamente.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con especial énfasis en la corrección gramatical y la naturalidad en polaco.
- Razonamiento multi-paso, heredado del modelo base, incluyendo trazas de razonamiento internas.
- Redacción formal e informal: correos electrónicos, explicaciones, reescritura de estilo, corrección de pruebas, preguntas gramaticales, escritura creativa, instrucciones, opiniones, hechos y marketing.
- Traducción entre inglés y polaco en ambas direcciones.
- Capacidad de visión potencial: la torre de visión no fue entrenada durante el ajuste, pero según el autor el archivo oficial `mmproj-SenseNova-Loop-9B-F16.gguf` debería funcionar con estos pesos, aunque no lo ha verificado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modelo base está orientado al razonamiento.
- Capacidades multilingües limitadas a polaco e inglés; el ajuste no degrada significativamente el alemán ni el francés del modelo base, pero estos idiomas no están declarados oficialmente.

## Casos de uso

- Atención al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con un tono natural y gramaticalmente correcto, adecuado para sectores como banca, telecomunicaciones o comercio electrónico donde la calidad del polaco es crítica.
- Generación de correos electrónicos profesionales: gracias a su capacidad para redactar correos formales e informales con casos y concordancia correctos, puede integrarse en asistentes de productividad para empresas que operan en Polonia.
- Corrección y reescritura de textos: el modelo puede emplearse como herramienta de proofreading y mejora de estilo en polaco, detectando errores de caso, calcos y construcciones antinaturales.
- Traducción inglés-polaco en entornos controlados: aunque no es un modelo de traducción especializado, su rendimiento en tareas de traducción EN→PL y PL→EN lo hace útil para borradores y contenido de baja criticidad.
- Generación de contenido de marketing en polaco: la model card incluye tareas de marketing entre las categorías evaluadas, lo que sugiere su idoneidad para redactar textos publicitarios y descripciones de producto con fluidez nativa.
- Asistente educativo para gramática polaca: puede responder preguntas gramaticales y explicar reglas, útil en plataformas de aprendizaje de idiomas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en tarjetas gráficas de 6-8 GB de VRAM, lo que facilita prototipado y aplicaciones locales de escritorio.

## Benchmarks y rendimiento

La model card presenta una evaluación sobre 102 tareas en polaco, divididas en 13 categorías, con dos jueces automáticos (Mistral Medium y Claude Haiku 5.5). Se miden errores por cada 100 palabras (menor es mejor) y fluidez y completitud de tarea en escala de 1 a 5 (mayor es mejor). Todas las ejecuciones usan Q8_0 y decodificación greedy (temperatura 0).

| Modelo | Errores / 100 palabras (Medium / Haiku) | Fluidez (Medium / Haiku) | Tarea (Medium / Haiku) |
|---|---|---|---|
| SenseNova-Loop-9B (base) | 5,33 / 4,68 | 3,20 / 3,05 | 3,70 / 3,73 |
| Este modelo | 4,13 / 1,68 | 3,82 / 4,06 | 3,97 / 3,96 |
| Bielik-11B-v3.2-Instruct (teacher) | 2,95 / 0,64 | 4,35 / 4,71 | 4,65 / 4,48 |

Comparación pareada contra el modelo base en las mismas 102 tareas, con intervalos de confianza bootstrap del 95 %:

| Métrica | Medium | Haiku |
|---|---|---|
| Errores / 100 palabras | −1,20 [−2,08…−0,28] | −3,00 [−3,68…−2,30] |
| Fluidez | +0,63 [+0,39…+0,86] | +1,01 [+0,78…+1,23] |
| Tarea | +0,27 [−0,04…+0,58] | +0,24 [−0,03…+0,49] |

Comparación de errores por idioma (Medium / Haiku):

| Modelo | Inglés | Alemán | Francés | Polaco |
|---|---|---|---|---|
| SenseNova-Loop-9B (base) | 2,25 / 0,46 | 4,27 / 2,59 | 3,49 / 1,86 | 5,33 / 4,68 |
| Este modelo | 1,76 / 0,50 | 4,19 / 1,82 | 2,93 / 1,66 | 4,13 / 1,68 |
| DeepSeek V4.1 Flash | 1,77 / 0,31 | 2,71 / 0,46 | 2,44 / 0,38 | 3,22 / 0,61 |

Fluidez por idioma (Medium / Haiku):

| Modelo | Inglés | Alemán | Francés | Polaco |
|---|---|---|---|---|
| SenseNova-Loop-9B (base) | 4,37 / 4,68 | 3,14 / 3,54 | 3,62 / 3,90 | 3,20 / 3,05 |
| Este modelo | 4,32 / 4,65 | 3,39 / 3,90 | 3,82 / 4,16 | 3,82 / 4,06 |
| DeepSeek V4.1 Flash | 4,60 / 4,79 | 4,30 / 4,79 | 4,34 / 4,76 | 4,40 / 4,63 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q8_0: 8,9 GiB, recomendado para tarjetas de 12 GB.
  - Q6_K: 6,9 GiB, recomendado para tarjetas de 8-10 GB.
  - Q5_K_M: 6,1 GiB, recomendado para tarjetas de 8 GB.
  - Q4_K_M: 5,3 GiB, recomendado para tarjetas de 6-8 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, RTX 3080, A100, H100. Para las cuantizaciones más bajas, tarjetas de gama media como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB son suficientes.
- Cabe en GPU de consumo: sí, desde Q4_K_M en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp compilado desde la pull request ggml-org/llama.cpp#32588. Herramientas basadas en llama.cpp estándar (Ollama, LM Studio) no cargan estos archivos hasta que dicha PR se fusione. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SenseNova-Loop-9B-Polish-GGUF | ~9B | No disponible | pl, en | Apache 2.0 | GGUF | Ajuste LoRA fusionado, requiere PR de llama.cpp |
| SenseNova-Loop-9B (base) | ~9B | No disponible | en (principal), de, fr, pl débil | Apache 2.0 | Safetensors, GGUF | Modelo base sin ajuste al polaco |
| Bielik-11B-v3.2-Instruct | ~11B | No disponible | pl, en | No disponible | No disponible | Modelo polaco de referencia, usado como teacher en la evaluación |
| DeepSeek V4.1 Flash | No disponible | No disponible | Multilingüe | No disponible | API | Usado como referencia de dificultad en la evaluación, no es un modelo local |

## Limitaciones y advertencias

- El soporte de llama.cpp para la arquitectura SenseNova-Loop no está fusionado; es necesario compilar desde la pull request ggml-org/llama.cpp#32588. Ollama y LM Studio no funcionan con estos archivos de forma estándar.
- El modelo está ajustado principalmente para polaco e inglés; su rendimiento en otros idiomas no está garantizado, aunque el ajuste no degrada gravemente el alemán ni el francés.
- La torre de visión no fue entrenada durante el ajuste; el uso de `mmproj-SenseNova-Loop-9B-F16.gguf` es teóricamente posible pero no verificado por el autor.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Las respuestas del modelo se acortaron tras el ajuste (mediana de 62 palabras frente a 120-140 del base en otros idiomas), lo que puede afectar a tareas que requieran respuestas extensas.
- La evaluación se realizó únicamente con Q8_0 y decodificación greedy; el rendimiento con otras cuantizaciones o configuraciones de muestreo puede variar.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que limita la comparación objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/SenseNova-Loop-9B-Polish-GGUF
- Adaptador LoRA: https://huggingface.co/shefowl/SenseNova-Loop-9B-Polish-LoRA
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- GGUF oficial del modelo base (incluye mmproj): https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32588
