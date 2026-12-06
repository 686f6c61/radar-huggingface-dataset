# XformAI-india/Gemma4-E2B-xrt

## Resumen

Gemma4-E2B-xrt es un paquete de pesos del modelo google/gemma-4-E2B-it-qat-mobile-transformers, reempaquetado por XformAI-india para su propio runtime denominado XRT, con extensión de fichero `.xrt`. No se trata de un modelo nuevo ni de un fine-tuning con datos adicionales: la model card indica explícitamente que los pesos son los del modelo base, bajo su licencia, y que el trabajo del autor consiste en adaptar el formato para su motor de inferencia orientado a dispositivos móviles.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B (tamaño efectivo de 2B parámetros), en versión instruct y con cuantización consciente del entrenamiento (QAT) pensada para despliegue móvil. El checkpoint publicado ya está redondeado por sus creadores, con la mayoría de matrices a 2 o 4 bits y unas pocas a 8 bits, de modo que no existe un empaquetado de 16 bits en este repositorio.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su interés práctico depende por completo de disponer del runtime XRT de XformAI. Las capacidades multimodales (texto, imagen y vídeo) y el modo de razonamiento se documentan únicamente a partir de las pruebas cualitativas que el autor declara haber ejecutado en una aplicación móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base google/gemma-4-E2B-it-qat-mobile-transformers; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere 2B efectivos, sin confirmacion en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Matrices mayoritariamente a 2 o 4 bits y unas pocas a 8 bits en el checkpoint base; el repositorio ofrece variantes q3 (matrices de 4 bits redondeadas a 3), q4 (matrices tal como se publican), q5 y q6 (las pocas matrices de 8 bits reducidas a 5 y 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | `.xrt` (runtime XRT de XformAI); no se publican safetensors ni GGUF en este repositorio |

Tamano del repositorio: 10,8 GB. Tamano por fichero segun la model card: `Gemma4-E2B-q4.xrt` 2740 MB, `Gemma4-E2B-q6.xrt` 2736 MB, `Gemma4-E2B-q5.xrt` 2733 MB, `Gemma4-E2B-q3.xrt` 2640 MB.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada: la model card de este repositorio no describe el tipo de transformer, el numero de capas, la atencion ni la composicion del dataset de entrenamiento. Lo unico documentado es que el checkpoint base es una variante instruct con cuantizacion consciente del entrenamiento (QAT) orientada a movil, y que sus pesos ya vienen redondeados a baja precision por parte de Google, lo que impide generar un empaquetado de 16 bits a partir de este repositorio.

El trabajo tecnico de XformAI-india se limita al reempaquetado al formato `.xrt` y a la generacion de cuatro variantes de precision (q3, q4, q5, q6). La variante q4 conserva las matrices exactamente como se publicaron; q5 y q6 actuan solo sobre el subconjunto de matrices de 8 bits, y q3 vuelve a redondear las matrices de 4 bits a 3 bits. No se documenta ningun proceso de entrenamiento, ajuste fino, RLHF ni DPO adicional por parte del autor del repositorio.

## Capacidades

- Generacion de texto conversacional en formato chat, segun las pruebas declaradas por el autor.
- Procesamiento de imagenes: la variante q4 respondio correctamente a una consulta con una imagen adjunta.
- Procesamiento de video: la variante q4 respondio correctamente a una consulta con un video adjunto.
- Razonamiento: la variante q4 respondio correctamente a una consulta de razonamiento, presumiblemente mediante etiquetas think del modelo base.
- Aritmetica basica: las cuatro variantes resolvieron correctamente la suma "12 plus 30".
- Conocimiento factual simple: las cuatro variantes respondieron correctamente a "Capital of France?".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la variante q3 produjo una palabra extranjera suelta en una respuesta, lo que sugiere cierta mezcla de idiomas en precision muy baja.

## Casos de uso

- Asistente conversacional en aplicacion movil: el modelo esta empaquetado para el runtime XRT y probado en un telefono con SoC Dimensity 1200, con velocidades de lectura de unos 45 tokens por segundo y escritura de 13 a 16 tokens por segundo, adecuadas para interaccion en tiempo real en dispositivo.
- Descripcion y analisis de imagenes en el dispositivo: la variante q4 respondio correctamente a una consulta con imagen, lo que permite escenarios de accesibilidad, etiquetado de fotos o asistencia visual sin enviar datos a la nube.
- Analisis de video en local: al haber respondido correctamente a una consulta con video, encaja en casos de resumen de clips cortos o busqueda de eventos en grabaciones, siempre con las limitaciones de contexto no documentadas.
- Respuestas factuales y calculo sencillo en asistentes de productividad: las cuatro variantes resolvieron preguntas de capital y sumas basicas, util para widgets de consulta rapida integrados en aplicaciones moviles.
- Despliegue con restricciones severas de memoria: la variante q3 ocupa 2640 MB y mantiene respuestas correctas en las pruebas del autor, lo que la hace candidata para dispositivos de gama media con poca RAM disponible.
- Prototipado de aplicaciones edge con privacidad por diseno: al ejecutarse en el propio telefono mediante XRT, los datos de texto, imagen y video no salen del dispositivo, lo que facilita el cumplimiento en escenarios sensibles.
- Evaluacion comparativa de precisiones en movil: disponer de cuatro ficheros con la misma base permite medir el impacto de bajar de 4 a 3 bits en calidad y velocidad sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye comprobaciones cualitativas y medidas de velocidad en un dispositivo concreto:

| Prueba | q4 | q6 | q5 | q3 |
|---|---|---|---|---|
| "Capital of France?" | correcta | correcta | correcta | correcta |
| "12 plus 30?" | correcta | correcta | correcta | correcta |
| Consulta con imagen | correcta | correcta | correcta | correcta |
| Consulta con video | correcta | no probada | no probada | no probada |
| Consulta de razonamiento | correcta | no probada | no probada | no probada |
| Observaciones | sin errores | sin errores | sin errores | una palabra extranjera suelta |

Velocidad declarada en la aplicacion movil (Dimensity 1200, 2026-12-04): lectura de aproximadamente 45 tokens por segundo y escritura de 13 a 16 tokens por segundo.

## Requisitos de hardware

- VRAM o memoria estimada: entre 2640 MB (q3) y 2740 MB (q4) de almacenamiento por fichero; la memoria de trabajo en inferencia no se documenta.
- GPU recomendadas: no disponible; el unico hardware documentado es un SoC movil MediaTek Dimensity 1200.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato `.xrt` esta ligado al runtime XRT de XformAI y no se indica soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: exclusivamente el runtime XRT de XformAI segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.xrt` no es compatible con ellos de forma nativa.
- Latencia y throughput: aproximadamente 45 tokens por segundo en lectura y 13 a 16 tokens por segundo en escritura sobre Dimensity 1200; no hay datos para otros dispositivos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoria, y el formato propietario `.xrt` impide una comparacion directa con empaquetados estandar del mismo modelo base. Como referencia estructural, el modelo base google/gemma-4-E2B-it-qat-mobile-transformers seria el termino de comparacion natural, pero no se dispone de sus especificaciones ni de sus resultados en esta ficha.

## Limitaciones y advertencias

- Dependencia total del runtime XRT: los ficheros `.xrt` no son utilizables con las herramientas habituales del ecosistema (transformers, llama.cpp, vLLM, Ollama), lo que limita la portabilidad y la integracion en pipelines existentes.
- Ausencia de un empaquetado de 16 bits: al partir de un checkpoint ya cuantizado por Google, no es posible recuperar la precision completa desde este repositorio.
- Perdida de calidad en q3: el autor reporta una palabra extranjera suelta en una respuesta, senal de degradacion en precision muy baja que conviene validar en produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad mas alla de dos preguntas triviales; el modelo base es de 2B efectivos y cabe esperar tasas de error elevadas en conocimiento especializado.
- Idiomas soportados sin documentar: no se especifica que idiomas cubre el modelo ni su calidad fuera del ingles; el castellano no esta confirmado.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones multi-turno extensas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone obligaciones de uso aceptable y condiciones de redistribucion; conviene revisarlas antes de desplegar.
- Madurez del repositorio: cero descargas y cero likes, creado y actualizado el mismo dia (2026-12-04), sin pipeline declarado ni comunidad que lo respalde; tratarlo como artefacto experimental.
- Trazabilidad: los pesos son los del modelo base sin modificaciones, por lo que cualquier problema de sesgo o seguridad del modelo original se hereda integramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/Gemma4-E2B-xrt
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Runtime XRT de XformAI: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
