# Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16

## Resumen

Shenava-Rizeh-v1.6-CoreML-iOS15-fp16 es una exportación a Core ML del modelo de reconocimiento automático del habla (ASR) Shenava Rizeh v1.6, desarrollado por Reza2kn. Se trata de un sistema de transcripción en streaming pensado para subtitulado en vivo sobre iOS 15+ y macOS 12+, empaquetado en formato NeuralNetwork con pesos fp16 y optimizado para ejecutarse en el Neural Engine de los dispositivos Apple. El modelo base es un sistema ASR de tipo transducer (RNN-T) con encoder Zipformer, especializado en persa (farsi) con soporte adicional de inglés.

El modelo resuelve el problema de la transcripción de voz en tiempo real en dispositivos móviles sin conexión a la nube: cada llamada al encoder procesa 320 ms de audio y devuelve 8 frames, con una ventana de atención retrospectiva de 2,56 s y caches explícitas de entrada y salida que permiten mantener el estado entre pasos. Esto lo hace adecuado para aplicaciones de dictado, subtitulado y asistentes de voz en el ecosistema Apple.

La relevancia actual radica en su carácter de exportación "cache-aware" a Core ML, con variantes de cuantización fp16 (114 MB), int8 (58 MB) e int4 (35 MB) que mantienen tokens idénticos a la referencia ONNX en pruebas sobre un M2. La licencia es GPL-3.0, heredada de tinyasr, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T) con encoder Zipformer, cache-aware para streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 320 ms por paso; atención retrospectiva de 2,56 s |
| Tipos de cuantizacion | fp16 (114 MB), int8 (58 MB), int4 en bloques de 32 (35 MB, solo iOS 18+) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | Core ML `.mlmodel` (NeuralNetwork) y `.mlpackage`; repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transducer de reconocimiento del habla, compuesto por un encoder Zipformer, un decoder y un joiner (predictor). La exportación a Core ML emplea el formato NeuralNetwork con pesos fp16 y está diseñada para streaming: cada paso del encoder consume 320 ms de audio y produce 8 frames, con una atención que mira hacia atrás 2,56 s y con todas las caches expuestas como entradas y salidas explícitas del grafo. El decoder y el joiner (`*_ios15_fp16.mlmodel`) son compartidos por las tres variantes de encoder (fp16, int8 e int4).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la precisión se evalúa con el grafo ONNX de streaming idéntico, que obtiene un TT (tasa de error de transcripción) de 5,24 en fp32, 5,25 en int8 y 5,34 en int4 sobre la mitad reservada, sin modelo de lenguaje. La versión v1.5 obtuvo 5,31 / 5,32 / 5,22 en las mismas condiciones. En velocidad, v1.5 medía unos 16 ms por paso en un M2 con fp16, y el grafo es el mismo.

## Capacidades

- Reconocimiento automático del habla en streaming para persa (farsi) e inglés.
- Transcripción en vivo con latencia de paso de 320 ms de audio y salida de 8 frames por llamada.
- Decodificación greedy RNN-T con contexto de los últimos 2 tokens y enmascaramiento de ids 32–1055.
- Procesamiento de características de audio tipo kaldi fbank de 80 dimensiones.
- Funcionamiento offline en dispositivo, sin dependencia de servicios en la nube.
- Exportación con caches explícitas que permiten mantener el estado entre pasos de streaming.
- Variantes de cuantización para distintos presupuestos de memoria y versiones de sistema operativo.

## Casos de uso

- Subtitulado en vivo en aplicaciones iOS: el modelo procesa audio en pasos de 320 ms y puede generar subtítulos en tiempo real en apps de reuniones o videollamadas, gracias a su diseño de streaming con caches persistentes.
- Dictado por voz en movilidad: integrado en un teclado o app de notas, permite transcribir voz a texto en persa e inglés sin conexión, con un tamaño de 58 MB en int8 que cabe holgadamente en el almacenamiento de un iPhone.
- Asistentes de voz para persa: aplicaciones de comandos por voz que necesitan reconocimiento de habla de baja latencia y funcionamiento offline en dispositivos Apple.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en directo de conversaciones presenciales mediante el micrófono del dispositivo, con la ventaja de no enviar audio a servidores externos.
- Transcripción de reuniones en macOS: uso del modelo en una app de escritorio para macOS 12+ que captura audio del sistema y produce actas en tiempo real, aprovechando la variante fp16 de 114 MB para mayor precisión.
- Integración en pipelines de diarización: combinado con Shenava-Rizeh-v1.6-Diarization (3,5 M de parámetros sobre este encoder), permite identificar quién habla y qué dice en grabaciones o reuniones.
- Prototipado de aplicaciones de voz en el ecosistema Apple: los scripts `run_coreml_stream.py` y `reference/` permiten validar la integración en Mac antes de desplegar en iOS.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 | int4 |
|---|---|---|---|
| TT (mitad reservada, sin LM) | 5,24 | 5,25 | 5,34 |
| Tamano del encoder | no disponible | 58 MB | 35 MB |
| Latencia por paso (M2, fp16) | ~16 ms (v1.5, mismo grafo) | no disponible | no disponible |

La model card indica que los tokens son idénticos a onnxruntime en las tres variantes, verificado sobre un M2. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/almacenamiento: encoder fp16 de 114 MB, int8 de 58 MB e int4 de 35 MB; el decoder y el joiner se comparten entre variantes.
- Dispositivos recomendados: iPhone y iPad con iOS 15+ (fp16 e int8); la variante int4 requiere iOS 18+.
- macOS: macOS 12+ para las variantes fp16 e int8; verificado en un Apple M2.
- Cabe en cualquier dispositivo Apple moderno con Neural Engine; no requiere GPU dedicada.
- Despliegue: Core ML en apps nativas; los scripts `export_coreml_stream.py`, `dj_ios15.py` y `cmq2.py` permiten reconstruir los ficheros.
- Latencia estimada: ~16 ms por paso en un M2 con fp16 (medido en v1.5 sobre el mismo grafo).
- Alternativas de despliegue del modelo base: sherpa-onnx (fp32/int8/int4), ONNX fp16, tract-streaming en Rust puro y tinyasr (int4 `.tzf` para CPU/WASM con KenLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava-Rizeh-v1.6-CoreML-iOS15-fp16 | no disponible | Streaming, paso de 320 ms, atención 2,56 s | fa, en | GPL-3.0 | Core ML (iOS 15+) |
| Shenava-Rizeh-v1.6 (base) | no disponible | Offline y streaming (tinyasr) | fa, en | GPL-3.0 | `.tzf` int4, CPU/WASM |
| Shenava-Rizeh-v1.6-sherpa-onnx | no disponible | Offline + streaming | fa, en | GPL-3.0 | ONNX fp32/int8/int4 |
| Shenava-Rizeh-v1.6-tract-streaming | no disponible | Streaming | fa, en | GPL-3.0 | Rust puro |

No se dispone de datos de benchmarks comparativos con modelos ASR de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0 heredada de tinyasr: el uso comercial exige cumplir las condiciones de copyleft de la GPL, lo que puede ser incompatible con productos propietarios.
- El modelo está especializado en persa e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- La variante int4 solo está disponible para iOS 18+; en iOS 15–17 hay que usar fp16 o int8.
- La decodificación greedy RNN-T requiere enmascarar los ids 32–1055 y añadir unos 0,8 s de silencio al final del habla; una integración incorrecta degrada la transcripción.
- El TT de referencia (5,24–5,34) se mide sin modelo de lenguaje; el uso de un LM externo puede alterar los resultados y no está incluido en esta exportación.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinación específicas.
- El rendimiento depende del hardware Apple con Neural Engine; no se ha validado en dispositivos no Apple.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Variante sherpa-onnx: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Variante ONNX fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Variante tract-streaming (Rust): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Variante CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Variante diarización: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
