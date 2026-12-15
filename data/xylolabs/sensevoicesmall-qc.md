# Xylolabs/SenseVoiceSmall-QC

## Resumen

SenseVoiceSmall-QC es una conversión cuantizada del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por Xylolabs. No es un modelo nuevo entrenado desde cero, sino un empaquetado en formato ONNX y binarios de contexto QNN (Qualcomm Neural Network) pensado para ejecutarse sobre la NPU Hexagon de chips Qualcomm. El modelo base es un encoder de voz SANM (Self-Attention with Non-Autoregressive Modeling) de 50 capas con cabecera CTC, que procesa ventanas de audio de 11,04 segundos y realiza detección automática de idioma entre inglés, coreano, chino, japonés y cantonés.

La relevancia de esta ficha radica en que permite desplegar ASR multilingüe en hardware de borde con aceleración NPU, algo poco habitual en modelos de reconocimiento de voz de código abierto. La cuantización aplicada es W8A16 (pesos en 8 bits, activaciones en 16 bits), con un binario de 381,8 MB y una latencia medida de 93,4 ms en un QCS6490 DragonWing, lo que equivale a unas 75 veces el tiempo real. El repositorio completo ocupa 0,4 GB.

El proyecto se distribuye bajo la FunASR Model License v1.1 heredada del modelo base y se declara como proyecto comunitario independiente, sin afiliación con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SANM CTC, encoder de 50 capas con cabecera CTC no autorregresiva |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 11,04 s por inferencia |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja, yue (con deteccion automatica de idioma) |
| Licencia | other (FunASR Model License v1.1) |
| Formato de pesos | ONNX y binarios de contexto QNN (onnxruntime-qnn) |
| Tamano del repositorio | 0,4 GB (binario principal de 381,8 MB) |
| Modelo base | FunAudioLLM/SenseVoiceSmall (commit 3847d57b6bdf) |
| Libreria | onnxruntime (con backend onnxruntime-qnn) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall emplea una arquitectura SANM (Self-Attention with Non-Autoregressive Modeling) con 50 capas y una cabecera CTC para transcripción no autorregresiva. Esto implica que la salida se genera en una sola pasada, sin decodificación autoregresiva token a token, lo que reduce la latencia frente a modelos encoder-decoder convencionales. La ventana de audio procesada es de 11,04 segundos y el modelo incorpora detección automática de idioma entre los cinco idiomas soportados.

La versión QC no modifica la arquitectura ni reentrena el modelo: aplica cuantización W8A16 y compila los grafos a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el caso medido). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens de audio, ni si hubo etapas de ajuste fino o destilación en el modelo base, más allá de lo que documente la model card de FunAudioLLM/SenseVoiceSmall.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, coreano, chino, japonés y cantonés.
- Detección automática de idioma dentro de la misma inferencia.
- Transcripción no autorregresiva mediante cabecera CTC, con una sola pasada por ventana de 11,04 s.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Procesamiento de audio en formato WAV (el script de ejemplo usa la librería soundfile).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, emoción ni tool calling en la información disponible.

## Casos de uso

- Transcripción en dispositivos de borde con NPU Qualcomm: el modelo está compilado para Hexagon HTP y puede ejecutarse en plataformas como QCS6490 DragonWing con 93,4 ms por ventana de 11,04 s, adecuado para dispositivos IoT, cámaras inteligentes o equipos industriales sin GPU dedicada.
- Subtitulado y transcripción multilingüe en tiempo real: la detección automática de idioma entre cinco lenguas permite procesar audio sin configurar el idioma manualmente, útil en plataformas de vídeo o reuniones internacionales.
- Asistentes de voz embebidos: la latencia de 75x tiempo real y la ventana de 11,04 s permiten integrar ASR en asistentes locales que transcriben comandos o consultas antes de pasarlos a un LLM.
- Procesamiento por lotes de grabaciones en servidores con aceleradores Qualcomm: el formato ONNX/QNN facilita el despliegue en infraestructura con SoCs Qualcomm para transcripción masiva de llamadas o archivos de audio.
- Accesibilidad y dictado en aplicaciones móviles o de escritorio con chips Qualcomm: el tamaño de 381,8 MB y la ejecución en NPU reducen el consumo energético frente a inferencia en CPU.
- Pipelines de análisis de audio en el borde para industria y automoción: transcripción de avisos, comandos o registros de voz en entornos con NPU Hexagon y requisitos de baja latencia.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| SANM CTC (11,04 s) | QCS6490 DragonWing | W8A16 | 381,8 MB | 93,4 ms (75x tiempo real) | 0,9977-0,9995 cos (5 idiomas) |

La paridad se expresa como similitud coseno frente al modelo de referencia en los cinco idiomas soportados. No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, AISHELL, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 o compatible (el benchmark se midió en QCS6490 DragonWing, modo `burst`).
- Memoria: el binario principal ocupa 381,8 MB; el repositorio completo, 0,4 GB. No se especifica VRAM/RAM mínima adicional.
- No está pensado para GPU convencional (A100, H100, RTX 4090): el formato QNN está orientado a NPU Hexagon. La ejecución en CPU requeriría el modelo ONNX base sin backend QNN, no incluido en esta ficha.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn, más numpy, soundfile y huggingface-hub. El repositorio incluye el script `run_sensevoice_qc.py`.
- Latencia medida: 93,4 ms por ventana de 11,04 s (75x tiempo real) en QCS6490 DragonWing con W8A16. No se dispone de datos de throughput en otros SoCs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-QC (esta ficha) | no disponible | 11,04 s por ventana | en, ko, zh, ja, yue | FunASR Model License v1.1 | Hugging Face, formato ONNX/QNN |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | 11,04 s por ventana | en, ko, zh, ja, yue | FunASR Model License v1.1 | Hugging Face, pesos originales |
| Whisper small (OpenAI) | ~244 M | 30 s | multilingüe (~99 idiomas) | MIT | Hugging Face, múltiples formatos |
| Whisper base (OpenAI) | ~74 M | 30 s | multilingüe (~99 idiomas) | MIT | Hugging Face, múltiples formatos |

La comparativa con Whisper se ofrece como referencia de categoría (ASR multilingüe de tamano pequeno); no se dispone de benchmarks cruzados en la información proporcionada. La ventaja diferencial de SenseVoiceSmall-QC es la ejecución en NPU Hexagon, no cubierta por Whisper en formato estándar.

## Limitaciones y advertencias

- La licencia FunASR Model License v1.1 es "other": debe revisarse antes de uso comercial, ya que puede imponer restricciones distintas a las de licencias permisivas como MIT o Apache 2.0.
- El modelo está compilado específicamente para NPU Qualcomm Hexagon (QNN); no es portable a GPU NVIDIA/AMD ni a CPU sin volver al modelo ONNX base.
- La ventana de audio es de 11,04 s: audios más largos requieren segmentación manual o por pipeline, con riesgo de cortes en fronteras de palabra.
- Solo cubre cinco idiomas (en, ko, zh, ja, yue); no soporta español ni otras lenguas europeas.
- No se documentan sesgos conocidos, tasas de alucinación ni WER en benchmarks estándar en la información disponible.
- La cuantización W8A16 introduce una pérdida de paridad frente al modelo original (similitud coseno 0,9977-0,9995), que puede traducirse en errores de transcripción adicionales en audio ruidoso.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; el soporte y mantenimiento dependen del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-QC
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Commit del modelo base referenciado: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Repositorio del autor (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (incluido en el repositorio de Hugging Face)
