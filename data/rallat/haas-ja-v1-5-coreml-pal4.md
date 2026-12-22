# Rallat/Haas-ja-v1.5-CoreML-pal4

## Resumen

Haas-ja-v1.5-CoreML-pal4 es una conversion no oficial a Core ML del modelo de reconocimiento automatico del habla en japones Haas-ja-v1.5, desarrollado por Third Intelligence. La conversion la firma el usuario Rallat y no cuenta con revision ni respaldo del autor original. Su proposito es ofrecer una variante mas ligera del build oficial INT8 para transcripcion en dispositivos Apple, comprimiendo la mayoria de los pesos del encoder a 4 bits mediante paletizacion (k-means con una tabla de 16 entradas por cada 16 canales de salida).

El resultado es un paquete de 474 MB (452 MiB), un 34% menor que el build oficial INT8 de 717 MB, con una degradacion de precision muy contenida: el CER global pasa de 4,54% a 4,62% sobre 7.025 clips (12,5 horas de audio). La velocidad tambien mejora ligeramente, alcanzando entre 293x y 361x tiempo real en un Apple M5 Max frente a 256x-336x del INT8.

Es relevante para desarrolladores que integran ASR japones en aplicaciones macOS o iOS con restricciones de tamano de descarga, siempre que toleren un pequeno incremento de errores y algunos riesgos adicionales en condiciones dificiles. Mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo NeMo convertido a Core ML; red de hablante ReDimNet2-B6 |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa audio; se han probado grabaciones de 10 minutos) |
| Tipos de cuantizacion | Paletizacion 4 bits (k-means, tabla de 16 entradas por 16 canales de salida) en la mayoria de pesos del encoder; 24 convoluciones depthwise y 5 de subsampling en float16 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (libreria `coreml`, uso on-device) |

## Arquitectura y entrenamiento

El modelo es una conversion de Haas-ja-v1.5, un sistema ASR japones de Third Intelligence originalmente en formato NeMo. La conversion a Core ML no implica reentrenamiento: se parte de la revision `47249ad` del modelo base y se aplica un pipeline de compresion sobre el encoder. La mayoria de sus pesos se paletizan a 4 bits (k-means con una tabla de 16 entradas cada 16 canales de salida), mientras que 29 capas concretas (24 convoluciones depthwise y 5 de subsampling) permanecen en float16. Esta decision difiere de la opcion `pal4` estandar del convertidor, que tambien comprime esas 29 capas y resulta menos precisa, especialmente con voz de fondo.

La conversion se realizo con `convert_pal4.py` sobre el convertidor Haas-ASR (commit `e8764a8`), usando coremltools 9.0 y torch 2.14.0. coremltools advierte de que no ha sido probado con esa version de torch. El modelo incluye una red de hablante ReDimNet2-B6 (licencia MIT) como componente auxiliar. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, ya que la model card solo documenta el proceso de conversion y cuantizacion.

## Capacidades

- Reconocimiento automatico del habla en japones, con salida de texto a partir de audio.
- Transcripcion en streaming y de grabaciones largas (se han probado clips de hasta 10 minutos).
- Ejecucion on-device en Apple silicon mediante Core ML, con `cpuAndNeuralEngine`.
- Rechazo de audio no vocal: no genero texto en 102 archivos de silencio, ruido y tonos.
- Robusto frente a ruido rosa (10 dB y 0 dB) y reverberacion sintetica con degradacion moderada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No es multilingue: solo japones.

## Casos de uso

- Transcripcion de notas de voz en macOS o iOS: el modelo puede procesar grabaciones en japones localmente sin enviar audio a la nube, con un paquete de 474 MB adecuado para descargas de aplicacion.
- Subtitulado en tiempo real de contenido en japones: el modo streaming y la velocidad de 293x-361x tiempo real permiten transcripcion casi instantanea en un M5 Max, aunque se debe vigilar la perdida ocasional del inicio del clip.
- Aplicaciones de accesibilidad para personas sordas o con dificultades auditivas: transcripcion on-device de conversaciones en japones sin coste de inferencia en servidor.
- Procesamiento por lotes de archivos de audio largos: el modelo mantiene CER de 6,31% en grabaciones de 10 minutos, apto para pipelines de transcripcion masiva de podcasts o reuniones.
- Integracion en herramientas de productividad (dictado, busqueda en audio): el tamano reducido permite incluirlo en apps de escritorio sin inflar el instalador.
- Evaluacion comparativa de cuantizacion: util como referencia para equipos que estudian el trade-off entre tamano y precision en despliegues Core ML, gracias a los datos detallados de CER por condicion.

## Benchmarks y rendimiento

Resultados de CER (character error rate, estricto; menor es mejor) medidos con jacer 1.2.0 sobre el dataset asr-ja-bench v2.0, en Apple M5 Max con `cpuAndNeuralEngine`:

| Test set | Clips | INT8 | pal4 | Diferencia |
|---|---:|---:|---:|---:|
| JSUT | 5.000 | 5,13% | 5,18% | +0,04 |
| JVNV | 1.375 | 4,17% | 4,30% | +0,13 |
| FLEURS | 650 | 3,34% | 3,47% | +0,13 |
| **Global** | **7.025** | **4,54%** | **4,62%** | **+0,08** |

El CER global esta ponderado por duracion de audio (12,5 horas). El intervalo de confianza al 95% para la diferencia global es +0,04 a +0,13 puntos.

Condiciones mas dificiles (clips modificados de los mismos conjuntos):

| Condicion | Clips | INT8 | pal4 |
|---|---:|---:|---:|
| Ruido rosa, 10 dB | 300 | 3,80% | 3,89% |
| Ruido rosa, 0 dB | 300 | 5,01% | 5,23% |
| Reverberacion sintetica | 300 | 4,30% | 4,47% |
| Una persona hablando, 10 dB | 450 | 11,61% | 12,62% |
| Una persona hablando, 5 dB | 450 | 30,81% | 31,36% |
| Seis voces, 5 dB | 300 | 8,24% | 7,70% |
| Seis voces, 0 dB | 300 | 57,32% | 62,07% |
| Streaming, voz limpia | 600 | 4,66% | 4,91% |
| Grabaciones de 10 minutos | 5 | 5,56% | 6,31% |

Tamano y velocidad en M5 Max (dos ejecuciones):

| Build | Tamano | Velocidad |
|---|---:|---:|
| INT8 | 717 MB (684 MiB) | 256x y 336x tiempo real |
| pal4 | 474 MB (452 MiB) | 293x y 361x tiempo real |

## Requisitos de hardware

- Requiere Apple silicon (Mac con macOS 15 o superior, Swift 6 y el CLI `hf`).
- Tamano en disco: 474 MB (452 MiB); el repo completo ocupa 0,9 GB.
- Inferencia en Neural Engine y CPU mediante `cpuAndNeuralEngine`.
- No cabe en GPU consumer tipo NVIDIA: es un modelo Core ML exclusivo de Apple silicon.
- Opciones de despliegue: el runner Swift del repositorio Haas-ASR (commit `e8764a8`), compilado con `swift build -c release`.
- Velocidad medida en M5 Max: 293x-361x tiempo real (la velocidad varia entre ejecuciones).
- No se han medido velocidad, uso de memoria ni tiempo de primer arranque en iPhone.

## Comparativa con modelos similares

| Modelo | Tamano | Licencia | CER global | Plataforma | Notas |
|---|---:|---|---:|---|---|
| Haas-ja-v1.5-CoreML-pal4 | 474 MB | Apache 2.0 | 4,62% | Apple silicon (Core ML) | Conversion no oficial, 4 bits |
| Haas-ja-v1.5-CoreML (INT8 oficial) | 717 MB | Apache 2.0 | 4,54% | Apple silicon (Core ML) | Build oficial de Third Intelligence |
| Haas-ja-v1.5 (base NeMo) | no disponible | Apache 2.0 | no disponible en la informacion | NeMo / GPU | Modelo original sin cuantizar |

No se dispone de datos de otros modelos ASR japoneses en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Conversion no oficial: no ha sido revisada ni respaldada por Third Intelligence; para maxima precision conviene usar el build oficial.
- pal4 puede omitir una frase completa: en una de las cinco grabaciones de 10 minutos se perdieron dos pasajes largos que el INT8 conservo, y en streaming a veces pierde el inicio del clip.
- Con otras personas hablando cerca, ambos builds multiplican los errores y pueden devolver texto vacio (CER de 57,32% a 62,07% con seis voces a 0 dB).
- Los numeros principales cubren solo 3 de los 8 conjuntos de asr-ja-bench; no son comparables con los del modelo oficial completo.
- No se ha probado en TEDxJP-10K, SpeechBSD (dialogo), JVS (incluido whisper y falsetto) ni grabaciones de entornos ruidosos reales.
- No se han medido velocidad, memoria ni tiempo de primer arranque en iPhone.
- Licencia Apache 2.0 permite uso comercial, pero el componente ReDimNet2-B6 tiene licencia MIT y requiere respetar sus avisos.
- Solo japones; no apto para otros idiomas.
- El repo no incluye audio ni transcripciones de test, pero conviene verificar integridad con `shasum -a 256 -c SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rallat/Haas-ja-v1.5-CoreML-pal4
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Build oficial Core ML: https://huggingface.co/third-intelligence/Haas-ja-v1.5-CoreML
- Repositorio del convertidor: https://github.com/third-intelligence/Haas-ASR
- Red de hablante ReDimNet2: https://github.com/PalabraAI/redimnet2
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
