# ozankaraali/qitv-asr-tr-parakeet

## Resumen

QiTV ASR Turkish Parakeet TDT 0.6B es un modelo de reconocimiento automático del habla (ASR) para turco e inglés, desarrollado por ozankaraali como fine-tuning de NVIDIA Parakeet TDT 0.6B v3. Está pensado para generar subtítulos en directo (live captions) de forma totalmente offline sobre CPU, con marcas de tiempo nativas a nivel de palabra y decodificación greedy sin modelo de lenguaje externo.

El modelo parte de la arquitectura FastConformer de 24 capas con decodificador TDT (Token-and-Duration Transducer) de 2 capas LSTM y 619 millones de parámetros, y se ha ajustado sobre aproximadamente 7.700 horas de audio en turco y 645 horas en inglés con un vocabulario SentencePiece unigram de 2.048 piezas con mayúsculas y puntuación. Se distribuye en formato NeMo (fp32) y ONNX int8 para sherpa-onnx, lo que permite ejecutarlo en portátiles con CPU antiguas a 0,12–0,15× tiempo real.

Su relevancia radica en que cubre un hueco poco poblado: ASR turco de calidad con timestamps y puntuación, licencia CC BY 4.0 (uso comercial libre) y despliegue local sin coste por minuto, orientado a accesibilidad para personas sordas y a aprendizaje de turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder (24 capas) + TDT (Token-and-Duration Transducer) decoder/joiner (2 capas LSTM) |
| Parametros totales | 619 M (0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; soporta segmentos continuos de 25–45 s o más sin bucles de repetición) |
| Tipos de cuantizacion | fp32 (checkpoint NeMo) e int8 (ONNX, pesos QUInt8 por canal, front-end de subsampling y capas depthwise_conv en fp32) |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | NeMo (.nemo), ONNX (encoder/decoder/joiner int8), SentencePiece (.model) |

## Arquitectura y entrenamiento

El modelo es un transducer TDT sobre un encoder FastConformer de 24 capas. El decodificador TDT predice tanto tokens como duraciones, lo que permite decodificación greedy con marcas de tiempo nativas de 80 ms por frame sin necesidad de alineamientos externos ni modelo de lenguaje. El checkpoint base es NVIDIA Parakeet TDT 0.6B v3 (619 M parámetros), sobre el que se ha realizado fine-tuning con aproximadamente 7.700 horas de habla turca y 645 horas de habla inglesa, usando un vocabulario SentencePiece unigram de 2.048 piezas con mayúsculas y puntuación para ambos idiomas.

La cuantización int8 del export ONNX emplea pesos QUInt8 sin signo por canal para ejecución exacta en CPUs x86 sin VNNI; el front-end de subsampling y las 24 capas Conformer `depthwise_conv` (~0,9 MB) se mantienen en fp32 para no perder WER frente al modelo fp32. El modelo incluye además un decodificador de atención opcional y experimental sobre el encoder para reescribir la transcripción. Los scripts de entrenamiento y evaluación son públicos en el repositorio qitv-asr del autor.

## Capacidades

- Reconocimiento automático del habla en turco e inglés en un único modelo.
- Transcripción con mayúsculas y puntuación (texto listo para subtítulos).
- Marcas de tiempo nativas a nivel de palabra (frames de 80 ms) y duraciones TDT.
- Decodificación greedy sin modelo de lenguaje externo, con buen comportamiento en audio largo (sin bucles de repetición en segmentos de 25–45 s o más).
- Números escritos en palabras ("on yedi" en lugar de "17"); el repositorio incluye un conversor para mostrarlos como dígitos.
- Ejecución offline en CPU con ONNX int8 vía sherpa-onnx, y en PyTorch/NeMo para fine-tuning.
- Palabrotas transcritas tal cual se pronuncian.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Subtitulado en directo de televisión y series turcas: el modelo está entrenado específicamente con diálogo de TV (WER de 12,0 % en Drama A, 14,0 % en Drama B, 17,1 % en Drama C) y produce texto con puntuación y timestamps de 80 ms, adecuado para generar subtítulos sincronizados en tiempo real.
- Accesibilidad para personas sordas y con discapacidad auditiva: al ejecutarse offline en CPU con ONNX int8, permite subtitular contenido en el propio dispositivo del usuario sin enviar audio a servicios externos ni pagar por minuto.
- Aplicaciones de aprendizaje de turco: transcripciones con mayúsculas, puntuación y timestamps por palabra facilitan la alineación de audio y texto para ejercicios de comprensión y pronunciación.
- Transcripción de audio largo (podcasts, entrevistas, programas de YouTube): el modelo mantiene 16,5 % de WER en audio de 45 s frente a más de 240 % de modelos seq2seq con bucles de repetición, lo que lo hace viable para contenido continuo.
- Procesamiento de audio bilingüe turco-inglés: un solo modelo cubre ambos idiomas (6,9 % WER en VoxPopuli inglés), útil en medios turcos con fragmentos en inglés o en entornos bilingües.
- Integración en pipelines de subtitulado automático en producción: la exportación ONNX para sherpa-onnx con decodificación greedy y 0,12–0,15× tiempo real en CPU antigua (i7-7820HQ, 2 hilos) permite desplegar en servidores sin GPU o en dispositivos de borde.
- Fine-tuning para dominios específicos: el checkpoint fp32 NeMo (.nemo) y los scripts públicos permiten adaptar el modelo a vocabulario o acentos propios.

## Benchmarks y rendimiento

Datos publicados en la model card (WER salvo indicación, decodificación greedy sin LM externo):

| Conjunto | Resultado |
|---|---|
| Drama A (turco, TV) | 12,0 % WER |
| Drama B (turco, TV) | 14,0 % WER |
| Drama C (turco, TV) | 17,1 % WER |
| Canciones (letras cantadas) | 34,2 % WER |
| YouTube talk | 19,5 % WER |
| FLEURS (turco) | 7,8 % WER |
| VoxPopuli inglés | 6,9 % WER |
| Audio de 45 s (turco) | 16,5 % WER |
| Common Voice 27.0 | por detrás de mihu-v2 (6,0 %) y balbal-v2 (7,0 %) |

Velocidad: en un Intel i7-7820HQ (8 años, 2 hilos, sin VNNI), decodificación greedy int8 a 0,12–0,15× tiempo real, aproximadamente 3× más rápido que Moonshine Medium con 4-beam + LSTM LM.

## Requisitos de hardware

- VRAM/RAM para inferencia: el export ONNX int8 ocupa 637 MB (encoder) + 7,6 MB (decoder) + 2,4 MB (joiner); el checkpoint fp32 NeMo ocupa 2,48 GB.
- GPU recomendadas: no disponible (el modelo está optimizado para CPU; no se publican requisitos de GPU).
- Cabe en CPU consumer y en portátiles antiguos: probado en Intel i7-7820HQ con 2 hilos a 0,12–0,15× tiempo real.
- Opciones de despliegue: sherpa-onnx 2.0.1 (formato recomendado, con `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`), NeMo 3.0.0 (PyTorch) para inferencia o fine-tuning.
- Latencia y throughput: 0,12–0,15× tiempo real en el CPU citado; marcas de tiempo nativas de 80 ms por frame. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| qitv-asr-tr-parakeet (este) | 619 M | tr, en | CC BY 4.0 | Lidera en Drama C, canciones, YouTube talk, FLEURS y audio largo; 6,9 % WER en VoxPopuli inglés |
| mihu-v2 (mihuai/turkish-stt-66m-v2) | 66 M | tr | no disponible | 6,0 % WER en Common Voice 27.0; mejor en habla leída |
| balbal-v2 (erayyapagci/balbal-v2) | no disponible | tr | no disponible | 7,0 % WER en Common Voice 27.0 |
| Moonshine Medium (con LM LSTM de 34 M) | 238 M (versión qitv-asr-tr-moonshine-mid) | tr, en | no disponible | Ligeramente mejor en WER en clips cortos Drama A/B; peor en CER, Drama C, canciones, YouTube, FLEURS, inglés, audio largo y velocidad en CPU |
| qitv-asr-tr-conformer | 115 M | tr | no disponible | Streaming, solo turco |

## Limitaciones y advertencias

- En habla leída de Common Voice 27.0, modelos turcos más pequeños (mihu-v2, balbal-v2) obtienen mejor WER; en clips cortos Drama A/B, Moonshine Medium con LM LSTM de 34 M es ligeramente mejor en WER.
- El rendimiento en letras cantadas es notablemente peor (34,2 % WER).
- El modelo solo cubre turco e inglés; no hay soporte para otros idiomas.
- Los números se transcriben en palabras, no en dígitos; requiere post-procesado (conversor incluido en el repositorio) si se necesitan cifras.
- La cuantización int8 requiere el export ONNX específico; el checkpoint NeMo es fp32 y consume más memoria.
- El decodificador de atención incluido es experimental.
- Licencia CC BY 4.0: uso personal y comercial permitido con atribución; no se especifican restricciones adicionales.
- No se han publicado datos sobre sesgos, alucinaciones o comportamiento fuera de los conjuntos de evaluación citados.

## Enlaces

- Hugging Face: https://huggingface.co/ozankaraali/qitv-asr-tr-parakeet
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio QiTV: https://github.com/ozankaraali/QiTV
- Scripts de entrenamiento y evaluación: https://github.com/ozankaraali/qitv-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo hermano Moonshine Medium: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid
- Modelo hermano Moonshine Small: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-small
- Modelo hermano Conformer: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- mihu-v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
- balbal-v2: https://huggingface.co/erayyapagci/balbal-v2
