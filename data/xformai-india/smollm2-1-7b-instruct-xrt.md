# XformAI-india/SmolLM2-1.7B-Instruct-xrt

## Resumen

SmolLM2-1.7B-Instruct-xrt es una conversión del modelo HuggingFaceTB/SmolLM2-1.7B-Instruct al formato `.xrt`, el formato de paquetes de un solo archivo del runtime de inferencia on-device de XformAI. El autor, XformAI-india, no ha reentrenado los pesos: parte del checkpoint publicado y solo modifica el número de bits por peso en cada variante. El paquete incluye pesos, tokenizador y plantilla de chat en un único archivo.

El interés de esta publicación es la cuantización a 3, 4, 5, 6, 8 y 16 bits orientada a ejecución en dispositivos móviles. Según la model card, la variante de 16 bits reproduce la elección de token de `transformers` en 75 de 75 posiciones y el tokenizador coincide en 40 de 40 textos de prueba. En un MediaTek Dimensity 1200 con cuatro hilos en CPU, las variantes de 4 y 3 bits alcanzan 21,2 y 21,8 tokens/s respectivamente, mientras que las de 8, 6 y 5 bits se quedan en torno a 15,7-15,9 tokens/s.

El modelo base es un transformer de 1.700 millones de parámetros con licencia Apache 2.0. La relevancia actual es que permite desplegar un modelo de instrucciones de tamaño medio en teléfonos sin GPU dedicada, con archivos de entre 869 MB y 3424 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso; la variante de 3 bits usa calibracion |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete de un solo archivo con pesos, tokenizador y plantilla de chat) |

Tamaños de archivo por variante:

| Archivo | Bits por peso | Tamano | Velocidad en movil |
|---|---|---|---|
| `SmolLM2-1.7B-Instruct-q16.xrt` | 16 | 3424 MB | no medida |
| `SmolLM2-1.7B-Instruct-q8.xrt` | 8 | 1715 MB | 15,7 tokens/s |
| `SmolLM2-1.7B-Instruct-q6.xrt` | 6 | 1498 MB | 15,8 tokens/s |
| `SmolLM2-1.7B-Instruct-q5.xrt` | 5 | 1285 MB | 15,9 tokens/s |
| `SmolLM2-1.7B-Instruct-q4.xrt` | 4 | 1071 MB | 21,2 tokens/s |
| `SmolLM2-1.7B-Instruct-q3.xrt` | 3 | 869 MB | 21,8 tokens/s |

Las velocidades corresponden a tokens escritos por segundo desde la línea de comandos en un MediaTek Dimensity 1200, con cuatro hilos en CPU.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,7B parámetros. Esta publicación no aporta cambios de arquitectura ni de entrenamiento: los pesos son los publicados por Hugging Face y se convierten directamente al formato `.xrt`. No se ha realizado reentrenamiento, ajuste fino posterior ni RLHF adicional en esta conversión.

La innovación técnica está en la conversión y cuantización: cada archivo `.xrt` empaqueta el modelo completo junto con su tokenizador y su plantilla de chat, y la variante de 3 bits se redondea con calibración. La model card reporta dos comprobaciones de fidelidad frente a `transformers` sobre los pesos publicados: coincidencia en la elección de token en 75 de 75 posiciones (diferencia máxima en la primera puntuación de 0,0000) y coincidencia del tokenizador y la plantilla de chat en 40 de 40 textos de prueba. No se detallan los datos de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto de entrada y salida de texto, heredada del modelo base instruct.
- Conversación con plantilla de chat incluida en el paquete `.xrt`.
- Ejecución on-device en dispositivos móviles mediante el runtime XRT de XformAI.
- Cuantización seleccionable por archivo, desde 16 bits hasta 3 bits, para ajustar tamaño y velocidad.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada para esta publicación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat local en aplicaciones móviles: el paquete `.xrt` incluye tokenizador y plantilla de chat, de modo que la app puede cargar un único archivo de 869 MB (3 bits) o 1071 MB (4 bits) y generar respuestas a 21,8 y 21,2 tokens/s en un Dimensity 1200.
- Autocompletado y redacción en el dispositivo sin conexión: la variante de 3 bits ocupa 869 MB y permite mantener la generación en CPU con cuatro hilos, evitando enviar texto del usuario a servidores externos.
- Prototipado de funciones de texto en apps Android: el autor reporta coincidencia de tokenizador y plantilla de chat en 40 de 40 textos de prueba frente a `transformers`, lo que facilita validar el comportamiento antes de integrar el runtime.
- Sustitución de un modelo de servidor por uno local en tareas de resumen o reescritura: las variantes de 5-8 bits (1285-1715 MB) ofrecen 15,7-15,9 tokens/s en el dispositivo de referencia, suficiente para tareas interactivas de texto corto.
- Evaluación comparativa de cuantizaciones: los seis archivos permiten medir el compromiso entre tamaño (869 MB a 3424 MB) y velocidad (21,8 frente a 15,7 tokens/s) en el mismo hardware y con los mismos pesos de partida.
- Despliegue en dispositivos con memoria limitada: la variante de 3 bits con calibración reduce el peso a 869 MB, adecuada para terminales donde la variante de 16 bits (3424 MB) no cabe.
- Integración en pipelines de generación de texto offline: al ser un paquete autocontenido, se puede distribuir como un solo archivo y cargar sin dependencias de `transformers` en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son las velocidades de generación en el MediaTek Dimensity 1200 recogidas en la tabla de especificaciones (15,7 a 21,8 tokens/s según la variante) y las comprobaciones de fidelidad frente a `transformers` (75 de 75 posiciones y 40 de 40 textos).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 869 MB (3 bits) y 3424 MB (16 bits) de peso en disco y en memoria al cargar el paquete.
- GPU recomendadas: no se especifican; la medición publicada se hizo en CPU de un MediaTek Dimensity 1200 con cuatro hilos.
- Cabe en dispositivos móviles consumer: sí, todas las variantes de 3 a 8 bits (869-1715 MB); la de 16 bits (3424 MB) no se pudo medir en el teléfono de referencia por falta de espacio.
- Opciones de despliegue: runtime XRT de XformAI mediante archivos `.xrt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 21,8 tokens/s (3 bits), 21,2 tokens/s (4 bits), 15,9 tokens/s (5 bits), 15,8 tokens/s (6 bits) y 15,7 tokens/s (8 bits) en el Dimensity 1200 con cuatro hilos en CPU; la variante de 16 bits no fue cronometrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-xrt (esta publicacion) | 1,7B | no disponible | `.xrt` (16 a 3 bits) | Apache 2.0 | Hugging Face, runtime XRT |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (modelo base) | 1,7B | no disponible | safetensors | Apache 2.0 | Hugging Face, `transformers` |
| Otras variantes cuantizadas de SmolLM2-1.7B-Instruct | 1,7B | no disponible | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

La diferencia principal frente al modelo base es el formato: esta publicación entrega paquetes `.xrt` autocontenidos con cuantizaciones de 16 a 3 bits y mediciones en un teléfono concreto, mientras que el modelo base se distribuye en safetensors para `transformers`. No se dispone de datos de benchmarks que permitan comparar calidad entre ambos.

## Limitaciones y advertencias

- La publicación no reporta benchmarks de calidad; solo se acredita fidelidad de tokenización y elección de token frente a `transformers`, no el rendimiento en tareas.
- La variante de 3 bits usa calibración y no se detalla el impacto en calidad frente a las demás cuantizaciones.
- La variante de 16 bits no pudo cronometrarse en el dispositivo de referencia por falta de espacio (3424 MB).
- Las velocidades publicadas corresponden a un único dispositivo (MediaTek Dimensity 1200, CPU, cuatro hilos) y no son extrapolables a otros SoC.
- El modelo está atado al runtime XRT de XformAI; no se indica compatibilidad con otros motores de inferencia.
- No se especifican idiomas soportados, longitud de contexto ni datos de sesgos o alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime XRT, que no se detallan en la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/SmolLM2-1.7B-Instruct-xrt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
