# Synapsr/komz-mini-v0.1

## Resumen

Komz Mini v0.1 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, desarrollado por Synapsr dentro de su familia de modelos Komz. Se trata de una adaptacion del checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) originalmente entrenado para frances, afinado con 208 horas de audio en breton y frances para dar soporte al idioma breton (br), una lengua minoritaria con escasisimos recursos ASR. El modelo se distribuye empaquetado para sherpa-onnx en formato ONNX cuantizado a INT8, con un tamano de 136,5 MB, pensado para inferencia en movil y CPU.

La relevancia de este modelo radica en su enfoque practico: un ASR ligero, sin dependencia de GPU, con velocidades declaradas de 75x tiempo real en CPU de 4 hilos y cero bucles de repeticion. Esta version v0.1 esta marcada por el autor como legacy y archivada por reproducibilidad; la version recomendada para produccion es komz-mini-v0.3, con mejoras de entre 2,68 y 4,73 puntos de WER sobre los mismos conjuntos de evaluacion.

La arquitectura es un FastConformer Hibrido de 115M parametros con decodificacion CTC y RNN-T, tokenizer BPE dedicado para breton (Peurunvan) y frances (1.024 tokens), y entrada de audio a 16 kHz mono PCM con `feature_dim=80`. La licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos; no se especifica ventana maxima) |
| Tipos de cuantizacion | INT8 (unico formato publicado en el repo) |
| Idiomas soportados | Breton (br) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` + `config.json` |

## Arquitectura y entrenamiento

Komz Mini v0.1 se construye sobre el checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc`, un FastConformer Hibrido que combina una cabeza CTC y una cabeza RNN-T (transducer) sobre el mismo encoder. El modelo final tiene 115M parametros y emplea un tokenizer BPE dedicado de 1.024 tokens que cubre breton (ortografia Peurunvan) y frances, lo que permite manejar code-switching entre ambos idiomas. La entrada es audio a 16 kHz mono PCM con `feature_dim=80`.

El afinamiento se realizo sobre un corpus de 208 horas: 167 horas de radio en breton de cuatro emisoras, 29,2 horas de audio breton con transcripcion humana (Gold Breton) y 12 horas de radio en frances. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero total de tokens de entrenamiento. La innovacion practica principal es el empaquetado directo para sherpa-onnx con los cinco ficheros en la raiz del repositorio, lo que permite integracion inmediata en apps moviles y de escritorio sin conversion adicional.

## Capacidades

- Transcripcion de voz a texto en breton y frances, incluyendo situaciones de code-switching entre ambos idiomas.
- Decodificacion hibrida CTC + RNN-T con modo `greedy_search` en sherpa-onnx.
- Inferencia en CPU sin GPU, con velocidad declarada de 75x tiempo real en CPU de 4 hilos.
- Cero bucles de repeticion declarados en las pruebas del autor.
- Robustez frente a silencio y musica: 100% PASS en las pruebas de estres con Silero VAD, sin alucinaciones declaradas.
- Empaquetado ONNX INT8 de 136,5 MB apto para movil, escritorio y servidor CPU.
- No soporta tool calling, agentes, vision ni audio generation: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado de radio en breton: el modelo esta entrenado especificamente con 167 horas de radio bretona de cuatro emisoras, por lo que puede transcribir emisiones en directo o grabadas con un WER de 21,70% en el conjunto Selaou Gold Radio.
- Apps moviles de dictado en breton: el bundle INT8 de 136,5 MB y la inferencia a 75x tiempo real en CPU permiten integrar dictado offline en aplicaciones Android/iOS sin depender de la nube.
- Transcripcion de archivos historicos o de patrimonio oral: con 29,2 horas de audio Gold Breton en el entrenamiento, el modelo es adecuado para digitalizar grabaciones de lengua bretona en archivos y proyectos de preservacion.
- Reconocimiento de habla con code-switching breton-frances: el tokenizer BPE bilingue y el test de estres declarado (11,85% WER en 20 clips de radio con mezcla de idiomas) lo hacen util en contextos reales de hablantes bilingues.
- Servicios de atencion al ciudadano en regiones bretonas: transcripcion de llamadas o mensajes de voz en breton y frances para su posterior procesamiento, usando sherpa-onnx en servidor CPU sin GPU.
- Investigacion en ASR de lenguas minoritarias: al estar archivado por reproducibilidad y con benchmarks sobre tres conjuntos estrictamente held-out, sirve como linea base para comparar futuros modelos Komz o de terceros.
- Integracion en pipelines de transcripcion masiva por lotes: la velocidad de 75x tiempo real en CPU permite procesar horas de audio en minutos con hardware convencional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tres conjuntos de test estrictamente held-out, sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.1 (CPU INT8) | 136,5 MB | 75,0x RT CPU (4 hilos) | 21,70% / 11,91% | 50,62% / no disponible | 27,25% / 12,45% | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Datos adicionales declarados por el autor:

- Test de estres de code-switching frances (20 clips de radio): 11,85% WER.
- Test de estres de silencio y musica con Silero VAD: 100% PASS, cero alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo publicado; el bundle es INT8 para CPU y no requiere GPU.
- GPU recomendadas: no disponibles para este modelo; el autor solo documenta ejecucion en CPU mediante sherpa-onnx con `provider="cpu"`.
- Cabe en cualquier CPU moderna: 136,5 MB de pesos INT8 y 115M parametros permiten ejecucion en moviles, Raspberry Pi y portatiles de gama baja.
- Opciones de despliegue: sherpa-onnx (Python, C++, Android, iOS, etc.) con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt` y `config.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: 75x tiempo real en CPU de 4 hilos con `num_threads=4`, `sample_rate=16000`, `feature_dim=80`, `decoding_method="greedy_search"` y `model_type="nemo_transducer"`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Idiomas | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Komz Mini v0.1 | 115M | 136,5 MB INT8 | br, fr | 21,70% | 27,25% | CC-BY-4.0 | Hugging Face (legacy) |
| Synapsr/bretagne-whisper-ct2 | no disponible | 1.620 MB | br, fr | 15,10% | 17,14% | no disponible | Hugging Face |
| Synapsr/komz-mini-v0.3 | no disponible | 136,5 MB INT8 | br, fr | 19,02% (estimado por -2,68 pts) | 22,52% (estimado por -4,73 pts) | no disponible | Hugging Face (recomendado) |
| Synapsr/komz-pro-v0.3 | 627M (Parakeet-TDT) | no disponible | br, fr | no disponible | no disponible | no disponible | Hugging Face |

Nota: los valores de komz-mini-v0.3 se derivan de las mejoras declaradas por el autor (-2,68 pts Selaou, -4,73 pts CV22) sobre los resultados de v0.1; no son cifras publicadas directamente en la informacion disponible.

## Limitaciones y advertencias

- Version legacy: el autor marca explicitamente v0.1 como archivada y no recomendada para produccion; sugiere komz-mini-v0.3 o komz-pro-v0.3.
- WER elevado en el conjunto Public Gold Dev (50,62%), lo que indica un rendimiento limitado en ese dominio concreto; no debe extrapolarse el rendimiento de Selaou o CV22 a cualquier audio.
- El modelo solo cubre breton y frances; no soporta otros idiomas.
- Riesgo de alucinacion en audio fuera de dominio: aunque el autor declara 100% PASS en pruebas de silencio y musica con Silero VAD, estas pruebas son limitadas y no garantizan ausencia de alucinaciones en produccion.
- Benchmarks no verificados: los resultados del model-index tienen `verified: false`; deben tomarse como declaraciones del autor.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y mantener el aviso de licencia.
- No dispone de tool calling, agentes ni capacidades multimodales; es exclusivamente ASR.
- El rendimiento en audio con ruido, acentos no representados en el corpus o grabaciones de baja calidad no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.1
- Version recomendada Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Version recomendada Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Catalogo Komz: https://komz.synapsr.io
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Fichero de checksums: https://huggingface.co/Synapsr/komz-mini-v0.1/resolve/main/sha256sums.txt
- Encoder INT8: https://huggingface.co/Synapsr/komz-mini-v0.1/resolve/main/encoder.int8.onnx
- Decoder INT8: https://huggingface.co/Synapsr/komz-mini-v0.1/resolve/main/decoder.int8.onnx
