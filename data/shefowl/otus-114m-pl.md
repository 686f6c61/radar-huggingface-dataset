# shefowl/otus-114m-pl

## Resumen

Otus es un modelo de reconocimiento automático del habla (ASR) en streaming para polaco, desarrollado por el usuario shefowl. Se trata de un modelo de 114 millones de parámetros basado en arquitectura FastConformer con decodificador transducer (RNNT), derivado de los modelos de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi` y `stt_pl_fastconformer_hybrid_large_pc`. Su objetivo principal es la accesibilidad para personas sordas y con discapacidad auditiva, funcionando de forma totalmente offline en teléfonos de gama media de 2022.

El modelo destaca por su eficiencia: se ejecuta tres veces más rápido que el tiempo real en un solo núcleo de CPU Cortex-A78, con un paquete para móvil de 316 MB en int8 (incluyendo modelo de lenguaje) y un pico de RAM de 310 MB en un Samsung Galaxy A53. Ofrece cuatro niveles de latencia (80 ms, 160 ms, 560 ms y 1,12 s de look-ahead) a partir de los mismos pesos, y produce texto con mayúsculas y puntuación. Según la model card, supera a NVIDIA Nemotron 3.5 streaming (0,6B) en polaco con un error 2,0 veces menor y una quinta parte del tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador transducer (RNNT), cache-aware |
| Parametros totales | 114M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming con look-ahead configurable de 80 ms a 1,12 s) |
| Tipos de cuantizacion | int8 (paquete móvil de 316 MB con LM; 153 MB sin LM) |
| Idiomas soportados | Polaco (pl) |
| Licencia | CC BY 4.0 (pesos); parche Apache 2.0 |
| Formato de pesos | NeMo, ONNX (para sherpa-onnx) |

## Arquitectura y entrenamiento

Otus emplea una arquitectura FastConformer híbrida con decodificador transducer (RNNT) y mecanismo cache-aware, lo que permite reconocimiento en streaming con distintos niveles de look-ahead (80 ms, 160 ms, 560 ms y 1,12 s) utilizando los mismos pesos. El modelo parte de los checkpoints de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi` y `stt_pl_fastconformer_hybrid_large_pc`, y ha sido ajustado para polaco.

Los datos de entrenamiento incluyen los conjuntos `espnet/yodas3`, `espnet/yodas2`, `facebook/voxpopuli` y `facebook/multilingual_librispeech`. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye con un paquete ONNX optimizado para sherpa-onnx, con un modelo de lenguaje integrado que mejora la precisión frente a la decodificación greedy simple (WER medio de 21,3% con LM frente a 25,0% sin LM en 22 conjuntos de prueba).

## Capacidades

- Reconocimiento automático del habla en streaming para polaco con salida en mayúsculas y puntuada.
- Cuatro niveles de latencia configurables (80 ms, 160 ms, 560 ms, 1,12 s de look-ahead) desde los mismos pesos.
- Ejecución completamente offline en dispositivos móviles de gama media.
- Decodificación con modelo de lenguaje integrado o decodificación greedy simple.
- Inferencia en CPU con un factor de tiempo real de 0,33 en un núcleo Cortex-A78.
- Compatible con sherpa-onnx para despliegue en aplicaciones móviles.
- Orientado a aplicaciones de accesibilidad (subtitulado en vivo para personas sordas).
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en vivo para personas sordas y con discapacidad auditiva: el modelo muestra cada palabra aproximadamente medio segundo después de ser pronunciada, con un factor de tiempo real de 0,33 en un solo núcleo de CPU, lo que permite funcionar en teléfonos de gama media de 2022 sin conexión.
- Aplicaciones de accesibilidad en dispositivos de bajo coste: el paquete int8 de 316 MB con modelo de lenguaje incluido y un pico de RAM de 310 MB en un Galaxy A53 lo hacen viable en terminales económicos donde otros modelos no caben.
- Dictado médico en consulta: con un WER del 11,3% en dictado médico (ADMEDVOICE clinic), el modelo es adecuado para transcripción de notas clínicas en polaco en entornos sin conexión.
- Transcripción de entrevistas y conversaciones informales: con WER del 14,8% en entrevistas (SpokesMix) y del 21,5% en conversaciones de negocios (SpokesBiz talks), sirve para grabación y transcripción posterior de reuniones.
- Transcripción de contenido de YouTube en polaco: con un WER del 12,6% en YODAS held-out, es útil para generar subtítulos de vídeos en polaco de forma local.
- Reconocimiento en campo lejano (far field): con WER del 22,8% en FLEURS con sala simulada y del 24,1% en salas reales, puede emplearse en dispositivos tipo altavoz inteligente o micrófonos de sala.
- Integración en aplicaciones móviles mediante sherpa-onnx: el formato ONNX y la compatibilidad con sherpa-onnx permiten desplegar el modelo en apps Android/iOS sin dependencias de servidor.

## Benchmarks y rendimiento

La model card presenta resultados de WER (%) en 22 conjuntos de prueba, comparando con TinyASR, Nemotron 3.5 streaming, Unified ASR 0.6B y Vosk small pl. Se muestran los conjuntos más representativos:

| Conjunto de prueba | Otus | Otus sin LM | TinyASR (texto en vivo) | Nemotron 3.5 PL fine-tune | Nemotron 3.5 | Unified ASR 0.6B | Vosk small pl |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLEURS (lectura) | 8,7 | 12,8 | 7,4 | 13,6 | 18,6 | 9,7 | 20,2 |
| AZON read | 9,1 | 12,3 | 5,2 | 8,3 | 10,9 | 7,7 | 49,9 |
| Clarin mobile | 11,3 | 13,9 | 9,0 | 16,9 | 25,8 | 14,7 | 27,2 |
| ADMEDVOICE clinic | 11,3 | 17,3 | 15,2 | 13,6 | 26,4 | 22,5 | 45,5 |
| ADMEDVOICE online | 11,8 | 18,3 | 14,6 | 16,7 | 29,4 | 21,7 | 40,1 |
| SpokesMix | 14,8 | 15,8 | 17,2 | 21,3 | 27,8 | 17,5 | 26,7 |
| SpokesBiz talks | 21,5 | 23,7 | 21,6 | 28,6 | 45,6 | 29,9 | 44,2 |
| SpokesBiz other | 18,3 | 19,9 | 20,7 | 28,5 | 37,9 | 23,3 | 38,6 |
| AZON spontaneous | 11,1 | 12,7 | 13,4 | 19,2 | 22,3 | 13,3 | 25,4 |
| LUNA | 20,4 | 23,0 | 25,4 | 29,3 | 50,0 | 29,6 | 44,8 |
| DiaBiz (teléfono) | 48,7 | 49,8 | 51,9 | 56,6 | 74,6 | 56,7 | 66,2 |
| YODAS held-out | 12,6 | 14,2 | 13,1 | 18,5 | 33,5 | 18,4 | 35,9 |
| FLEURS, sala simulada | 22,8 | 28,5 | 18,9 | 30,3 | 45,8 | 29,8 | 68,3 |
| ADMEDVOICE, sala simulada | 23,7 | 30,8 | 25,0 | 26,6 | 45,5 | 36,7 | 75,0 |
| Clarin, sala simulada | 22,2 | 26,2 | 19,3 | 31,7 | 53,3 | 34,4 | 64,7 |
| SpokesBiz, sala simulada | 32,1 | 34,0 | 32,3 | 41,8 | 65,5 | 45,3 | 75,5 |
| FLEURS, salas reales | 24,1 | 31,7 | 22,0 | 34,9 | 53,8 | 35,4 | 69,8 |
| ADMEDVOICE, salas reales | 26,2 | 33,0 | 27,6 | 31,4 | 50,5 | 40,5 | 76,0 |
| SpokesBiz, salas reales | 35,9 | 37,5 | 35,0 | 46,2 | 69,0 | 47,9 | 78,4 |
| SpokesMix, salas reales | 22,9 | 24,7 | 24,3 | 31,8 | 51,1 | 29,5 | 59,6 |
| Laptop speaker → Pixel, 2 m | 45,6 | 51,6 | 44,9 | 55,3 | 74,1 | 79,4 | 99,9 |
| **Media de 22 conjuntos** | **21,3** | 25,0 | 21,8 | 28,2 | 42,7 | 30,1 | 52,9 |

Además, la model card indica que entre el 86% y el 94% de los enunciados siguen siendo comprensibles para un lector en cinco dominios (evaluación con juez LLM ciego, 300 enunciados por dominio), y como máximo un 3% se pierden por completo.

## Requisitos de hardware

- VRAM/RAM para inferencia: pico de 310 MB de RAM en un Samsung Galaxy A53 con el paquete int8 de 316 MB (incluyendo LM); 153 MB sin LM.
- GPU recomendadas: no aplica para el caso principal (diseñado para CPU móvil). No se especifican requisitos de GPU.
- Cabe en GPU consumer: sí, por tamaño (114M parámetros), aunque el objetivo declarado es ejecución en CPU.
- Opciones de despliegue: sherpa-onnx (paquete ONNX), NeMo (formato original).
- Latencia y throughput: factor de tiempo real de 0,33 en un solo núcleo Cortex-A78; latencia de texto de aproximadamente 560 ms con el ajuste por defecto, configurable entre 80 ms y 1,12 s de look-ahead.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en móvil | Licencia | WER medio (22 sets) | Notas |
|---|---|---|---|---|---|
| Otus | 114M | 316 MB int8 con LM (153 MB sin LM) | CC BY 4.0 (pesos), Apache 2.0 (parche) | 21,3 | Streaming, 4 niveles de latencia, offline |
| TinyASR (pl-cs-sk) | ~60M | 30 MiB INT4 gzip | GPL-3.0 (código y pesos) | 21,8 (texto en vivo) | Mejor en lectura, 5-10 veces más pequeño; peor en dictado médico |
| Nemotron 3.5 streaming | 600M | No disponible | Licencia NVIDIA | 42,7 | Base del fine-tune; mayor tamaño y peor WER en polaco |
| Unified ASR 0.6B | 0,6B | No disponible | No disponible | 30,1 | — |
| Vosk small pl | No disponible | No disponible | No disponible | 52,9 | — |

Según la model card, Otus y TinyASR están aproximadamente a la par en la media de los 22 conjuntos; TinyASR es claramente mejor en habla leída y entre 5 y 10 veces más pequeño en disco, mientras que Otus es mejor en dictado médico (3-4 puntos) y conversación informal, y consume menos CPU en subtitulado en vivo. La licencia CC BY 4.0 de Otus permite uso en aplicaciones cerradas y comerciales, a diferencia de la GPL-3.0 de TinyASR.

## Limitaciones y advertencias

- El modelo solo soporta polaco; no está entrenado para otros idiomas.
- El WER en llamadas telefónicas es alto (48,7% en DiaBiz), lo que limita su uso en ese dominio.
- El rendimiento en campo lejano (salas reales y simuladas) es notablemente peor que en habla cercana (WER de 22% a 36% frente a 8,7% en FLEURS).
- La licencia CC BY 4.0 exige atribución; el parche asociado es Apache 2.0.
- La model card no detalla sesgos conocidos ni riesgos de alucinación específicos del modelo.
- El modelo está orientado a streaming y latencia baja; para transcripción offline de alta precisión podrían existir alternativas con menor WER.
- No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shefowl/otus-114m-pl
- Modelo base (inglés): https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Modelo base (polaco): https://huggingface.co/nvidia/stt_pl_fastconformer_hybrid_large_pc
- Datasets: https://huggingface.co/datasets/espnet/yodas3, https://huggingface.co/datasets/espnet/yodas2, https://huggingface.co/datasets/facebook/voxpopuli, https://huggingface.co/datasets/facebook/multilingual_librispeech
- sherpa-onnx: no se proporciona enlace en la información disponible.
