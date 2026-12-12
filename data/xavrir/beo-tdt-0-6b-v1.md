# Xavrir/beo-tdt-0.6b-v1

## Resumen

Beo TDT 0.6B es un modelo de reconocimiento automático del habla (ASR) especializado en indonesio y en habla con cambio de código indonesio-inglés, desarrollado por el usuario Xavrir. Se trata de un ajuste fino del checkpoint `nvidia/parakeet-tdt-0.6b-v3`, que aporta la arquitectura FastConformer-TDT (Transducer con decodificación por token y duración) de aproximadamente 600 millones de parámetros. El modelo se distribuye en dos formatos: un checkpoint nativo de NeMo para GPU y un export a ONNX para inferencia en CPU mediante `sherpa-onnx`.

El problema que aborda es la transcripción de reuniones técnicas y conversaciones informales en Indonesia, donde los hablantes alternan entre indonesio formal, indonesio coloquial (con formas como `gak` o `udah`) y terminología técnica en inglés. Los modelos ASR genéricos multilingües rinden mal en este escenario: el checkpoint base de NVIDIA obtiene un 93,78 % de WER en FLEURS indonesio, mientras que este ajuste lo reduce al 23,75 % con el mismo normalizador.

La relevancia actual radica en que el repositorio contiene el checkpoint piloto `v0.1-pilot` (273 horas limpias de entrenamiento) y anuncia un `v1.0` en entrenamiento con unas 1.850 horas. El modelo es relevante para equipos que necesitan ASR en producción sobre hardware sin GPU, dado que la exportación ONNX mantiene una tasa de 54,7x tiempo real en CPU con 8 hilos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecRNNTBPEModel`), transducer con predicción de duración |
| Parámetros totales | ~600 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por utterance, sin ventana de contexto declarada) |
| Tipos de cuantización | FP32 en la exportación ONNX; `bf16` en inferencia NeMo; no se documentan otras cuantizaciones |
| Idiomas soportados | indonesio (id) e inglés (en), con foco en cambio de código id-en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (NeMo) y ONNX (`encoder.onnx`, `encoder.weights`, `decoder.onnx`, `joiner.onnx`, `tokens.txt`) |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v3` (CC-BY-4.0) |
| Tokenizer | SentencePiece BPE de 8.192 tokens, mixto mayúsculas/minúsculas, 0 `<unk>` sobre el texto de entrenamiento |
| Entrada de audio | 16 kHz mono, 128 features log-mel con normalización `per_feature` |
| Duraciones TDT | `[0, 1, 2, 3, 4]` |
| Salida | Texto con mayúsculas mixtas y puntuación |
| Tamaño del repo | 7,6 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer-TDT, una variante del transducer RNN-T en la que el predictor de duración emite directamente el número de frames que consume cada token, lo que reduce el coste de decodificación frente a un RNN-T clásico. El encoder procesa 128 features log-mel a 16 kHz y el decoder usa un vocabulario BPE de 8.192 tokens heredado del checkpoint base de NVIDIA. La decodificación es greedy con CUDA Graph habilitado en el checkpoint NeMo.

El entrenamiento del piloto parte de `espnet/yodas2` (CC-BY-3.0), cuyas transcripciones se generaron mediante pseudo-etiquetado con `Qwen/Qwen3-ASR-1.7B` y se filtraron contra `openai/whisper-large-v3-turbo` exigiendo un CER normalizado menor o igual al 10 %, además de filtrado de malayo y de alucinaciones. La tasa de retención fue del 43,39 %, lo que dejó 272,74 horas limpias y 46.607 utterances. Añadiendo 11.637 copias con DSP WebRTC se llegó a 340,76 horas para el piloto. El autor documenta un ablation de tokenizer: mantener el vocabulario original de 8.192 tokens superó a entrenar uno nuevo de 1.536 tokens en todas las particiones (p = 0,000 en FLEURS indonesio mediante bootstrap emparejado) y preservó entre 7,15 y 9,38 puntos porcentuales más de recall en términos técnicos en inglés.

## Capacidades

- Transcripción de voz a texto en indonesio e inglés, incluyendo habla con cambio de código dentro de la misma frase.
- Manejo de formas coloquiales indonesias (`gak`, `udah`) sin normalizarlas a formas estándar, según el normalizador v1.0.0.
- Salida con mayúsculas mixtas y puntuación.
- Recall de términos técnicos en inglés del 92,86 % en las particiones de reunión y del 87,50 % en sesiones privadas de Zoom/Teams.
- Cero alucinaciones en la partición de silencio y no-habla (`silence_nonspeech_test`, 40 utterances).
- Inferencia en GPU con NeMo y en CPU con `sherpa-onnx` (transducer offline, greedy search).
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de modelo generativo: es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones técnicas bilingües: el modelo está entrenado específicamente sobre reuniones indonesio-inglés y mantiene un WER del 14,29 % en `meeting_jaksel_dev`, por lo que puede generar actas o subtítulos de sesiones donde se mezcla terminología técnica en inglés con indonesio coloquial.
- Subtitulado en tiempo real con GPU: la tasa de 1.103,9x tiempo real en `bf16` con CUDA Graph sobre RTX PRO 6000 permite procesar streams de audio muy por encima de la demanda en directo, dejando margen para lotes o múltiples canales.
- Despliegue en servidores sin GPU: la exportación ONNX FP32 corre a 54,7x tiempo real con 8 hilos de CPU y un WER global del 27,37 %, adecuada para transcripción por lotes en infraestructura estándar.
- Análisis de llamadas de soporte en Indonesia: el modelo transcribe audio telefónico o de VoIP; conviene validar antes el rendimiento en ruido, ya que en la partición con ruido sintético agresivo (`meeting_webrtc_dev`) el WER sube al 46,87 %.
- Generación de corpus etiquetados: el pipeline de pseudo-etiquetado con Qwen3-ASR y filtrado por CER contra Whisper puede reutilizarse para producir datos de entrenamiento adicionales en dominios concretos.
- Investigación en ASR de code-switching: el ablation de tokenizer documentado (8.192 frente a 1.536 tokens) sirve como referencia metodológica para quien ajuste modelos ASR multilingües con vocabularios heredados.
- Integración en pipelines de transcripción offline: los ficheros ONNX y `tokens.txt` se cargan con `sherpa-onnx` sin dependencias de CUDA, lo que simplifica el empaquetado en contenedores.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint `v0.1-pilot`, normalizador v1.0.0, decodificación NeMo `bf16`). Ninguno está verificado de forma independiente.

| Partición | Utterances | WER normalizado | CER normalizado | Recall términos EN | Alucinación en silencio |
|---|---:|---:|---:|---:|---:|
| `meeting_jaksel_dev` (indonesio + inglés) | 29 | 14,29 % | 4,25 % | 92,86 % | n/a |
| Sesiones privadas Zoom/Teams | 61 | 17,26 % | 6,33 % | 87,50 % | n/a |
| `meeting_spontaneous_dev` | 250 | 17,64 % | 4,83 % | 92,86 % | n/a |
| `fleurs_id_dev` (`google/fleurs` `id_id`) | 350 | 23,75 % | 5,96 % | n/a | n/a |
| `meeting_webrtc_dev` (ruido sintético agresivo) | 150 | 46,87 % | 22,24 % | 64,29 % | n/a |
| `silence_nonspeech_test` | 40 | n/a | n/a | n/a | 0,00 % |

Referencia del modelo base sin ajuste: `nvidia/parakeet-tdt-0.6b-v3` obtiene 93,78 % de WER y 41,92 % de CER en `fleurs_id_dev` con el mismo scorer.

Ablation de tokenizer (4.000 pasos sobre 340,76 horas):

| Partición | BPE 8.192 original | BPE 1.536 propio |
|---|---:|---:|
| `meeting_jaksel_dev` WER / recall EN | 14,29 % / 92,86 % | 16,14 % / 85,71 % |
| Zoom/Teams privadas WER / recall EN | 17,26 % / 87,50 % | 19,61 % / 78,13 % |
| `meeting_spontaneous_dev` WER / recall EN | 17,64 % / 92,86 % | 18,46 % / 85,71 % |
| `fleurs_id_dev` WER | 23,75 % | 25,90 % |
| Alucinaciones en `silence_nonspeech_test` | 0,00 % | 2,50 % |

Paridad entre runtimes (640 utterances, 5 particiones, 8.809,72 s de audio):

| Runtime | Tamaño | Velocidad (RTFx) | WER global | WER Zoom/Teams | WER Jaksel |
|---|---:|---:|---:|---:|---:|
| NeMo PyTorch (`bf16`, CUDA Graph, G4) | 2,51 GB | 1.103,9x | 26,68 % | 17,26 % | 14,29 % |
| `sherpa-onnx` FP32 (CPU, 8 hilos) | 2,50 GB | 54,7x | 27,37 % | 17,68 % | 14,39 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada explícitamente; con ~600 M de parámetros en `bf16` el peso del modelo ronda los 1,2 GB, por lo que la huella de memoria es modesta, pero el autor no publica cifras de VRAM.
- GPU recomendadas: el autor reporta la medición de throughput sobre RTX PRO 6000 Blackwell (partición G4) con CUDA Graph. Cualquier GPU NVIDIA compatible con `bf16` y CUDA debería servir; no se publican cifras para A100, H100 ni RTX 4090.
- GPU de consumo: por tamaño de modelo (~600 M) es esperable que quepa en GPU de consumo con 8 GB o más, aunque no hay medición publicada que lo confirme.
- Despliegue en GPU: NVIDIA NeMo (`nemo_toolkit[asr]`), con decodificación greedy y CUDA Graph.
- Despliegue en CPU: `sherpa-onnx` con los ficheros ONNX FP32, modo `OfflineRecognizer.from_transducer`, `greedy_search`, `num_threads` configurable (8 hilos en la medición del autor).
- Latencia y throughput: 1.103,9x tiempo real en GPU `bf16` y 54,7x tiempo real en CPU con 8 hilos. El coste en calidad del paso a CPU es de 0,69 puntos de WER global (26,68 % a 27,37 %).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER FLEURS id dev | Licencia | Formatos |
|---|---|---:|---:|---|---|
| Beo TDT 0.6B (`v0.1-pilot`) | ~600 M | id, en (code-switching) | 23,75 % | CC-BY-4.0 | NeMo, ONNX |
| `nvidia/parakeet-tdt-0.6b-v3` (base) | ~600 M | multilingüe (incluye id) | 93,78 % | CC-BY-4.0 | NeMo |
| `openai/whisper-large-v3-turbo` | no disponible en la información | multilingüe | no disponible | no disponible en la información | no disponible |

La comparación con Whisper es solo cualitativa: el autor lo usa como filtro de calidad en el pipeline de datos, pero no publica una evaluación comparativa directa de WER frente a él.

## Limitaciones y advertencias

- El checkpoint publicado es `v0.1-pilot`, entrenado con 273 horas limpias; el `v1.0` con ~1.850 horas aún estaba en entrenamiento en el momento de la model card.
- El rendimiento se degrada notablemente con ruido: 46,87 % de WER en `meeting_webrtc_dev` con ruido sintético agresivo, frente a 14-18 % en condiciones limpias.
- Las particiones de evaluación son pequeñas (29 utterances en `meeting_jaksel_dev`, 61 en Zoom/Teams), lo que implica alta varianza en las métricas.
- Los resultados no están verificados de forma independiente (`verified: false` en el model-index).
- Solo cubre indonesio e inglés; no hay soporte para otras lenguas ni evaluación fuera de ese par.
- Riesgo de alucinación en tramos de silencio: se reporta 0,00 % en la partición de prueba, pero es una muestra de 40 utterances y el ablation con otro tokenizer mostró 2,50 %, lo que indica sensibilidad al vocabulario.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar también las condiciones del modelo base y del dataset `espnet/yodas2` (CC-BY-3.0) si se redistribuye.
- El modelo no es generativo: no admite instrucciones, tool calling ni razonamiento; cualquier caso de uso que requiera esas capacidades necesita un LLM adicional.
- El repositorio ocupa 7,6 GB e incluye tanto el checkpoint NeMo como la exportación ONNX; conviene descargar solo los patrones necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xavrir/beo-tdt-0.6b-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset de entrenamiento: `espnet/yodas2` (referenciado en la model card, sin URL explícita)
- Dataset de evaluación: `google/fleurs`, configuración `id_id` (referenciado en la model card, sin URL explícita)
- Modelo de pseudo-etiquetado: `Qwen/Qwen3-ASR-1.7B` (referenciado en la model card, sin URL explícita)
- Modelo de filtrado: `openai/whisper-large-v3-turbo` (referenciado en la model card, sin URL explícita)
- Runtime CPU: `sherpa-onnx` (referenciado en la model card, sin URL explícita)
