# XformAI-india/granite-3.3-2b-instruct-xrt

## Resumen

Granite 3.3 2B instruct para el runtime XRT es una conversion del modelo `ibm-granite/granite-3.3-2b-instruct` de IBM a paquetes `.xrt` de fichero unico, un formato propietario del runtime de inferencia on-device de XformAI. No se ha reentrenado ni modificado el modelo base: los pesos son los publicados originalmente y solo cambia el numero de bits retenidos por peso en cada fichero. Cada paquete incluye el modelo completo junto con su tokenizador y su plantilla de chat.

El modelo base es un transformer decoder-only de 2.000 millones de parametros orientado a instrucciones, con licencia Apache 2.0. Esta conversion esta pensada para ejecutar el modelo en dispositivos moviles y entornos sin GPU, con ficheros que van desde 5.068 MB en 16 bits hasta 1.281 MB en 3 bits. Es relevante para desarrolladores que necesitan desplegar un LLM de 2B en telefono o edge sin depender de infraestructura cloud, aunque el runtime XRT es propietario y no se documenta en la model card.

La model card reporta una fidelidad alta frente a `transformers` sobre los pesos publicados: el paquete de 16 bits elige el mismo token en 81 de 81 posiciones (diferencia maxima en la primera puntuacion de 0,0000), y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `ibm-granite/granite-3.3-2b-instruct`) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso en formato `.xrt`; el fichero de 3 bits usa calibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete de fichero unico con modelo, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento del modelo base, mas alla de identificarlo como `ibm-granite/granite-3.3-2b-instruct` con entrada y salida de texto. Se trata de un transformer decoder-only de 2B parametros, segun el identificador del modelo base. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de IBM, no a esta conversion.

La innovacion tecnica de este repositorio es exclusivamente la conversion al formato `.xrt`: cada fichero empaqueta el modelo completo con su tokenizador y su plantilla de chat, y la unica variable entre ficheros es la precision de los pesos (16, 8, 6, 5, 4 y 3 bits). La conversion se hizo directamente desde el checkpoint publicado sin reentrenar. La model card reporta paridad con `transformers`: mismo token en 81 de 81 posiciones para el paquete de 16 bits y mismos tokens del tokenizador en 40 de 40 textos de prueba.

## Capacidades

- Generacion de texto e instrucciones en modo chat, con plantilla de chat incluida en cada paquete.
- Razonamiento y tareas de lenguaje natural propias de un modelo instruct de 2B.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es text in, text out.
- Ejecucion on-device en CPU de telefono mediante el runtime XRT.

## Casos de uso

- Asistente de chat offline en telefono: el paquete de 8 bits ocupa 2.539 MB y genera 8,7 tokens/s en un MediaTek Dimensity 1200, lo que permite conversaciones locales sin conexion ni coste de API.
- Clasificacion y resumen de textos en el dispositivo: con el paquete de 4 bits (1.585 MB) se puede procesar correo, notas o noticias localmente sin enviar datos a la nube.
- Generacion de texto en aplicaciones de accesibilidad: el paquete de 3 bits (1.281 MB) cabe en dispositivos con poca memoria y mantiene 7,1 tokens/s, adecuado para autocompletado y sugerencias de escritura.
- Prototipado de agentes conversacionales en edge: el paquete de 16 bits (5.068 MB) reproduce exactamente la salida de `transformers` en las pruebas de la model card, util para validar prompts antes de pasar a cuantizaciones menores.
- Despliegue en entornos sin GPU: el runtime XRT ejecuta en CPU con cuatro hilos, lo que cubre kioscos, terminales industriales o equipos embebidos sin acelerador.
- Evaluacion comparativa de cuantizaciones: los seis ficheros permiten medir el compromiso entre tamano (de 5.068 MB a 1.281 MB) y velocidad (de 5,1 a 8,7 tokens/s) sobre el mismo modelo base.
- Generacion de respuestas en aplicaciones de campo sin cobertura: el modelo corre localmente, por lo que funciona en escenarios de conectividad intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de fidelidad de la conversion:

| Prueba | Resultado |
|---|---|
| Mismo token que `transformers` (paquete de 16 bits) | 81 de 81 posiciones |
| Diferencia maxima en la primera puntuacion (16 bits) | 0,0000 |
| Mismos tokens de tokenizador y plantilla de chat | 40 de 40 textos |

Rendimiento en un MediaTek Dimensity 1200, cuatro hilos, en CPU:

| Fichero | Bits por peso | Tamano | Velocidad |
|---|---|---|---|
| `granite-3.3-2b-instruct-q16.xrt` | 16 | 5.068 MB | no medida (sin espacio en el telefono) |
| `granite-3.3-2b-instruct-q8.xrt` | 8 | 2.539 MB | 8,7 tokens/s |
| `granite-3.3-2b-instruct-q6.xrt` | 6 | 2.218 MB | 7,4 tokens/s |
| `granite-3.3-2b-instruct-q5.xrt` | 5 | 1.901 MB | 5,1 tokens/s |
| `granite-3.3-2b-instruct-q4.xrt` | 4 | 1.585 MB | 7,2 tokens/s |
| `granite-3.3-2b-instruct-q3.xrt` | 3 | 1.281 MB | 7,1 tokens/s |

## Requisitos de hardware

- VRAM estimada: no aplica en el caso previsto; el runtime XRT ejecuta en CPU de telefono. En funcion del fichero, la memoria necesaria ronda el tamano del paquete: 5.068 MB (16 bits), 2.539 MB (8 bits), 2.218 MB (6 bits), 1.901 MB (5 bits), 1.585 MB (4 bits) y 1.281 MB (3 bits).
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU.
- Cabe en consumer GPU: no disponible. El formato `.xrt` no es compatible con los runtimes habituales de GPU.
- Opciones de despliegue: runtime XRT de XformAI, en linea de comandos sobre telefono con cuatro hilos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.xrt` es propietario.
- Latencia y throughput: entre 5,1 y 8,7 tokens/s en un MediaTek Dimensity 1200 con cuatro hilos en CPU, segun el fichero. El paquete de 16 bits no se midio por falta de espacio en el dispositivo.
- Tamano del repositorio: 14,6 GB, suma de los seis ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `XformAI-india/granite-3.3-2b-instruct-xrt` | 2B | no disponible | `.xrt` (16 a 3 bits) | Apache 2.0 | Hugging Face, runtime XRT |
| `ibm-granite/granite-3.3-2b-instruct` | 2B | no disponible | safetensors (modelo base) | Apache 2.0 | Hugging Face, `transformers` |
| Otros modelos de 2B on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base de IBM: mismos pesos y misma licencia, pero esta version anade cuantizaciones de 16 a 3 bits y empaquetado para XRT, a cambio de depender de un runtime propietario. No se dispone de datos de benchmarks para comparar el rendimiento con otras alternativas de 2B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; es un modelo de 2B y la model card no reporta evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se documentan en esta model card.
- Restricciones de licencia: Apache 2.0, igual que el modelo original, por lo que permite uso comercial con las obligaciones de la licencia.
- Dependencia de un runtime propietario: el formato `.xrt` solo se ejecuta en XRT de XformAI; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Fidelidad verificada solo en 16 bits: las pruebas de paridad con `transformers` (81 de 81 tokens) corresponden al paquete de 16 bits; no se reportan pruebas equivalentes para las cuantizaciones de 8 a 3 bits.
- El paquete de 3 bits usa calibracion, por lo que su comportamiento puede diferir del resto.
- El paquete de 16 bits no se pudo medir en telefono por falta de espacio, de modo que no hay dato de velocidad para esa configuracion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El rendimiento medido (5,1 a 8,7 tokens/s) corresponde a un unico dispositivo (MediaTek Dimensity 1200) y no es extrapolable a otros SoC.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/granite-3.3-2b-instruct-xrt
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
