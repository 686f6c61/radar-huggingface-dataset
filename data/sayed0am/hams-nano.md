# sayed0am/hams-nano

## Resumen

hams-nano es un modelo de reconocimiento automático del habla (ASR) en árabe de tipo streaming, desarrollado por el usuario sayed0am y publicado bajo licencia Apache 2.0. Se trata de un modelo compacto de 5,5 millones de parámetros basado en un transductor Zipformer, pensado para ejecutarse de forma totalmente offline en hardware de borde como el ESP32-S3 o dispositivos IoT similares. Con solo 6 MB en cuantización int8, su objetivo principal es ofrecer transcripción en tiempo real con una huella de memoria mínima.

El modelo está entrenado sobre 974 horas de audio, combinando voz estándar moderna y dialectos (golfo, iraquí y yemení), con etiquetas generadas automáticamente por TinyASR como modelo profesor. Es una versión de investigación temprana que sacrifica precisión frente a modelos más grandes a cambio de una eficiencia extrema: declara un WER del 17,97 % en FLEURS árabe (egipcio) y del 47,1 % en SADA, el conjunto de habla televisiva saudí. Es relevante porque demuestra que un transductor de 5,5 M de parámetros puede ejecutarse por debajo del tiempo real en un microcontrolador con 8 MB de PSRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer en streaming |
| Parametros totales | 5.541.178 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 2,56 s en bloques de 320 ms |
| Tipos de cuantizacion | float32 (22 MB) e int8 (6 MB), con tensor de escala por canal de salida |
| Idiomas soportados | arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

hams-nano implementa un transductor Zipformer en streaming siguiendo la receta del modelo sanoASR-5M para el toolkit icefall. La entrada de audio son ficheros WAV de 16 kHz mono a 16 bits, procesados en tramas de 320 ms con 2,56 s de contexto izquierdo. La decodificación es voraz (greedy), sin modelo de lenguaje, y utiliza un vocabulario SentencePiece de 500 piezas. El modelo se entrenó desde cero durante 30 épocas en una sola RTX 4090; los pesos publicados son la media de las épocas 26 a 30.

Las etiquetas de entrenamiento (974 horas en total) proceden de la transcripción automática con TinyASR del audio de YouTube de YODAS v3 (325 horas de árabe estándar moderno), MASC-Arabic y FLEURS. Solo se conservó un clip cuando la transcripción de TinyASR y el subtítulo original diferían en un 15 % de caracteres o menos. No se usaron pesos de TinyASR, únicamente sus etiquetas, por lo que se cita como profesor y no como modelo base. Los datos combinan árabe estándar moderno, golfo, iraquí y yemení; la recitación del Corán se limitó aproximadamente al 10 % del audio de YouTube en árabe estándar.

## Capacidades

- Reconocimiento automático del habla en árabe con streaming en tiempo real por bloques de 320 ms.
- Funciona offline en microcontroladores ESP32-S3 y sistemas de borde con PSRAM.
- Compatible con cuantización int8 de 6 MB para despliegue en memoria muy reducida.
- Vocabulario de 500 piezas SentencePiece optimizado para árabe.
- Soporte de transcripción por lotes mediante `transcribe.py` en numpy.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No incluye puntuación, diacríticos ni normalización numérica (los números se deletrean).

## Casos de uso

- Dispositivos IoT con micrófono: transcripción local de comandos de voz y notas de voz en un ESP32-S3 sin conexión a la nube, aprovechando que el modelo cabe en 5,8 MB de PSRAM y procesa 320 ms de audio en 184-196 ms.
- Asistentes de voz para dispositivos de bajo consumo: integración en wearables o electrodomésticos inteligentes que requieran detección y transcripción en tiempo real sin depender de servidores externos.
- Evaluación de modelos de ASR de borde: referencia reproducible para comparar arquitecturas Zipformer diminutas en despliegues TinyML, midiendo WER y latencia en hardware concreto.
- Prototipado de pipelines de transcripción offline: sustitución de servicios en la nube en entornos con privacidad estricta o sin conectividad en aplicaciones de voz en árabe.
- Transcripción de medios en investigación lingüística: transcripción rápida y local de grabaciones de FLEURS o corpus similares para experimentos de comparación.
- SDK embebido en Colombia... no disponible (limitado a árabe).

## Benchmarks y rendimiento

| Conjunto de prueba | Pesos | WER | CER |
|---|---|---|---|
| FLEURS Arabic (ar_eg), 428 clips | float32 | 18,11 % | 7,45 % |
| FLEURS Arabic (ar_eg) | int8 | 17,97 % | 7,46 % |
| SADA (habla televisiva saudí), 6.189 clips | float32 | 47,09 % | 24,17 % |
| SADA | int8 | 47,12 % | 24,25 % |

Además, el autor indica que el modelo profesor TinyASR obtuvo un 5,4 % de WER en FLEURS y un 25,6 % en SADA en sus pruebas. La normalización de texto sigue la del Open Universal Arabic ASR Leaderboard (elimina puntuación y diacríticos, unifica formas de hamza). FLEURS no es un dominio completamente no visto: su split de entrenamiento (5,8 h) formó parte de los datos de entrenamiento; SADA no se usó nunca en entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en GPU; en CPU apenas unos pocos MB; en int8 ocupa 5,8 MB en PSRAM.
- GPU recomendadas: una RTX 4090 es suficiente sobradamente (fue usada para entrenar); en inferencia cualquier GPU moderna o CPU resulta más que suficiente.
- GPU de consumo: cabe en cualquier GPU de consumo, y el objetivo principal es ejecutarse en un ESP32-S3 de 240 MHz con dos núcleos y 8 MB de PSRAM octal.
- Despliegue: `transcribe.py` en numpy para escritorio; no hay exportación a ONNX ni soporte en `transformers`. El motor Rust para ESP32-S3 no está publicado.
- Latencia y throughput: en ESP32-S3, 184 ms de media y 196 ms como máximo por cada 320 ms de audio (más rápido que el tiempo real); leyendo los pesos desde flash, 297 ms por 320 ms. No hay datos de latencia en GPU o CPU convencional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS ar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hams-nano | 5,5 M | Streaming, 2,56 s de contexto izquierdo | 18,11 % (float32) / 17,97 % (int8) | Apache 2.0 | Hugging Face |
| TinyASR (TelegramMessenger) | No disponible | No disponible | 5,4 % (según pruebas del autor) | No disponible | Hugging Face |
| sanoASR-5M (ampixa) | ~5 M | No disponible | No disponible | No disponible | Hugging Face |

No hay más modelos comparables con datos públicos en la información proporcionada.

## Limitaciones y advertencias

- Los dialectos son el punto débil: en SADA, el modelo falla casi la mitad de las palabras y devuelve texto vacío en aproximadamente un 6 % de los clips. El egipcio, levante y magrebí no se seleccionaron específicamente ni se probaron por separado.
- No se entrenó con ruido de fondo añadido (el entrenamiento era inestable con él); la precisión en entornos ruidosos no está medida.
- La salida no incluye puntuación ni diacríticos; los números se deletrean.
- Hereda los errores del modelo profesor: las etiquetas fueron generadas automáticamente por TinyASR y ninguna se revisó a oído.
- El habla religiosa está sobrerrepresentada (la recitación del Corán se limitó en torno al 10 % del audio de YouTube en árabe estándar).
- No debe usarse en aplicaciones donde un error pueda causar daños (medicina, derecho, seguridad).
- El uso en vivo con micrófono no se ha probado; solo se midió un clip grabado.
- La prueba en ESP32-S3 usó un motor Rust propio del autor que no está publicado; un ESP32 sin PSRAM no puede cargar el modelo.
- No hay exportación a ONNX ni carga con `transformers`, lo que limita su integración en pipelines estándar.

## Enlaces

- [Hugging Face: sayed0am/hams-nano](https://huggingface.co/sayed0am/hams-nano)
- [TinyASR (modelo profesor)](https://huggingface.co/TelegramMessenger/TinyASR)
- [sanoASR-5M (receta base)](https://huggingface.co/ampixa/sanoasr)
- [icefall (toolkit de entrenamiento)](https://github.com/k2-fsa/icefall)
- [Dataset: oddadmix/yodas-v3-ar-labeled](https://huggingface.co/datasets/oddadmix/yodas-v3-ar-labeled)
- [Dataset: MohamedRashad/MASC-Arabic](https://huggingface.co/datasets/MohamedRashad/MASC-Arabic)
- [Dataset: google/fleurs](https://huggingface.co/datasets/google/fleurs)
