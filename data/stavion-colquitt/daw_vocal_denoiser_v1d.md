# Stavion-Colquitt/DAW_Vocal_Denoiser_v1d

## Resumen

DAW Vocal Denoiser v1d es un modelo de reduccion de ruido de voz cantada y hablada disenado para integrarse en estaciones de trabajo de audio digital (DAW). Lo desarrolla Stavion-Colquitt, un autor independiente, y se publica bajo licencia MIT. Resuelve el problema de limpiar tomas vocales ruidosas en produccion musical y postproduccion con una latencia algorítmica muy baja (15 ms), lo que permite monitorizar a traves del procesador en tiempo real mientras se graba o se mezcla.

La arquitectura es una red neuronal recurrente (GRU de 256 unidades) que opera sobre la magnitud del espectro en ventanas de 10 ms, con un hop de 5 ms y un lookahead de un hop adicional. El modelo tiene 1.250.563 parametros y se distribuye en formato ONNX (5,0 MB), lo que facilita su despliegue en CPU de escritorio sin GPU. Es la version 1d de una familia (v1, v1b, v1c, v1d) que explora el compromiso entre latencia, coste computacional y calidad de enhancement.

La relevancia actual del modelo reside en su enfoque de "calidad por CPU": consigue resultados comparables a una variante del doble de tamano (v1b, GRU 384) con la mitad del coste y del tamano de fichero, a cambio de 5 ms adicionales de latencia. Esta pensado para flujos de trabajo de produccion musical donde el coste de computo y la latencia importan mas que la precision bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (GRU) sobre magnitud espectral, con mascara de enhancement |
| Parametros totales | 1.250.563 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas; ventana de 10 ms con lookahead de 5 ms) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (5,0 MB); el codigo fuente esta en PyTorch |

## Arquitectura y entrenamiento

El modelo es una GRU de 256 unidades que procesa la magnitud del espectro en tramas de 10 ms con un hop de 5 ms. La novedad de la version 1d respecto a v1c es el lookahead: durante el entrenamiento se rellena la entrada de magnitud con una trama adicional y se desplaza la mascara una trama hacia atras, de modo que la mascara de la trama t se calcula despues de que la GRU haya visto la trama t+1. El motor de streaming (stream.py) replica este comportamiento reteniendo cada espectro durante un hop hasta que llega su mascara. El fichero test_lookahead.py confirma que la salida depende de la entrada exactamente un hop por delante y no mas.

El entrenamiento se realizo durante 108.779 pasos (9,3 horas en una RTX 4060, 19 de noviembre de 2026) sobre un conjunto que combina voz cantada y habla, con ruido del split de desarrollo mezclado a relaciones senal-ruido de 0 a 40 dB con semilla fija. La model card reconoce una fuga de datos de entrenamiento detectada el 25 de noviembre de 2026: la carpeta de habla limpia DNS contenia una copia sin dividir de VocalSet, por lo que unos 334 de los 360 ficheros de los dos cantantes de test reservados (female9, male11) acabaron en el lado de entrenamiento. El autor reentreno v1 sin esa copia (v1_clean) y no encontro evidencia medible de que la fuga inflara los resultados (SI-SDR -0,15 ± 0,24 dB en cantantes VocalSet y -0,12 ± 0,45 dB en su propia voz; PESQ y ViSQOL con variaciones de 0,02 o menos). Solo se reentreno v1, no v1b a v1e, y 17 de los 180 clips ruidosos no se puntuaron.

## Capacidades

- Reduccion de ruido de voz cantada y hablada en tiempo real, con latencia algorítmica de 15 ms.
- Procesamiento en streaming por tramas de 5 ms, apto para monitorizacion durante la grabacion.
- Preservacion de tomas limpias: SI-SDR de paso directo de 50,5 dB en clips limpios.
- Enhancement de voz con mascara espectral sobre la magnitud, sin generacion de contenido nuevo.
- Inferencia en CPU de escritorio con ONNX Runtime (0,23 ms por bloque de 5 ms, factor de tiempo real 0,046).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de audio-to-audio especializado.
- No dispone de capacidades multilingues, de vision ni de audio generativo; su unica tarea es la reduccion de ruido.

## Casos de uso

- Limpieza de tomas vocales en produccion musical: el modelo se inserta en la cadena de una DAW y elimina ruido de fondo de la grabacion de un cantante antes de la mezcla, con 15 ms de latencia que permiten monitorizar mientras se graba.
- Monitorizacion en tiempo real durante la grabacion: gracias al factor de tiempo real de 0,046 en CPU, se puede procesar la senal de entrada sin GPU y sin interrumpir el flujo de trabajo del artista.
- Postproduccion de podcast y locucion: elimina ruido ambiental de grabaciones de voz hablada con una ventana de contexto de una trama de lookahead, adecuada para material ya grabado.
- Restauracion de archivos de audio historicos o de campo: procesa grabaciones con ruido estacionario a relaciones senal-ruido de 0 a 40 dB, mejorando la inteligibilidad sin regenerar la voz.
- Integracion en pipelines de audio automatizados: al distribuirse en ONNX de 5,0 MB, se puede embeber en herramientas de procesamiento por lotes o en servicios de limpieza de audio sin dependencias de GPU.
- Prototipado de plugins de audio: el codigo PyTorch y el motor de streaming del repositorio permiten adaptar el modelo a un plugin VST/AU o a una cadena de procesamiento personalizada.
- Preprocesado para sistemas de reconocimiento de voz: la mejora de SI-SDR (+2,78 dB en dev) puede reducir errores en transcripcion automatica de grabaciones ruidosas.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (180 clips ruidosos mas 20 clips limpios de paso directo), medidos con el motor de streaming sobre los mismos clips para todas las versiones:

| Version | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL | FAD-MERT (menor mejor) | Paso directo limpio SI-SDR (dB) |
|---|---|---|---|---|---|---|
| Entrada ruidosa | 19,04 | 19,02 | 2,37 | 3,53 | 1,732 |  |
| v1 | 22,95 | 23,70 | 3,05 | 3,97 | 0,419 | 45,6 |
| v1c | 23,27 | 23,85 | 3,03 | 3,98 | 0,485 | 51,1 |
| v1b (GRU 384) | 23,46 | 24,07 | 3,10 | 3,99 | 0,448 | 47,6 |
| v1d (lookahead 5 ms) | 23,43 | 24,03 | 3,11 | 3,99 | 0,446 | 50,5 |

Comparacion pareada v1d frente a v1c (media ± IC 95 %; negrita = excluye cero):

| Clips | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL |
|---|---|---|---|---|
| Los 180 clips | +0,17 ± 0,19 | +0,18 ± 0,18 | +0,07 ± 0,02 | +0,01 ± 0,02 |
| Mi voz (86 clips) | +0,09 ± 0,24 | +0,14 ± 0,22 | +0,08 ± 0,02 | +0,01 ± 0,01 |
| Otros cantantes, VocalSet (94 clips) | +0,23 ± 0,30 | +0,22 ± 0,28 | +0,07 ± 0,03 | +0,01 ± 0,03 |

Propiedades en tiempo real:

| Propiedad | Valor |
|---|---|
| Latencia algorítmica | 15 ms (ventanas de 10 ms mas un hop de lookahead de 5 ms) |
| CPU por bloque de 5 ms (ONNX Runtime, CPU de escritorio) | 0,23 ms (factor de tiempo real 0,046) |
| Paridad ONNX frente a PyTorch (motor de streaming) | 112,3 dB |
| Parametros | 1.250.563 |
| Fichero ONNX | 5,0 MB |

## Requisitos de hardware

- Inferencia en CPU: 0,23 ms por bloque de 5 ms con ONNX Runtime en CPU de escritorio, lo que deja un margen amplio para tiempo real (factor 0,046).
- No requiere GPU para inferencia; el entrenamiento se realizo en una RTX 4060 durante 9,3 horas.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; el fichero ONNX de 5,0 MB ocupa un espacio minimo en memoria.
- Opciones de despliegue: ONNX Runtime (formato oficial), PyTorch (codigo fuente en el repositorio de GitHub) y el motor de streaming propio (stream.py).
- Latencia y throughput: 15 ms de latencia algorítmica y factor de tiempo real de 0,046 en CPU, lo que permite procesar mas de 20 flujos simultaneos en un solo nucleo de CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia | SI-SDR (test) | Licencia | Formato |
|---|---|---|---|---|---|
| DAW Vocal Denoiser v1d | 1.250.563 | 15 ms | 23,43 dB | MIT | ONNX |
| DAW Vocal Denoiser v1c | 1.250.563 | 10 ms | 23,27 dB | MIT | ONNX |
| DAW Vocal Denoiser v1b | mayor (GRU 384, aprox. 2x) | 10 ms | 23,46 dB | MIT | ONNX |
| DAW Vocal Denoiser v1 | 1.250.563 | 10 ms | 22,95 dB | MIT | ONNX |

No se dispone de comparacion con modelos de reduccion de ruido de terceros en la informacion proporcionada; las alternativas listadas son versiones de la misma familia.

## Limitaciones y advertencias

- Fuga de datos de entrenamiento conocida: unos 334 de los 360 ficheros de los cantantes de test reservados de VocalSet (female9, male11) estuvieron en el conjunto de entrenamiento. El autor reentreno v1 sin la copia y no encontro efecto medible, pero solo se reentreno v1 (no v1b a v1e) y con una sola semilla, por lo que no se puede descartar un efecto pequeno.
- Solo se puntuaron 163 de los 180 clips ruidosos en la comprobacion de la fuga.
- El modelo esta entrenado para voz cantada y hablada; su comportamiento en otros tipos de senal de audio no esta documentado.
- No se documentan sesgos demograficos ni de idioma, pero el conjunto de entrenamiento incluye VocalSet y habla DNS, lo que puede limitar la generalizacion a voces fuera de esa distribucion.
- Riesgo de artefactos en condiciones de ruido no representadas en el entrenamiento (fuera del rango de 0 a 40 dB SNR o con ruidos no estacionarios).
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- La latencia de 15 ms es mayor que la de v1c (10 ms); si el caso de uso exige la menor latencia posible, v1c puede ser preferible.
- El modelo se distribuye como ONNX float; no se documentan variantes cuantizadas ni su impacto en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1d
- Codigo en GitHub (version v1d): https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1d
- Repositorio principal con la auditoria de la fuga de datos: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser#known-issue-a-training-data-leak-and-how-big-it-was
- Demo en vivo: https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Version v1: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser
- Version v1c: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- Version v1b: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1b
