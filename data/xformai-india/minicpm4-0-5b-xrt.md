# XformAI-india/MiniCPM4-0.5B-xrt

## Resumen

MiniCPM4-0.5B-xrt es una conversión del modelo base openbmb/MiniCPM4-0.5B al formato propietario `.xrt`, el runtime de inferencia on-device de XformAI. El paquete lo publica el usuario XformAI-india en Hugging Face y contiene los pesos originales del modelo de 0,5 mil millones de parámetros convertidos directamente desde el checkpoint, sin reentrenamiento ni ajuste fino. Cada fichero `.xrt` es un pack único que incluye el modelo completo junto con su tokenizador y su plantilla de chat.

El valor del paquete no está en una mejora del modelo, sino en la cuantización y el empaquetado para ejecución local en dispositivos móviles. Se ofrecen seis anchos de bits por peso (de 16 a 3 bits), con tamaños que van de 870 MB a 229 MB, y el autor reporta velocidades de entre 24 y 79 tokens por segundo en la CPU de un MediaTek Dimensity 1200, además de ejecución en la GPU Mali-G77 del mismo dispositivo.

Es relevante ahora porque demuestra una vía práctica de llevar un LLM de 0,5B a teléfonos de gama media-alta con un solo fichero portable, sin dependencias de servidor. La ficha se centra en el paquete publicado; los datos de arquitectura y entrenamiento del modelo base no están detallados en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se describe como "text in, text out"; la model card menciona capas Llama de `transformers` en la comparación de referencia) |
| Parametros totales | 0,5B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso; el fichero de 3 bits usa redondeo con calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (pack único con modelo, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura ni en el entrenamiento: los pesos son los publicados por openbmb para MiniCPM4-0.5B y se convierten directamente desde el checkpoint. La model card indica que la comparación de referencia se hizo contra una lectura directa del código del repositorio original construida sobre las capas Llama de la librería `transformers` y cargada con los pesos publicados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica del paquete está en la conversión y cuantización: cada `.xrt` es un fichero autónomo que integra pesos, tokenizador y plantilla de chat, con seis anchos de bits seleccionables. El autor reporta que el pack de 16 bits elige el mismo token que la referencia en 26 de 26 posiciones, con una diferencia máxima en la primera puntuación de 0,00001, y que el tokenizador y la plantilla de chat producen los mismos tokens que la librería en 40 de 40 textos de prueba. El fichero de 3 bits se redondea con calibración.

## Capacidades

- Generación de texto entrada-salida (el modelo base se describe como "text in, text out").
- Razonamiento básico y respuesta a preguntas cortas: el autor reporta que, ante la pregunta "What is the capital of France?", todos los anchos de bits responden "Paris" en un portátil.
- Ejecución on-device en CPU y GPU móvil: el runtime XRT admite el flag `--gpu` para usar el procesador gráfico Mali-G77.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Asistentes de texto en aplicaciones móviles sin conexión: el pack de 4 bits ocupa 274 MB y rinde 76 tokens/s en la CPU de un Dimensity 1200, lo que permite integrar un asistente de chat local en apps Android sin depender de la nube.
- Autocompletado y sugerencias en teclados o editores móviles: con 60 tokens/s en los packs de 5, 6 y 8 bits, el modelo puede generar sugerencias de frase en tiempo real mientras el usuario escribe.
- Clasificación y etiquetado de texto en el dispositivo: el pack de 3 bits (229 MB, 79 tokens/s) es adecuado para tareas de clasificación o extracción de entidades en dispositivos con almacenamiento y memoria limitados, evitando enviar datos a servidores.
- Respuestas a preguntas frecuentes en aplicaciones de atención al cliente offline: el modelo responde correctamente a preguntas cortas y directas, como confirma el caso de la capital de Francia, por lo que sirve para FAQ locales con respuestas acotadas.
- Prototipado y pruebas de pipelines de IA on-device: el pack de 16 bits (870 MB) reproduce la salida de la referencia en 26 de 26 posiciones, lo que lo convierte en la opción para validar comportamiento antes de bajar a cuantizaciones más agresivas.
- Despliegue en dispositivos con GPU Mali: el runtime XRT ofrece `--gpu` con unas 42 tokens/s en el Mali-G77, útil para aplicaciones que quieran liberar la CPU o repartir carga entre CPU y GPU.
- Evaluación comparativa de cuantizaciones: disponer de seis anchos de bits del mismo modelo permite medir el compromiso entre tamaño, velocidad y calidad en un dispositivo concreto antes de elegir el pack de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la conversión y de velocidad en un dispositivo concreto:

| Metrica | Valor |
|---|---|
| Coincidencia de token con la referencia (pack 16 bits) | 26 de 26 posiciones |
| Diferencia máxima en la primera puntuación (pack 16 bits) | 0,00001 |
| Coincidencia del tokenizador y plantilla de chat | 40 de 40 textos de prueba |
| Velocidad en CPU, MediaTek Dimensity 1200, 4 hilos | 24 tokens/s (q16), 60 tokens/s (q8, q6, q5), 76 tokens/s (q4), 79 tokens/s (q3) |
| Velocidad en GPU Mali-G77 (`--gpu`) | aproximadamente 42 tokens/s en todos los anchos |

## Requisitos de hardware

- VRAM o memoria necesaria según el pack: 870 MB (q16), 438 MB (q8), 382 MB (q6), 328 MB (q5), 274 MB (q4) y 229 MB (q3); el repositorio completo ocupa 2,5 GB.
- GPU recomendadas: no se especifican GPU de escritorio; el autor reporta ejecución en la GPU integrada Mali-G77 de un MediaTek Dimensity 1200.
- Cabe en GPU de consumo: no hay datos para GPU de escritorio; en móvil cabe en dispositivos con al menos 1 GB de memoria libre para el pack de 16 bits y menos de 300 MB para el de 4 bits.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24 a 79 tokens/s en CPU de Dimensity 1200 con cuatro hilos, y aproximadamente 42 tokens/s en la GPU Mali-G77.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa se limita a características del paquete:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM4-0.5B-xrt (este paquete) | 0,5B | no disponible | `.xrt` (6 cuantizaciones, 229-870 MB) | Apache 2.0 | Hugging Face, runtime XRT |
| openbmb/MiniCPM4-0.5B (modelo base) | 0,5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es pequeño y falla en peticiones con contexto añadido: según el autor, ante la misma pregunta dentro de una solicitud más larga, los packs de 16, 8 y 5 bits repiten la pregunta en lugar de responder, mientras que los de 6, 4 y 3 bits aciertan.
- El comportamiento depende del ancho de bits: la cuantización más agresiva (3 bits, con calibración) puede alterar la calidad de forma no uniforme, como muestra el caso anterior.
- Riesgo de alucinación: no hay datos publicados de evaluación; en un modelo de 0,5B el riesgo en tareas abiertas es alto y no se ha medido.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se recomienda para conversaciones multi-turno largas ni para documentos extensos.
- Dependencia del runtime XRT: el formato `.xrt` es propietario de XformAI y no se indica compatibilidad con ecosistemas estándar como llama.cpp o vLLM, lo que limita la portabilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/MiniCPM4-0.5B-xrt
- Modelo base: https://huggingface.co/openbmb/MiniCPM4-0.5B
