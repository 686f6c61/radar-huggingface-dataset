# onlyTheOnionNews/phonon-2-onnx

## Resumen

Phonon-2 (ONNX) es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) Phonon-2 de Fermion Research, pensada para ejecución en navegador mediante ONNX Runtime Web (WebAssembly). Phonon-2 es a su vez un modelo de transcripción de voz en inglés derivado de NVIDIA Parakeet TDT 0.6B v3, sobre el que Fermion Research volvió a entrenar y cuantizó los pesos lineales del encoder.

El repositorio no contiene un modelo nuevo, sino la conversión de esos pesos a grafos ONNX (encoder, decoder_step y joint) junto con los ficheros auxiliares necesarios para el front end (filtros mel) y el vocabulario (SentencePiece). El objetivo es permitir ASR en cliente sin servidor, con un tamaño total de repositorio de unos 0,7 GB.

Es relevante porque demuestra un caso práctico de despliegue de un modelo TDT (Token-and-Duration Transducer) de 0,6B parámetros en el navegador, con cuantización de 8 bits en el encoder y decodificación greedy completa implementable en TypeScript.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + LSTM decoder (2 capas, 640) + joint network; TDT (Token-and-Duration Transducer) |
| Parámetros totales | ~0,6B (heredados de Parakeet TDT 0.6B v3; no se detalla desglose exacto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana por frames de 80 ms; sin límite explícito publicado) |
| Tipos de cuantización | Encoder en 8 bits (per-channel, rango reducido); decoder y joint en fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.onnx + .data, decoder_step.onnx + .data, joint.onnx + .data) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA Parakeet: un encoder FastConformer que procesa características mel de 128 bandas (entrada `features` [1, T, 128]) y produce frames de 640 dimensiones a 80 ms por frame; un decoder basado en embeddings de token más una LSTM de 2 capas y 640 unidades; y una red conjunta (joint) que emite logits sobre 8198 salidas (8193 tokens de vocabulario más 5 slots de duración). La decodificación es greedy TDT con batch 1: en cada frame se toma el argmax de token y de duración, se avanza según la duración y se detiene en el token EOS (id 3) o al agotar los frames.

Fermion Research volvió a entrenar y cuantizó los pesos lineales del encoder de Parakeet TDT 0.6B v3. La conversión a ONNX de este repositorio mantiene los mismos pesos salvo la cuantización del encoder a 8 bits per-channel con rango reducido. El front end reproduce exactamente `ParakeetFeatureExtractor(feature_size=128)` de `transformers`: audio mono a 16 kHz, pre-énfasis 0.97, STFT de 512 puntos con ventana Hann de 400 muestras, hop 160, potencia, filtros mel Slaney de 128 bandas sobre 257 bins FFT, log(x + 2⁻²⁴) y normalización por característica sobre los frames válidos. No se publican en la información disponible detalles sobre el dataset de reentrenamiento de Fermion Research más allá de la referencia al fichero `NOTICE`.

## Capacidades

- Transcripción de voz a texto en inglés (ASR) sobre audio mono a 16 kHz.
- Decodificación TDT con predicción conjunta de token y duración, lo que permite saltar frames y reducir pasos de decodificación.
- Ejecución en navegador mediante ONNX Runtime Web con execution provider `wasm` y pesos externos (`.onnx.data`).
- Integración con SentencePiece (vocabulario `vocab_id_to_piece.json`, 8193 tokens; el prefijo "▁" indica inicio de palabra).
- No se documentan capacidades de traducción, diarización, timestamps por palabra, tool calling ni agentes.

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo se carga con ONNX Runtime Web (WASM) y permite dictado o subtitulado en cliente, evitando enviar audio a un backend y reduciendo costes de infraestructura.
- Subtitulado de vídeo o audio grabado en aplicaciones web: el encoder procesa frames de 80 ms y el decoder greedy genera la transcripción completa en una pasada, adecuado para ficheros cortos o medios.
- Asistentes de voz locales en aplicaciones de escritorio o PWA: al ejecutarse vía WASM, puede integrarse en un asistente que ya corre en el cliente (el autor referencia una implementación en el proyecto CLAJ, `src/assistant/phonon/`).
- Prototipado rápido de pipelines ASR: el repositorio incluye filtros mel y vocabulario, de modo que un desarrollador puede reproducir el front end y la decodificación sin depender de librerías de audio externas.
- Evaluación de cuantización en ASR: sirve como banco de pruebas para medir el impacto de un encoder en 8 bits frente al encoder fp32 (unos 2,4 GB) en la precisión de transcripción.
- Aplicaciones con requisitos de privacidad: al no requerir envío de audio a un servidor, encaja en escenarios donde el audio no puede salir del dispositivo (notas de voz, grabaciones internas).
- Integración en extensiones o herramientas web de accesibilidad: transcripción de audio en tiempo casi real para personas con discapacidad auditiva en contenidos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una observación cualitativa: en un clip de 13 segundos, el encoder de 8 bits con decoder y joint en precisión completa transcribe correctamente el texto salvo la última palabra y una palabra anterior, mientras que el encoder en precisión completa (unos 2,4 GB) coincide exactamente con la referencia.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa unos 0,7 GB; el encoder ronda 610 MB, el decoder 61 MB y el joint 26 MB. En ejecución en navegador, la memoria residente será del orden de 0,7–1 GB según buffers de activaciones.
- GPU recomendadas: no aplica de forma específica; el caso de uso principal es CPU vía WebAssembly. En servidor podría ejecutarse en cualquier GPU con ONNX Runtime, pero no se publican requisitos concretos.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre si se usa un backend con aceleración; en CPU es viable por el tamaño reducido.
- Opciones de despliegue: ONNX Runtime Web (WASM) para navegador; ONNX Runtime para Python/C++ en servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: no disponibles. La decodificación es greedy TDT con batch 1 y frames de 80 ms, pero no se publican cifras de RTF ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / frames | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phonon-2 (ONNX) | ~0,6B | frames de 80 ms; sin límite publicado | en | CC-BY-4.0 | ONNX | Hugging Face (este repo) |
| FermionResearch/Phonon-2 | ~0,6B | no disponible | en | CC-BY-4.0 | pesos originales (no especificado) | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | no disponible | CC-BY-4.0 | no disponible | Hugging Face |
| Whisper large-v3 (referencia de categoría) | ~1,55B | 30 s por ventana | multilingüe | MIT | safetensors, GGUF, ONNX (comunidad) | Hugging Face |

La comparación con Whisper es orientativa de categoría (ASR); no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- La cuantización a 8 bits del encoder introduce pérdida de precisión: en la prueba del autor se pierden la última palabra y una palabra anterior en un clip de 13 s. Hay que evaluar con audio propio antes de usarlo en producción.
- No se publican métricas (WER, RTF) ni benchmarks; el rendimiento real es desconocido.
- Riesgo de alucinación y errores en audio con ruido, acentos o vocabulario técnico no evaluado; no hay datos al respecto.
- Licencia CC-BY-4.0: permite uso comercial, pero exige mantener la atribución "Phonon-2 by Fermion Research, derived from NVIDIA Parakeet TDT 0.6B v3 by NVIDIA, CC-BY-4.0" y conservar los ficheros `LICENSE-WEIGHTS-CC-BY-4.0.txt` y `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- La decodificación greedy con batch 1 limita el throughput en servidor; no se documenta soporte de batching.
- No se documentan funcionalidades como timestamps, puntuación automática, detección de idioma ni diarización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onlyTheOnionNews/phonon-2-onnx
- Modelo base Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
- Modelo base Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Proyecto CLAJ (implementación de referencia, `src/assistant/phonon/`): no se proporciona URL en la información disponible
