# XformAI-india/gemma-2-2b-it-xrt

## Resumen

`XformAI-india/gemma-2-2b-it-xrt` es una conversion del modelo `google/gemma-2-2b-it` al formato `.xrt`, un paquete de un solo fichero disenado para XRT, el runtime de inferencia on-device de XformAI. Cada fichero incluye el modelo completo junto con su tokenizador y su plantilla de chat, de modo que puede desplegarse en dispositivos sin depender de la libreria `transformers` ni de infraestructura de servidor.

El modelo base es un transformer decoder-only de 2.000 millones de parametros afinado para instrucciones por Google, con el que comparte arquitectura, pesos y licencia. La conversion no reentrena nada: los pesos son los publicados y solo cambia el numero de bits retenidos por peso, ofreciendo variantes de 16, 8, 6, 5, 4 y 3 bits con tamanos que van de 5.239 MB a 1.392 MB.

Su relevancia radica en el enfoque de despliegue: permite ejecutar un modelo instructivo de 2B en el procesador de un movil (se reportan entre 5,2 y 9,8 tokens/s en un MediaTek Dimensity 1200) con ficheros autocontenidos, lo que simplifica la integracion en aplicaciones locales y escenarios sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-2-2b-it`) |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (3 bits con calibracion) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.xrt` (paquete unico con pesos, tokenizador y plantilla de chat) |

Variantes disponibles:

| Fichero | Bits por peso | Tamano | Velocidad en movil |
|---|---|---|---|
| `gemma-2-2b-it-q16.xrt` | 16 | 5.239 MB | no medida |
| `gemma-2-2b-it-q8.xrt` | 8 | 2.628 MB | 8,2 tokens/s |
| `gemma-2-2b-it-q6.xrt` | 6 | 2.298 MB | 6,1 tokens/s |
| `gemma-2-2b-it-q5.xrt` | 5 | 1.971 MB | 5,2 tokens/s |
| `gemma-2-2b-it-q4.xrt` | 4 | 1.644 MB | 9,8 tokens/s |
| `gemma-2-2b-it-q3.xrt` | 3 | 1.392 MB | 7,8 tokens/s |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a `google/gemma-2-2b-it`: un transformer decoder-only de 2.000 millones de parametros entrenado por Google y afinado para instrucciones. Esta publicacion no modifica el entrenamiento; los pesos se convierten directamente desde el checkpoint publicado y no se ha realizado ningun reentrenamiento ni ajuste adicional.

La innovacion tecnica de esta ficha es el formato de empaquetado y la cuantizacion. Cada `.xrt` contiene el modelo completo, tokenizador y plantilla de chat en un unico fichero, con cuantizacion por peso de 16 a 3 bits; la variante de 3 bits emplea calibracion para redondear los pesos. El autor reporta una verificacion de fidelidad frente a `transformers`: el paquete de 16 bits selecciona el mismo token en 85 de 85 posiciones (diferencia maxima de 0,0147 en la primera puntuacion, atribuida al redondeo) y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba.

## Capacidades

- Generacion de texto e instrucciones en el modelo base `gemma-2-2b-it` (texto de entrada, texto de salida segun la model card).
- Razonamiento y conversacion multiturno mediante la plantilla de chat incluida en el paquete.
- Inferencia completamente on-device mediante el runtime XRT, sin dependencia de `transformers`.
- Ejecucion en CPU de movil: las velocidades reportadas se midieron con cuatro hilos en el procesador de un MediaTek Dimensity 1200.
- Seleccion de compromiso tamano/velocidad mediante seis niveles de cuantizacion en un mismo formato.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en aplicaciones moviles: el paquete q4 (1.644 MB) permite ejecutar un modelo instructivo de 2B en el telefono a 9,8 tokens/s en el Dimensity 1200 de referencia, sin enviar datos a la nube.
- Funciones sin conectividad: con ficheros autocontenidos (pesos, tokenizador y plantilla de chat) la aplicacion puede ofrecer generacion de texto en modo avion o en entornos con red intermitente.
- Privacidad en el dispositivo: al ejecutarse en el procesador local, el texto del usuario no sale del terminal, lo que resulta adecuado para aplicaciones con datos sensibles.
- Prototipado rapido de funciones de texto: el formato de fichero unico reduce la integracion a cargar un `.xrt` en el runtime XRT, sin gestionar un stack de servidor.
- Despliegue en dispositivos con memoria limitada: la variante q3 (1.392 MB) o q4 (1.644 MB) encajan en telefonos de gama media donde un modelo de 16 bits (5.239 MB) no cabria.
- Evaluacion de cuantizacion en produccion: disponer de seis niveles del mismo modelo permite medir el equilibrio entre calidad y velocidad en el hardware objetivo antes de fijar una variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la velocidad de generacion en un MediaTek Dimensity 1200 (cuatro hilos, procesador), incluida en la tabla de variantes anterior, y la prueba de fidelidad del paquete de 16 bits frente a `transformers` (85/85 tokens coincidentes y 40/40 textos con tokenizacion identica).

## Requisitos de hardware

- Memoria necesaria segun variante: 5.239 MB (q16), 2.628 MB (q8), 2.298 MB (q6), 1.971 MB (q5), 1.644 MB (q4) y 1.392 MB (q3). Es el tamano del fichero de pesos; la memoria total en ejecucion sera mayor por el estado de la atencion y el overhead del runtime.
- Hardware de referencia medido: MediaTek Dimensity 1200 (CPU, cuatro hilos).
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible; el formato esta orientado a inferencia on-device con el runtime XRT.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: runtime XRT de XformAI con ficheros `.xrt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 8,2 tokens/s (q8), 6,1 tokens/s (q6), 5,2 tokens/s (q5), 9,8 tokens/s (q4) y 7,8 tokens/s (q3) en el Dimensity 1200; la variante q16 no se midio en el telefono por falta de espacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `XformAI-india/gemma-2-2b-it-xrt` | 2B | no disponible | `.xrt` (16 a 3 bits) | Gemma Terms of Use | Hugging Face |
| `google/gemma-2-2b-it` | 2B | no disponible en la informacion | safetensors (checkpoint original) | Gemma Terms of Use | Hugging Face |
| Otras alternativas de 2B instructivos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa relevante es con el checkpoint original `google/gemma-2-2b-it`: misma arquitectura, mismos parametros y misma licencia, pero esta publicacion ofrece paquetes cuantizados de fichero unico para el runtime XRT, con tamanos de 1.392 a 5.239 MB, frente al checkpoint sin cuantizar. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al conservar los pesos originales, hereda los del modelo base `google/gemma-2-2b-it`.
- Riesgo de alucinacion: no evaluado en esta publicacion; es una caracteristica del modelo base de 2B.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se detallan en la ficha; deben consultarse en la documentacion del modelo base.
- Restricciones de licencia: se aplica la Gemma Terms of Use del modelo original, con las condiciones de uso comercial que esta establece.
- Cuantizacion: las variantes de 3 a 8 bits modifican los pesos; la de 3 bits usa calibracion y puede degradar la calidad respecto a 16 bits. La verificacion de fidelidad reportada (85/85 tokens) corresponde unicamente al paquete de 16 bits.
- Runtime propietario: los ficheros `.xrt` requieren el runtime XRT de XformAI; no son directamente utilizables con `transformers`, llama.cpp u otras herramientas estandar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su uso en produccion.
- La variante q16 no pudo medirse en el telefono de referencia por falta de espacio.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/gemma-2-2b-it-xrt
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
