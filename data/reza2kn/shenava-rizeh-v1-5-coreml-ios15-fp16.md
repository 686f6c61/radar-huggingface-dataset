# Reza2kn/Shenava-Rizeh-v1.5-CoreML-iOS15-fp16

## Resumen

Shenava-Rizeh-v1.5-CoreML-iOS15-fp16 es una exportación a Core ML del modelo de reconocimiento automático del habla Shenava Rizeh v1.5, desarrollado por Reza2kn. Se trata de un sistema de ASR en streaming basado en arquitectura Zipformer con transducer RNN-T, optimizado para ejecutarse en dispositivo (on-device) en iOS 15+ y macOS 12+. El modelo está especializado en persa (farsi) e inglés, y su propósito es ofrecer subtitulado en vivo de baja latencia sin depender de servidores externos.

La exportación utiliza el formato NeuralNetwork de Core ML con pesos en fp16, con un tamaño de 109 MB para el encoder. Cada llamada al encoder consume 320 ms de audio y devuelve 8 frames, con una ventana de atención retrospectiva de hasta 128 frames (2,56 s) y cachés explícitas como entradas y salidas. Es importante señalar que esta versión no es compatible directamente con el archivo v1.0, que era CTC con pasos de 170 ms; v1.5 es un transducer RNN-T que requiere un bucle decoder/joiner adicional.

El modelo hereda la licencia GPL-3.0 de tinyasr y está pensado para aplicaciones de dictado, subtitulado y asistentes de voz en ecosistema Apple, con la particularidad de que el runtime Core ML fp16 aún no se ha ejecutado en hardware Apple según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer con transducer RNN-T (encoder streaming cache-aware) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | atención retrospectiva de hasta 128 frames (2,56 s); paso de 320 ms por llamada al encoder |
| Tipos de cuantización | fp16 (NeuralNetwork), int8 (NeuralNetwork), int4 en bloques de 32 (ML Program, iOS 18+) |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | Core ML: .mlmodel (NeuralNetwork) y .mlpackage (ML Program) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Zipformer con transducer RNN-T, diseñada para reconocimiento de voz en streaming. El encoder procesa bloques de 45 frames de features fbank de 80 dimensiones (kaldi fbank) con un avance de 32 frames y un solapamiento de 13 frames requerido por el subsampling. Cada paso produce 8 frames de salida de 512 dimensiones. La atención mira hacia atrás hasta 128 frames (2,56 s) y todas las cachés (92 en total) son entradas y salidas explícitas del grafo, lo que permite un estado completamente determinista entre pasos.

El decoder es un predictor que toma los últimos 2 tokens (contexto inicial `[0, 0]`) y produce un vector de 512 dimensiones. El joiner combina la salida del encoder (1, 512) con la del decoder (1, 512) para generar logits sobre un vocabulario de 2080 tokens. El proceso de decodificación es greedy RNN-T con blank = 0, y se enmascaran los ids 32–1055 correspondientes al bloque inglés. Los números se emiten en dígitos persas y la puntuación está incluida (texto estilo teacher), por lo que no se requiere ITN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que los números de streaming provienen del mismo grafo ONNX en sherpa-onnx y que el grafo PyTorch trazado reproduce exactamente los tokens de onnxruntime.

## Capacidades

- Reconocimiento automático del habla en streaming con pasos de 320 ms.
- Subtitulado en vivo de baja latencia para persa e inglés.
- Decodificación greedy RNN-T con beam 4 en las evaluaciones reportadas.
- Manejo de features fbank de 80 dimensiones (kaldi fbank) con configuraciones específicas.
- Emisión de números en dígitos persas y puntuación incluida sin necesidad de ITN.
- Enmascaramiento del bloque inglés (ids 32–1055) para forzar salida en persa.
- Ejecución on-device en iOS 15+ y macOS 12+ mediante Core ML.
- Soporte de caches explícitas para streaming determinista entre pasos.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en vivo en aplicaciones iOS: el modelo consume 320 ms de audio por paso y devuelve 8 frames, lo que permite generar subtítulos con latencia baja directamente en el dispositivo sin conexión a servidores.
- Dictado por voz en apps de productividad: con 109 MB en fp16 (o 56 MB en int8), el encoder cabe en el almacenamiento de una app iOS y puede transcribir dictados en persa con puntuación incluida.
- Asistentes de voz offline: al ejecutarse on-device con Core ML, permite construir asistentes que funcionan sin red y preservan la privacidad del audio del usuario.
- Transcripción de reuniones en macOS: la ventana de atención de 2,56 s y el streaming por chunks permiten transcribir audio continuo en tiempo real en equipos de escritorio Apple.
- Accesibilidad para personas con discapacidad auditiva: subtitulado en directo de conversaciones presenciales en persa mediante el micrófono del dispositivo.
- Aplicaciones de notas de voz con búsqueda: la salida con puntuación y dígitos persas facilita indexar y buscar transcripciones sin postprocesado adicional.
- Prototipado en sherpa-onnx: el mismo grafo ONNX permite validar el comportamiento del modelo antes de desplegar la versión Core ML en hardware Apple.

## Benchmarks y rendimiento

Resultados de precisión reportados en la model card (mitad EVEN de golden-6669 + FLEURS, 2.758 clips, sin LM, TT oficial, beam 4):

| Modo | TT |
|---|---|
| Offline (utterance completa) | 4,35 |
| Streaming, chunks de 320 ms (esta exportación) | 5,31 |
| Streaming, chunks de 640 ms (re-exportación) | 5,19 |
| Streaming, chunks de 320 ms, int8 ONNX | 5,32 |

Rendimiento de runtime en M2 (ms por paso de 320 ms de audio, CPU / GPU / ALL):

| Archivo | Formato | Tamaño | Error vs onnxruntime fp32 | Tokens idénticos | M2 CPU / GPU / ALL |
|---|---|---|---|---|---|
| encoder fp16 | NeuralNetwork, iOS 15+ | 109 MB | 0,08 % | 8/8 | 15,6 / 16,4 / 16,5 |
| encoder int8 | NeuralNetwork, iOS 15+ | 56 MB | 1,5 % | 8/8 | 16,0 / 16,7 / 16,7 |
| encoder int4 | ML Program, iOS 18+ | 34 MB | ver nota | n/a | 7,4 / 18,8 / 18,5 |

Nota int4: en M2 reproduce un modelo PyTorch con los mismos pesos int4 con un error inferior al 0,1 %; su TT en streaming en la mitad de evaluación es 5,37 frente a 5,31 para fp32.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el encoder fp16 ocupa 109 MB, el int8 56 MB y el int4 34 MB en almacenamiento/dispositivo.
- GPU recomendadas: hardware Apple con soporte Core ML (iOS 15+ / macOS 12+ para NeuralNetwork; iOS 18+ para ML Program int4).
- Cabe en dispositivos consumer Apple: sí, dado el tamaño reducido (34–109 MB según cuantización).
- Opciones de despliegue: Core ML en iOS/macOS; el grafo ONNX equivalente puede ejecutarse en sherpa-onnx.
- Latencia y throughput: en M2, 15,6 ms por paso de 320 ms en CPU (fp16), 16,0 ms (int8) y 7,4 ms (int4 en CPU). El runtime Core ML fp16 no se ha ejecutado aún en hardware Apple según la model card; se recomienda ejecutar `run_coreml_stream.py` una vez en un Mac para verificar `token match: True`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava-Rizeh-v1.5-CoreML-iOS15-fp16 | Zipformer RNN-T | fa, en | 320 ms por paso, 2,56 s de atención | GPL-3.0 | Core ML, ONNX |
| Shenava-Rizeh-v1.5 (base) | Zipformer RNN-T | fa, en | no disponible | no disponible | Hugging Face |
| Shenava-Rizeh-v1.0 | CTC | fa, en | 170 ms por paso | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- El runtime Core ML fp16 no se ha ejecutado aún en hardware Apple; la validación de tokens idénticos está pendiente de confirmar en un Mac.
- No es un reemplazo directo del archivo v1.0: v1.5 es RNN-T y requiere un bucle decoder/joiner adicional.
- La licencia GPL-3.0 impone restricciones para uso comercial y obliga a distribuir el código fuente derivado bajo la misma licencia.
- El modelo está especializado en persa e inglés; no se reportan capacidades para otros idiomas.
- El enmascaramiento de ids 32–1055 fuerza la salida en persa y limita la transcripción en inglés en el modo por defecto.
- Los resultados de streaming provienen del grafo ONNX, no del runtime Core ML en hardware Apple.
- Riesgo de alucinación y errores en condiciones de audio ruidoso no cuantificado en la información disponible.
- La decodificación greedy sin LM puede producir errores en palabras poco frecuentes o nombres propios.
- El formato NeuralNetwork no soporta int4 por bloques; para int4 se requiere iOS 18 y ML Program.

## Enlaces

- Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-CoreML-iOS15-fp16
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Paquete fp16 previo: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-CoreML-fp16
- Repositorio tinyasr (origen de la licencia): no disponible
