# piyazon/zipformer-basque-streaming-medium

## Resumen
`zipformer-basque-streaming-medium` es un modelo de reconocimiento automático del habla (ASR) en euskara desarrollado por el usuario piyazon. Se trata de un transductor Zipformer en streaming de 66 millones de parámetros, entrenado desde cero con icefall sobre 743 horas de audio en euskara y exportado a ONNX para su uso con sherpa-onnx. El modelo transcribe voz en tiempo real con un retardo de 320 o 640 ms, funcionando en CPU convencional o en dispositivos móviles sin necesidad de servidor.

Su relevancia radica en cubrir una lengua de bajos recursos como el euskara con un modelo ligero, ejecutable en local y con resultados competitivos: 3,39 % de WER en Common Voice 28.0 (test filtrado) y 4,05 % en el corpus del Parlamento Vasco, en modo streaming con cuantización int8. El repositorio incluye no solo los pesos ONNX, sino también los pesos PyTorch promediados, checkpoints por época, TensorBoard y los scripts de construcción de datos, lo que facilita la reproducibilidad y el entrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (RNNT), streaming con 128 frames de contexto izquierdo |
| Parametros totales | 66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo; chunks de 320 ms o 640 ms |
| Tipos de cuantizacion | int8 (encoder y joiner en int8, decoder en fp32) y fp32 |
| Idiomas soportados | euskara (eu) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (sherpa-onnx); pesos PyTorch promediados y checkpoints incluidos en el repo |

## Arquitectura y entrenamiento
El modelo es un transductor Zipformer (RNNT) entrenado con icefall y k2. La arquitectura Zipformer es una variante eficiente del encoder conformer orientada a ASR en streaming, con atención y convoluciones dispuestas en bloques con reducción progresiva de resolución temporal. El modelo trabaja con un contexto izquierdo de 128 frames y produce transcripciones incrementales con chunks de 320 o 640 ms, lo que permite decodificación en tiempo real.

El entrenamiento se realizó desde cero sobre 743 horas de audio en euskara, combinando el corpus del Parlamento Vasco y OpenSLR 76 (limpiados en el dataset `piyazon/basque-asr-clean`) junto con Common Voice 28.0. El repositorio incluye los pesos PyTorch promediados, checkpoints de cada segunda época, TensorBoard y los scripts de preparación de datos, de modo que el entrenamiento puede reproducirse o continuarse. La exportación a ONNX está pensada para sherpa-onnx, con versiones int8 y fp32 del encoder y el joiner.

## Capacidades
- Reconocimiento de voz en streaming en euskara con latencia de 320 o 640 ms.
- Decodificación con modified beam search y greedy search.
- Ejecución en CPU y en dispositivos móviles Android (11 o superior) sin conexión a servidor.
- Inferencia en Python y C++ mediante sherpa-onnx.
- Demo web local y demo en navegador (Hugging Face Space) con ejecución en el dispositivo del usuario.
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso
- Subtitulado en directo de sesiones parlamentarias: el modelo transcribe discursos en euskara con chunks de 320 ms, adecuado para el registro de actas y la accesibilidad en directo.
- Aplicaciones Android offline de dictado: el APK incluido en el repositorio permite dictar en euskara sin conexión en Android 11 o superior, gracias a su tamaño de 66 M de parámetros y su ejecución en CPU.
- Asistentes de voz locales para euskara: integración en asistentes embebidos o de escritorio que necesiten ASR en tiempo real sin enviar audio a la nube.
- Transcripción de grabaciones de reuniones y entrevistas: el modo streaming con beam search permite procesar audio largo de forma incremental con errores de carácter bajos (CER de 0,84 % en Common Voice).
- Investigación en ASR de bajos recursos: el repositorio ofrece receta de entrenamiento, checkpoints y TensorBoard para reproducir o continuar el entrenamiento con nuevos datos en euskara.
- Evaluación y benchmarking de ASR en euskara: los scripts y conjuntos de test incluidos (Common Voice, Parlamento, OpenSLR 76) permiten comparar variantes de cuantización y decodificación en condiciones controladas.
- Sistemas de accesibilidad en aulas o conferencias: transcripción en tiempo real en portátiles sin GPU, con latencia de 640 ms y decodificación greedy si se prioriza velocidad.

## Benchmarks y rendimiento
Resultados declarados por el autor (WER / CER en %, streaming, 128 frames de contexto izquierdo):

| Modelo | Chunk | Decodificacion | Common Voice (`test_cv`) | Parliament (`test_parl`) | OpenSLR 76 (`test_oslr`) |
|---|---|---|---|---|---|
| ONNX int8 | 320 ms | modified beam search | 3,39 / 0,84 | 4,05 / 1,40 | 11,48 / 2,79 |
| ONNX int8 | 320 ms | greedy search | 3,47 / 0,88 | 4,21 / 1,47 | 11,69 / 2,89 |
| ONNX int8 | 640 ms | modified beam search | 3,20 / 0,78 | 4,27 / 1,53 | 11,43 / 2,71 |
| ONNX int8 | 640 ms | greedy search | 3,28 / 0,81 | 4,33 / 1,55 | 11,51 / 2,84 |
| ONNX fp32 | 320 ms | modified beam search | 3,39 / 0,83 | 4,09 / 1,41 | 11,51 / 2,79 |
| ONNX fp32 | 640 ms | modified beam search | 3,19 / 0,78 | 4,24 / 1,50 | 11,38 / 2,70 |

Los conjuntos de test tienen 14.683 / 1.471 / 508 clips (25,0 / 2,7 / 1,0 h). Los hablantes y frases de Common Voice y OpenSLR no están en entrenamiento; en Parliament, los hablantes de test sí lo están (split oficial), por lo que `test_parl` no mide voces nuevas. Los resultados ONNX provienen de sherpa-onnx 2.0.3 con 0,48 + 0,02 × chunk s de silencio tras cada clip. OpenSLR 76 contiene frases leídas con nombres y palabras raras, con solo 8,6 h en entrenamiento, y la mayoría de los errores son de una o dos letras dentro de una palabra.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 66 M de parámetros; en fp32 ocupa aproximadamente 264 MB de pesos y en int8 alrededor de 66 MB, por lo que la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU convencional y en dispositivos móviles Android 11 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (incluso integradas), aunque el caso de uso principal es CPU y móvil.
- Opciones de despliegue: sherpa-onnx (Python y C++), APK Android, demo web local y Hugging Face Space con ejecución en el dispositivo.
- Latencia y throughput: retardo de 320 o 640 ms según el chunk configurado; no se han publicado cifras de throughput en la información disponible.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos de ASR en euskara en la información disponible. El modelo reporta resultados en Common Voice 28.0 (test filtrado), Parlamento Vasco y OpenSLR 76, pero no incluye tablas comparativas frente a alternativas como Whisper o wav2vec2 en euskara.

## Limitaciones y advertencias
- Solo soporta euskara; no es multilingüe.
- El conjunto `test_parl` comparte hablantes con el entrenamiento (split oficial), por lo que su WER de 4,05 % no refleja el rendimiento con voces nuevas.
- OpenSLR 76 presenta un WER de 11,48 %, sensiblemente peor que los otros conjuntos, debido a nombres propios y palabras raras con solo 8,6 h de entrenamiento.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar el uso comercial en productos propietarios.
- Al ser un modelo de 66 M de parámetros y streaming, no ofrece corrección de contexto global ni puntuación avanzada; la calidad depende del chunk y del decodificador elegidos.
- No se han publicado datos de sesgos ni de robustez ante acentos, ruido o audio telefónico en la información disponible.
- El modelo no incluye detección de hablante ni segmentación diarizada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/piyazon/zipformer-basque-streaming-medium
- Demo en navegador: https://huggingface.co/spaces/piyazon/Basque-ASR-Speech-to-Text
- APK Android: https://github.com/Alimjoo/basque-streaming-asr/releases
- Código en GitHub: https://github.com/Alimjoo/basque-streaming-asr
- Dataset de entrenamiento: https://huggingface.co/datasets/piyazon/basque-asr-clean
- Dataset del Parlamento Vasco: https://huggingface.co/datasets/gttsehu/basque_parliament_1
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- icefall: https://github.com/k2-fsa/icefall
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Apoyo al autor: https://ko-fi.com/piyazon
