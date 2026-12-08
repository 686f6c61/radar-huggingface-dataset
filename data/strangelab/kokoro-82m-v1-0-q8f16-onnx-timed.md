# strangelab/kokoro-82m-v1.0-q8f16-onnx-timed

## Resumen

Kokoro-82M v1.0 Q8F16 ONNX Timed es una variante del modelo de sintesis de voz Kokoro, desarrollado originalmente por Hexgrad y exportado a ONNX por la comunidad ONNX Community. Strange Lab publica esta version cuantizada que anade una segunda salida denominada `duration`, que expone los recuentos enteros de frames empleados por el decodificador para generar la forma de onda. Esto permite al lector Python de `kokoro-onnx` unir ventanas de audio de un pasaje largo obteniendo marcas de inicio y fin por fonema.

El modelo resuelve un problema concreto: la sintesis de voz offline con alineacion fonemica precisa y un peso reducido. El grafo ocupa 86,03 MB frente a los 114,12 MB del grafo INT8 con marcas oficial, lo que supone un ahorro de 28,09 MB (24,6%). Mantiene compatibilidad con el banco de voces v1.0 existente y con el paquete `kokoro-onnx` 0.6.1.

Se trata de un modelo TTS de 82 millones de parametros basado en StyleTTS 2 e iSTFTNet, con licencia Apache 2.0 y soporte unicamente para ingles. Su relevancia actual radica en que permite inferencia en CPU sin conexion, con marcas temporales por fonema y un consumo de disco muy contenido, lo que facilita su integracion en aplicaciones de lectura continua y servicios HTTP autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con decodificador iSTFTNet (exportada a ONNX) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por pasaje, sin ventana de tokens declarada) |
| Tipos de cuantizacion | Q8F16 (INT8 con pesos en FP16 en el grafo ONNX) |
| Idiomas soportados | ingles (en, en-us) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `kokoro-v1.0-q8f16-timed.onnx`, 86.033.696 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2, un sistema TTS de dos etapas que combina un modelo acustico con un decodificador neuronal de forma de onda iSTFTNet. La exportacion a ONNX conserva los tensores aprendidos originales sin modificacion; Strange Lab unicamente anade una salida adicional llamada `duration` que expone los recuentos enteros de frames que el decodificador usa internamente. El grafo emplea operadores estandar de ONNX y ONNX Runtime.

Los datos de entrenamiento originales de Kokoro incluyen las grabaciones tnc de Koniwa (licencia CC BY 3.0) y el corpus SIWIS (CC BY 4.0). No se especifica en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion Q8F16 fue realizada por ONNX Community a partir del checkpoint original, y Strange Lab anadio la salida de duraciones sobre esa version cuantizada.

## Capacidades

- Sintesis de voz offline a 24 kHz a partir de texto en ingles.
- Generacion de marcas temporales por fonema (inicio y fin) mediante la salida `duration`, con soporte de modo continuo para pasajes largos.
- Reproduccion consistente: en la comparacion del autor, 19 ventanas reprodujeron todas las muestras del grafo q8f16 de origen con entradas identicas.
- Compatibilidad con el banco de voces v1.0 de Kokoro (voces como `af_heart`) y con un banco compacto sin perdida de 54 voces.
- Integracion con el lector Python de `kokoro-onnx` 0.6.1 mediante `reader.create_timed(...)`.
- Compatibilidad con el servicio HTTP Elvenspeak sin modificar el codigo, configurando las variables de entorno correspondientes.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura continua de pasajes largos: el modo `continuous=True` del lector Python une ventanas de audio usando los recuentos de frames, lo que permite narrar libros o articulos sin cortes perceptibles entre fragmentos.
- Subtitulado y sincronizacion fonemica: las marcas de inicio y fin por fonema permiten alinear el audio generado con texto para karaoke, resaltado de palabras o herramientas de aprendizaje de idiomas.
- Audiolibros autoalojados: el peso total de 114,25 MB (grafo mas banco de voces oficial) y la ejecucion en CPU lo hacen adecuado para dispositivos sin GPU.
- Asistentes de voz en local: al no requerir conexion, encaja en entornos con requisitos de privacidad o sin red, como terminales de biblioteca o puntos de informacion.
- Servicios HTTP de sintesis: se integra en Elvenspeak configurando `KOKORO_MODEL=kokoro-v1.0-q8f16-timed.onnx` y `KOKORO_ALLOW_DOWNLOAD=0`, con lo que se obtiene un endpoint TTS interno.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de usuario, con marcas temporales que permiten resaltar el texto a medida que se reproduce.
- Pruebas de regresion de audio: la reproducibilidad exacta de las muestras respecto al grafo q8f16 de origen facilita comparaciones automatizadas en pipelines de CI.

## Benchmarks y rendimiento

Los datos disponibles provienen de la comparacion del autor sobre un Apple M4 con CPU, cuatro pasajes de libros en ingles, dos voces y velocidad 1.0.

| Medicion | INT8 con marcas oficial | Este grafo |
|---|---:|---:|
| Bytes del grafo | 114.119.327 | 86.033.696 |
| Errores de palabra en lectura de Whisper sobre 880 palabras de referencia | 52 | 54 |

Ademas, el autor reporta que el tiempo mediano de sintesis por segundo de audio aumento un 5,1% respecto al grafo oficial, y que la lectura mas lenta consumio 0,181 segundos de computo por segundo de audio. En la prueba con Elvenspeak, una peticion en ingles devolvio audio a 24 kHz y tramos de caracteres ordenados que cubrian los 78 caracteres de entrada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: el autor valido el modelo con el execution provider de CPU en un Apple M4; no se requiere GPU.
- VRAM estimada: no disponible; al ejecutarse en CPU, el consumo relevante es de memoria RAM, no declarado en la informacion.
- GPU recomendadas: no disponible; el modelo esta pensado para despliegue en CPU.
- Cabe en cualquier equipo consumer: el grafo pesa 86,03 MB y el total con banco de voces oficial es de 114,25 MB (103,72 MB con el banco compacto sin perdida).
- Opciones de despliegue: `onnxruntime` 1.32.0 con el paquete `kokoro-onnx` 0.6.1, o el servicio HTTP Elvenspeak.
- Latencia y throughput: mediana de sintesis por segundo de audio un 5,1% superior al INT8 oficial; el peor caso medido fue 0,181 s de computo por segundo de audio en Apple M4 CPU. Ambas cifras dependen del host y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marcas temporales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M v1.0 Q8F16 ONNX Timed (este) | 82 M | no disponible | Si, por fonema | Apache 2.0 | Hugging Face |
| Kokoro-82M v1.0 ONNX INT8 con marcas oficial | 82 M | no disponible | Si | Apache 2.0 | Hugging Face |
| Kokoro-82M v1.0 ONNX q8f16 sin marcas | 82 M | no disponible | No | Apache 2.0 | Hugging Face |
| Kokoro-82M original (Hexgrad) | 82 M | no disponible | No | Apache 2.0 | Hugging Face |

La diferencia principal frente a las otras variantes es el tamano del grafo (86,03 MB frente a 114,12 MB del INT8 con marcas) y la exposicion de duraciones enteras de frames en lugar de estimaciones fraccionarias. No se dispone de comparacion con otros modelos TTS de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La concordancia con anotaciones humanas de tiempos y las preferencias de oyentes no se han medido, segun el propio autor.
- Los errores de lectura medidos con Whisper aumentan ligeramente (54 frente a 52 sobre 880 palabras), lo que sugiere una fidelidad de pronunciacion marginalmente inferior.
- El coste computacional por segundo de audio es un 5,1% superior al grafo INT8 oficial.
- La validacion se limita a ingles, dos voces, velocidad 1.0 y CPU; el comportamiento en GPU u otros idiomas no esta documentado.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en textos no vistos, especialmente nombres propios o terminos tecnicos; no se han publicado evaluaciones al respecto.
- Sesgos conocidos: no declarados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las atribuciones de los datos de entrenamiento originales (Koniwa CC BY 3.0 y SIWIS CC BY 4.0) si se redistribuye el modelo.
- Requiere el banco de voces v1.0 o el compacto sin perdida para funcionar; el grafo por si solo no genera voz.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed
- Grafo de origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231/onnx
- Modelos Python oficiales de kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Banco de voces compacto sin perdida: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Fuente de Elvenspeak probada: https://github.com/promptctl/elvenspeak/tree/6925a7809413f5000ec470a600de64016be97ec5
- Configuracion de modelo de Elvenspeak: https://github.com/promptctl/elvenspeak/blob/6925a7809413f5000ec470a600de64016be97ec5/README.md#L285-L296
- Modelo original Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime Python kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx
