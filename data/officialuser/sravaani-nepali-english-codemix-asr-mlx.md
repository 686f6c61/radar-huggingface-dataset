# officialuser/sravaani-nepali-english-codemix-asr-MLX

## Resumen

SraVaani Nepali-English Code-Mix ASR (MLX FP16) es una conversión a Apple MLX en `float16` del checkpoint de NVIDIA NeMo `ailabpvtltd/sravaani-nepali-english-codemix-asr`, un modelo de reconocimiento automático del habla (ASR) especializado en habla con mezcla de idiomas nepalí-inglés (code-mixing). El modelo original es un fine-tune de `ARTPARK-IISc/SraVaani-1.0` sobre 12 épocas, orientado a transcripción de audio donde el hablante alterna entre nepalí e inglés dentro de la misma conversación.

La conversión MLX reduce el checkpoint original de FP32 (~1,2 GB) a safetensors `float16` (~600 MB), con el objetivo de habilitar inferencia local rápida en Apple Silicon (M1/M2/M3/M4). El modelo tiene 448.783.255 parámetros y emplea la arquitectura FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`), una variante de conformer optimizada para ASR que combina reconocimiento transductor (RNN-T) y CTC con tokenización BPE.

Su relevancia radica en cubrir un caso de uso poco frecuente en la oferta open source: ASR code-mixed nepalí-inglés ejecutable localmente en hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecHybridRNNTCTCBPEModel`) |
| Parámetros totales | 448.783.255 (~448,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información) |
| Tipos de cuantización | `float16` (MLX safetensors); checkpoint original en FP32 |
| Idiomas soportados | nepalí (`ne`), inglés (`en`), con soporte de code-mixing |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (`float16`); checkpoint original `.nemo` (FP32) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer-TDT, una arquitectura de tipo conformer (transformer con convoluciones depthwise) diseñada para ASR de alta eficiencia. El checkpoint es de tipo híbrido `EncDecHybridRNNTCTCBPEModel`, que combina decodificación transductora (RNN-T) y CTC sobre representaciones BPE, lo que permite flexibilidad en el decodificador y buen rendimiento en streaming o transcripción completa.

El modelo original es un fine-tune de `ARTPARK-IISc/SraVaani-1.0` sobre 12 épocas, especializado en habla code-mixed nepalí-inglés. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF/DPO (en ASR estos métodos no son habituales; el entrenamiento suele ser supervisado con pares audio-transcripción). La conversión a MLX `float16` es una cuantización de precisión, no un reentrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en nepalí, inglés y habla code-mixed nepalí-inglés.
- Transcripción de audio mediante la librería `parakeet-mlx` (`from_pretrained` + `transcribe`).
- Decodificación híbrida RNNT/CTC sobre tokens BPE.
- Inferencia local en Apple Silicon (M1/M2/M3/M4) con MLX.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones bilingües nepalí-inglés: el modelo está entrenado específicamente para code-mixing, por lo que puede transcribir conversaciones donde los hablantes alternan entre ambos idiomas sin segmentar manualmente por idioma.
- Subtitulado local en Apple Silicon: al ejecutarse con MLX en un Mac, permite generar subtítulos de audio en tiempo casi real (RTFx ~21,6x en M2 Max según la model card) sin enviar audio a la nube, útil por privacidad.
- Atención al cliente en nepalí con términos técnicos en inglés: llamadas o chats de voz donde el cliente usa inglés para productos o marcas y nepalí para el resto; el modelo transcribe ambos sin cambios de modelo.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la API `transcribe` permite iterar sobre ficheros WAV; con 448,8 M de parámetros y ~600 MB en FP16 cabe en memoria de un portátil Apple.
- Investigación en ASR code-mixed: como checkpoint open source (sujeto a la licencia del modelo base) sirve de base para fine-tuning o evaluación en datasets nepalí-inglés.
- Transcripción de contenido multimedia para accesibilidad: generar transcripciones de pódcasts o vídeos en nepalí-inglés en un Mac local, sin coste de API.
- Prototipado de aplicaciones de voz en iOS/macOS: MLX es el stack nativo de Apple para inferencia en silicio propio, lo que facilita integrar el modelo en apps locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de latencia en Apple M2 Max: tiempo de carga del modelo de 0,09 s y transcripción de un audio de 30 s en 1,388 s, lo que equivale a un RTFx de 21,6x (21,6 veces más rápido que tiempo real).

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~600 MB para los pesos en `float16` (tamaño del repo 0,9 GB), más overhead de runtime MLX; el checkpoint original FP32 ocupa ~1,2 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; no está pensado para GPUs NVIDIA (para eso existe el checkpoint NeMo original).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPUs dedicadas NVIDIA/AMD en este formato.
- Opciones de despliegue: `parakeet-mlx` (librería Python con `from_pretrained` y `transcribe`); el checkpoint original `.nemo` se despliega con NVIDIA NeMo.
- Latencia y throughput: en M2 Max, carga 0,09 s y RTFx 21,6x sobre audio de 30 s (según la model card). No hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SraVaani Nepali-English Code-Mix ASR (MLX FP16) | 448,8 M | no disponible | ne, en (code-mix) | no disponible | MLX safetensors |
| SraVaani Nepali-English Code-Mix ASR (original NeMo) | 448,8 M | no disponible | ne, en (code-mix) | no disponible | `.nemo` FP32 |
| SraVaani-1.0 (base) | no disponible | no disponible | no disponible | no disponible | NeMo |
| Whisper (large-v3) | ~1.550 M | 30 s de audio | multilingüe (incluye ne, en) | MIT (según versión) | safetensors/GGUF/MLX |

Nota: Whisper large-v3 es un comparable genérico de ASR multilingüe, pero no está especializado en code-mixing nepalí-inglés; los datos de licencia y parámetros de SraVaani-1.0 no están en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base `ailabpvtltd/sravaani-nepali-english-codemix-asr` y de `ARTPARK-IISc/SraVaani-1.0` antes de usarlo en producción.
- Solo cubre nepalí e inglés; no es un modelo multilingüe general y fallará o degradará en otros idiomas.
- Es una conversión `float16`: puede haber pérdida mínima de precisión frente al checkpoint FP32 original, aunque no se documenta evaluación comparativa.
- Depende de `parakeet-mlx` y de Apple Silicon; no es portable a CUDA sin volver al checkpoint NeMo original.
- No se documentan sesgos, tasa de alucinación ni métricas WER/CER en la información disponible.
- La ventana de audio y el comportamiento en audios largos no están especificados; la model card usa un ejemplo de 30 s.
- El modelo está orientado a ASR puro; no soporta traducción, diarización ni otras tareas.

## Enlaces

- Hugging Face (conversión MLX): https://huggingface.co/officialuser/sravaani-nepali-english-codemix-asr-MLX
- Modelo base NeMo: https://huggingface.co/ailabpvtltd/sravaani-nepali-english-codemix-asr
- Modelo base original SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Librería `parakeet-mlx`: `pip install -U parakeet-mlx` (no se proporciona URL en la información disponible)
