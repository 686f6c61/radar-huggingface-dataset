# Reza2kn/Shenava-Rizeh-v1.5-sherpa-onnx

## Resumen

Shenava Rizeh v1.5 — sherpa-onnx es un modelo de reconocimiento automático del habla (ASR) de tipo transducer Zipformer2 RNN-T, desarrollado por Reza2kn y exportado para el motor sherpa-onnx. Se trata de la conversión del modelo base Shenava Rizeh v1.5 (60 millones de parámetros, orientado a persa y inglés) a formato ONNX, con el objetivo de ejecutarlo de forma offline en plataformas muy diversas: Android, iOS, macOS, Windows, Linux y WebAssembly. El modelo resuelve la transcripción de audio a texto en persa (farsi) e inglés sin necesidad de conexión ni de infraestructura GPU.

La relevancia de esta ficha radica en su enfoque de despliegue: frente a modelos ASR de gran tamaño que requieren servidores dedicados, este export ofrece variantes cuantizadas int8 e int4 que reducen el encoder a 68 MB y 46 MB respectivamente, lo que permite inferencia en dispositivos de consumo y en el navegador. Además, incluye un encoder de streaming cache-aware para subtitulado en vivo con fragmentos de 320 ms.

El modelo se distribuye bajo licencia GPL-3.0-or-later, lo que condiciona su uso comercial, y deriva del motor tinyasr de dkaraush, con datos de entrenamiento principalmente de YODAS v3. La arquitectura es un transducer (encoder Zipformer2, decoder y joiner) con 2.080 tokens compartidos entre persa e inglés, y un vector de idioma persa integrado en el encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer Zipformer2 RNN-T (encoder + decoder + joiner) |
| Parametros totales | 60 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; streaming con fragmentos de 320 ms y contexto izquierdo de 2,56 s) |
| Tipos de cuantizacion | fp32, int8 (dynamic-quantized), int4 (MatMulNBits, bloque 32) |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (encoder, decoder, joiner) + tokens.txt |
| Tamano del repo | 0,7 GB |
| Muestreo de audio | 16 kHz mono, 80 dimensiones de caracteristica |
| Vocabulario | 2.080 tokens (compartido + ingles + persa) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T con encoder Zipformer2, decoder y joiner, exportado en tres ficheros ONNX independientes. El encoder en fp32 ocupa 235 MB, el decoder 5 MB y el joiner 4 MB; las versiones int8 se reducen a 68 MB, 1,3 MB y 1,1 MB respectivamente, y existe un encoder int4 de 46 MB (MatMulNBits con bloque 32) que debe combinarse con decoder y joiner fp32 o int8. El vector de idioma para persa está integrado directamente en el encoder, de modo que no se necesita selección externa de idioma en tiempo de inferencia.

El entrenamiento del modelo base se realizó principalmente sobre YODAS v3 (CC BY 3.0), según indica la model card. No se especifican en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO, algo poco habitual en ASR. La exportación sigue el script `export-onnx.py` de icefall y el motor de referencia es tinyasr de dkaraush. Una innovación destacable es la inclusión de un encoder de streaming cache-aware en el subdirectorio `streaming/`, que permite reconocimiento en línea con fragmentos de 320 ms y 2,56 s de contexto izquierdo, reutilizando el mismo decoder, joiner y vocabulario del repositorio raíz.

## Capacidades

- Transcripción de voz a texto offline en persa e inglés con un único modelo y vocabulario compartido.
- Reconocimiento por lotes (offline) mediante `OfflineRecognizer` de sherpa-onnx, con decodificación `modified_beam_search` y `max_active_paths` configurable.
- Reconocimiento en streaming (online) para subtitulado en vivo mediante `OnlineRecognizer`, con fragmentos de 320 ms y contexto izquierdo de 2,56 s.
- Ejecución multiplataforma: Android, iOS, macOS, Windows, Linux y WebAssembly a través de sherpa-onnx.
- Cuantización agresiva a int4 manteniendo precisión cercana a fp32 (TT 4,240 frente a 4,352 en fp32 sobre la mitad de ajuste del benchmark PersianASR Triple Threat).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá del propio ASR.
- Capacidad multilingüe limitada a dos idiomas (persa e inglés); no se documentan otros.

## Casos de uso

- Subtitulado en vivo en persa e inglés: usando el encoder de streaming con fragmentos de 320 ms, el modelo genera texto conforme se habla, adecuado para reuniones, clases o retransmisiones en navegador vía WebAssembly.
- Transcripción de reuniones y entrevistas: el modo offline procesa el clip completo con beam search, lo que mejora la precisión (TT 4,35 frente a 5,31 en streaming) y permite generar actas o resúmenes a partir del texto.
- Aplicaciones móviles de dictado: las variantes int8 (68 MB el encoder) caben en Android e iOS sin servidor, lo que permite dictado por voz sin conexión y con privacidad local.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos históricos en persa para construir índices de texto buscables en archivos de medios.
- Asistentes de voz embebidos en dispositivos de consumo: el tamaño reducido del encoder int4 (46 MB) permite integrar el reconocimiento en hardware con recursos limitados, como Raspberry Pi o televisiones inteligentes.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo real en aplicaciones de escritorio y web, aprovechando el soporte multiplataforma de sherpa-onnx.
- Transcripción de llamadas de atención al cliente en persa: el modelo puede procesar grabaciones mono a 16 kHz y alimentar sistemas de análisis de calidad o cumplimiento.

## Benchmarks y rendimiento

Resultados sobre el benchmark PersianASR Triple Threat (TT, menor es mejor), sin modelo de lenguaje, beam 4:

| Modo | TT |
|---|---|
| tinyasr engine (mitad de ajuste) | 4,309 |
| sherpa-onnx fp32 (mitad de ajuste) | 4,352 |
| sherpa-onnx int8 (mitad de ajuste) | 4,373 |
| sherpa-onnx int4 (mitad de ajuste) | 4,240 |
| tinyasr con LM persa en beam (TT oficial completo) | 3,79 |

Resultados de streaming sobre la mitad EVEN (2.758 clips), sin LM:

| Modo | TT |
|---|---|
| offline (ficheros raíz) | 4,35 |
| streaming fp32 | 5,31 |
| streaming int8 | 5,32 |
| streaming int4 | 5,22 |
| streaming con fragmentos de 640 ms | 5,19 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas que no sean ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo está pensado para CPU. En GPU, el encoder fp32 (235 MB) y el int8 (68 MB) caben holgadamente en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo funciona en CPU. En caso de usar GPU, cualquier A100, H100 o RTX 4090 está sobredimensionada para 60 M de parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos móviles y navegador.
- Opciones de despliegue: sherpa-onnx (Python, C++, Android, iOS, WebAssembly), con `OfflineRecognizer` y `OnlineRecognizer`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma explícita; el streaming usa fragmentos de 320 ms, lo que fija la latencia mínima de emisión en ese orden.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/streaming | Licencia | Formato |
|---|---|---|---|---|---|
| Shenava Rizeh v1.5 sherpa-onnx | 60 M | fa, en | Offline + streaming 320 ms | GPL-3.0-or-later | ONNX |
| Shenava Rizeh v1.5 (tinyasr) | 60 M | fa, en | Offline + LM en beam | GPL-3.0-or-later | tinyasr |
| Whisper (variantes small/base) | 39-244 M | Multilingue | Offline por ventanas de 30 s | MIT | safetensors, GGUF, ONNX |
| Vosk (modelos pequenos) | no disponible | Multiples | Offline y streaming | Apache 2.0 / otras | ONNX-like propio |

La comparación con Whisper es la más directa por tamaño y propósito, aunque Whisper cubre más idiomas y no ofrece un encoder de streaming nativo con la misma granularidad. Vosk es la alternativa más cercana en despliegue embebido y streaming, pero no se dispone de datos de precisión comparables en la información proporcionada. No se dispone de comparativas publicadas frente a otros modelos persas en la información disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: el uso comercial en productos propietarios exige cumplir las obligaciones de copyleft, lo que puede ser incompatible con software cerrado.
- Solo cubre persa e inglés; no se documenta soporte para otros idiomas ni code-switching más allá de esos dos.
- El modo streaming pierde precisión de forma notable frente al offline (TT 5,31 frente a 4,35), por lo que no es adecuado para transcripción de alta fidelidad.
- La mejor precisión del modelo base requiere el motor tinyasr con LM persa en beam (TT 3,79); la exportación a sherpa-onnx no incluye ese LM.
- El modelo es un ASR puro: no genera texto libre, no razona, no ejecuta código ni soporta tool calling; no debe evaluarse con benchmarks de lenguaje.
- Riesgo de alucinación en audio con ruido, acentos no representados o solapamiento de hablantes; no se documentan métricas de robustez fuera del benchmark citado.
- Sesgos: no se documentan análisis de sesgo por género, dialecto o edad en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria amplia.
- El modelo base y el motor subyacente (tinyasr) son proyectos de autor individual; no hay garantías de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-sherpa-onnx
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Motor tinyasr: https://github.com/dkaraush/tinyasr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall (script de exportación): https://github.com/k2-fsa/icefall
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
