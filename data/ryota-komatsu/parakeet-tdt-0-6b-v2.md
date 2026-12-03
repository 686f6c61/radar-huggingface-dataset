# ryota-komatsu/parakeet-tdt-0.6b-v2

## Resumen

Parakeet TDT 0.6B V2 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por NVIDIA, publicado originalmente bajo el identificador `nvidia/parakeet-tdt-0.6b-v2` y redistribuido en este repositorio por el usuario `ryota-komatsu`. Con 617,8 millones de parámetros, está diseñado para transcripción de alta calidad con puntuación automática, capitalización y predicción precisa de marcas temporales a nivel de palabra. Emplea una arquitectura FastConformer XL combinada con un decodificador TDT (Token-and-Duration Transducer), lo que le permite procesar segmentos de audio de hasta 24 minutos en una sola pasada.

El modelo resuelve el problema de la transcripción precisa y eficiente de audio en inglés, incluyendo dominios exigentes como reuniones, earnings calls, discursos y audio espontáneo. Su relevancia actual radica en su equilibrio entre tamaño (0,6B parámetros), velocidad (RTFx de 3380 en el leaderboard HF-Open-ASR con batch de 128) y calidad (WER de 1,69 en LibriSpeech clean). Está entrenado con atención completa, no con atención local en ventanas, lo que simplifica el despliegue y mejora la coherencia en transcripciones largas.

La licencia CC-BY-4.0 permite uso comercial y no comercial con atribución, lo que lo hace apto para integración en productos. Existe una versión posterior, `nvidia/parakeet-tdt-0.6b-v3`, multilingüe (25 idiomas europeos), que el autor referencia como sucesora. Este repositorio concreto acumula 234 descargas y 0 likes, lo que sugiere que es una réplica de un modelo oficial más que una publicación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer XL con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 617.875.078 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 24 minutos en una sola pasada; sin contexto textual |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería NeMo) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer XL, una variante del Transformer Conformer optimizada para eficiencia en ASR mediante downsampling de la secuencia de entrada. Sobre el encoder se sitúa un decodificador TDT, que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un Transducer clásico y mejora la velocidad de inferencia. El modelo se entrenó con atención completa (no local), lo que permite transcribir segmentos largos de hasta 24 minutos sin fragmentación.

Los datos de entrenamiento provienen de los conjuntos `nvidia/Granary` y `nvidia/nemo-asr-set-3.0`, según declara la model card. No se especifica en la información disponible el número exacto de horas de audio, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (poco habituales en ASR). Las innovaciones destacables son la decodificación TDT, la predicción de marcas temporales a nivel de palabra, la puntuación y capitalización automáticas, y un rendimiento robusto en números hablados y transcripción de letras de canciones.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y capitalización automáticas.
- Predicción de marcas temporales a nivel de palabra.
- Procesamiento de audio de hasta 24 minutos en una sola pasada gracias a la atención completa.
- Buen rendimiento en números hablados y en transcripción de letras de canciones.
- Alta velocidad de inferencia: RTFx de 3380 en HF-Open-ASR con batch de 128.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidades multilingües limitadas al inglés en esta versión (la v3 añade 25 idiomas europeos).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones: el modelo puede procesar audio de hasta 24 minutos en una sola pasada, lo que encaja con la duración típica de una reunión y evita la fragmentación manual; su WER de 11,16 en AMI (ihm) lo hace viable para actas automáticas.
- Subtitulado y generación de transcripciones con timestamps: las marcas temporales a nivel de palabra permiten alinear subtítulos con precisión en vídeos, pódcast o clases grabadas.
- Análisis de earnings calls: con un WER de 11,15 en Earnings-22, es adecuado para transcribir llamadas financieras y alimentar pipelines de análisis de sentimiento o extracción de entidades.
- Atención al cliente automatizada: la transcripción con puntuación y capitalización facilita el post-procesado y el análisis de conversaciones multi-turno en centros de contacto.
- Indexación y búsqueda de archivos de audio: al generar texto con timestamps, permite construir índices buscables sobre archivos de audio largos (archivos de radio, grabaciones legales, entrevistas).
- Transcripción de contenido multimedia para accesibilidad: generación de subtítulos para vídeos en inglés con puntuación correcta, útil para plataformas de accesibilidad y cumplimiento normativo.
- Procesamiento por lotes de audio a gran escala: el RTFx de 3380 con batch de 128 permite transcribir grandes volúmenes de audio en clústeres con GPU en tiempos reducidos.
- Transcripción de letras de canciones y contenido musical: la model card destaca robustez específica en este dominio, útil para plataformas musicales o karaoke.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (WER, menor es mejor):

| Dataset | Test WER |
|---|---|
| LibriSpeech (clean) | 1,69 |
| LibriSpeech (other) | 3,19 |
| SPGI Speech | 2,17 |
| TED-LIUM v3 | 3,38 |
| Vox Populi (en) | 5,95 |
| GigaSpeech | 9,74 |
| Earnings-22 | 11,15 |
| AMI (Meetings, ihm) | 11,16 |

El autor declara además un RTFx de 3380 en el leaderboard HF-Open-ASR con batch de 128. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 617,8 millones de parámetros; en FP16 requiere aproximadamente 1,3 GB solo para pesos, más memoria para activaciones y buffers de audio. En la práctica, se recomienda al menos 4-8 GB de VRAM para audio largo.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para máximo throughput; RTX 3090, RTX 4080 o A10 también son viables.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; incluso en GPUs con 6-8 GB para segmentos cortos.
- Opciones de despliegue: NeMo Toolkit (librería nativa), NVIDIA Riva, NVIDIA NIM; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (son frameworks para LLM, no para ASR).
- Latencia y throughput: RTFx de 3380 con batch de 128 en HF-Open-ASR, lo que implica procesar aproximadamente 3380 segundos de audio por segundo de cómputo en ese régimen; la latencia real depende de la GPU y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v2 (este) | 617,8 M | hasta 24 min | en | CC-BY-4.0 | FastConformer-TDT, timestamps, puntuación |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible en la información | no disponible | 25 idiomas europeos | no disponible | Sucesor multilingüe referenciado por el autor |
| Whisper large-v3 (OpenAI) | ~1550 M | 30 s por ventana | multilingüe | MIT (según versión) | Arquitectura encoder-decoder Transformer; requiere fragmentación para audio largo |
| Canary-1B (NVIDIA) | ~1000 M | no disponible | multilingüe | CC-BY-4.0 | ASR y traducción; comparable en ecosistema NeMo |

La comparativa con Whisper large-v3 y Canary-1B se ofrece como referencia de categoría; los datos concretos de rendimiento de esos modelos no se han verificado en la información disponible para esta ficha.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas (para ello existe la v3).
- Es un modelo ASR puro: no genera texto libre, no razona, no hace tool calling ni agentes.
- Riesgo de alucinación inherente a los modelos ASR: puede generar texto plausible en segmentos con ruido, silencio o audio ininteligible.
- Sesgos potenciales derivados de los datasets de entrenamiento (Granary, NeMo ASR Set 3.0): posibles diferencias de WER según acento, género, edad o dominio.
- Limitación de duración: aunque soporta hasta 24 minutos, audios más largos requieren segmentación manual.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a NVIDIA y no concede garantías; revisar términos para productos derivados.
- Este repositorio es una redistribución por `ryota-komatsu`; para producción se recomienda usar el repositorio oficial `nvidia/parakeet-tdt-0.6b-v2` o la versión v3.
- No se documentan cuantizaciones oficiales (GGUF, ONNX, etc.); el despliegue está ligado al ecosistema NeMo.
- El rendimiento RTFx declarado depende del batch y de la duración del audio; no debe extrapolarse linealmente a otros regímenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryota-komatsu/parakeet-tdt-0.6b-v2
- Repositorio oficial NVIDIA v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Sucesor multilingüe v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/parakeet-tdt-0.6b-v2
- Documentación NeMo ASR: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Documentación NeMo Framework: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html
- Paper FastConformer (arxiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arxiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper relacionado (arxiv:2406.00899): https://arxiv.org/abs/2406.00899
- Paper relacionado (arxiv:2410.01036): https://arxiv.org/abs/2410.01036
- Paper relacionado (arxiv:2505.13404): https://arxiv.org/abs/2505.13404
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
- NVIDIA Developer Portal: https://developer.nvidia.com
- NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- NVIDIA Riva Speech: https://developer.nvidia.com/riva
