# vasanth009/gemma4-e4b-diar-v26-halo-candidate

## Resumen

`gemma4-e4b-diar-v26-halo-candidate` es un ajuste fino de `google/gemma-4-E4B-it` desarrollado por el usuario de Hugging Face vasanth009 dentro del marco White Circle Halo (versión 1.3.0, rol `ft-gemma`). El modelo está especializado en diarización de hablantes con solapamiento y transcripción con marcas de tiempo en una sola pasada, sin depender de VAD, diarizador ni separador de forma de onda externos. Su salida sigue un formato estricto de anclas temporales monotónicas (`@SS.s <spkN> texto`) con TrueCase y puntuación.

Parte de la familia Gemma 4, con una arquitectura multimodal any-to-any (texto, imagen y audio) y un tamaño de pesos de aproximadamente 7.941.100.874 parámetros según los metadatos del Hub; la model card declara 4.5B efectivos y 8.0B incluyendo embeddings. Se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería transformers, con un tamaño de repositorio de 15.9 GB.

Su relevancia actual radica en que aborda un problema clásico de los pipelines de ASR en producción, la separación de hablantes solapados con marcas de tiempo coherentes, mediante un modelo único en lugar de una cadena de componentes. La model card reporta además que el ajuste no degrada el razonamiento general del modelo base, con una mejora declarada en GSM8K de 36.0% a 80.0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any basada en Gemma 4 (detalle de capas y atención no disponible) |
| Parametros totales | 7.941.100.874 (metadatos del Hub); la model card declara 4.5B efectivos y 8.0B con embeddings |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible en metadatos; la model card menciona ASR con acentos de Singapur y globales, y evaluaciones en inglés (FLEURS-en, Earnings-22) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it`, un modelo multimodal any-to-any de la familia Gemma 4 con soporte de imagen, texto y audio. El ajuste se realizó íntegramente en White Circle Halo 1.3.0 sobre 4 GPU H200 con FSDP2, activando `HALO_WRAPPER_FLCE=1`, lo que según la model card aporta un +55.1% de rendimiento y una reducción de 23.7 GB de VRAM. Tras el ajuste supervisado se aplicó un RLVR de 35 pasos con doble régimen (DER y anti-bucle) y una restricción denominada Frozen Fortress que congela los tensores del modelo base para evitar olvido catastrófico (se reportan 0 de 790 tensores derivados).

La innovación técnica principal es la generación de marcas de tiempo estrictamente monotónicas hacia adelante (`monotonic_ts`), que evita saltos hacia atrás en el tiempo y reduce los bucles de repetición al 2.0%, permitiendo reconstruir intervalos de hablantes solapados. El modelo produce TrueCase y puntuación, y rechaza silencios con la etiqueta `[NO_SPEECH]`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Reconocimiento automático de voz (ASR) con transcripción con marcas de tiempo en formato `@SS.s <spkN> texto`.
- Diarización de hablantes en una sola pasada, incluido solapamiento de varios hablantes simultáneos.
- Marcas de tiempo monotónicas hacia adelante que evitan bucles de repetición.
- TrueCase y puntuación en la salida, con rechazo explícito de silencios (`[NO_SPEECH]`).
- Capacidad multimodal any-to-any: entrada de audio, imagen y texto.
- Buen rendimiento declarado en acentos de Singapur y globales, y en hablantes lejanos con bajo volumen.
- Razonamiento general preservado y mejorado (GSM8K declarado en 80.0%).
- No se documenta en la información disponible soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Transcripción de reuniones con solapamiento: el modelo separa hablantes que hablan a la vez y produce marcas de tiempo monotónicas, lo que permite generar actas con atribución de intervenciones sin un pipeline externo de diarización.
- Subtitulado y transcripción de contenido audiovisual: la salida TrueCase con puntuación y anclas temporales se puede volcar directamente a formatos de subtítulos, reduciendo el postprocesado.
- Análisis de llamadas de atención al cliente: al transcribir y separar agente y cliente en una sola pasada, facilita la evaluación de calidad y el cumplimiento sin montar VAD ni diarizador aparte.
- Investigación en reconocimiento de hablante y solapamiento: el modelo sirve como referencia para experimentos de diarización con solapamiento, dado que la model card publica métricas DER y cpWER comparables.
- Procesado de audio de campo (far-field): el modelo declara buena recuperación de hablantes lejanos con bajo volumen, útil en grabaciones de sala, aulas o entrevistas con micrófonos lejanos.
- Transcripción multilingüe con acentos: con rendimiento declarado en acentos de Singapur y globales, es adecuado para ASR en entornos con diversidad de acentos en inglés.
- Evaluación de modelos de audio en competición: al estar etiquetado para White Circle Halo (`ft-gemma`), sirve como punto de partida reproducible para participantes que quieran comparar o continuar el ajuste.

## Benchmarks y rendimiento

La model card publica los siguientes resultados (menor es mejor para cpWER, WER y DER; mayor es mejor para recuento de hablantes, recall y GSM8K):

| Benchmark | Base Gemma 4 E4B | Ours E4B (v26) | Ours E2B (v17i) | 30B Nemotron 3.5 + Diar | Cohere 2.0 + Pyannote |
|---|---|---|---|---|---|
| RWB-100 Whisper-norm cpWER ↓ | — | 49.82% | 58.61% | 40.90% | 43.89% |
| RWB-100 DER ↓ | — | 28.25% | — | 25.02% | 33.48% |
| RWB-100 Exact Speaker Count ↑ | — | 71.0% | — | 69.0% | 69.0% |
| Quiet Far-Speaker Recall ↑ | — | 35.62% | — | 28.90% | 34.40% |
| TrueCase & Punct. / Silence Refusal ↑ | — | 100% / 100% | 5.3% / 100% | 100% / — | 100% / — |
| VoxConverse DER ↓ (n=50) | — | 30.43% | 31.10% | — | — (Precision-3: 33.3%) |
| FLEURS-en Whisper-norm WER ↓ (n=100) | — | 6.84% | 9.01% | — | — |
| Earnings-22 Whisper-norm WER ↓ (n=100) | — | 13.08% | 16.39% | — | — |
| Halo-300 cpWER ↓ | — | 55.38% (±0.45) | 51.92% | 59.05% | 70.40% |
| Halo-300 DER ↓ | — | 45.55% (±0.22) | 36.17% | 63.14% | 56.21% |
| Halo-300 Exact Speaker Count ↑ | — | 41.00% | 46.78% | 34.00% | 29.00% |
| GSM8K Accuracy ↑ (n=50) | 36.0% | 80.0% | 64.0% | — | — |

Los datos proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7.941.100.874 parámetros en safetensors (15.9 GB de repositorio), la inferencia en precisión completa o bf16 requiere aproximadamente 16 GB solo para pesos, más memoria para activaciones y KV cache; las cuantizaciones no están documentadas.
- GPU recomendadas: el autor entrenó con 4 GPU H200. Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, una GPU de 24 GB (por ejemplo RTX 4090) podría alojar los pesos en bf16, pero no se documenta ni se garantiza.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B v26 (este modelo) | 7.94B (metadatos); 4.5B efectivos | No disponible | RWB-100 DER 28.25%; VoxConverse DER 30.43%; GSM8K 80.0% | Apache 2.0 | Hugging Face, safetensors |
| Gemma 4 E2B v17i (hermana) | 2.3B (5.1B con embeddings) | No disponible | RWB-100 cpWER 58.61%; Halo-300 DER 36.17% | Apache 2.0 | Hugging Face |
| 30B Nemotron 3.5 + Diar | 30B | No disponible | RWB-100 cpWER 40.90%; DER 25.02% | No disponible | No disponible |
| Cohere 2.0 + Pyannote | No disponible | No disponible | RWB-100 cpWER 43.89%; DER 33.48% | No disponible | No disponible |

La comparativa se basa en las cifras publicadas por el autor en la model card; las alternativas no están verificadas de forma independiente.

## Limitaciones y advertencias

- Los benchmarks provienen únicamente de la model card del autor y no cuentan con validación independiente.
- La longitud de contexto, los tipos de cuantización y los idiomas soportados no están documentados en los metadatos ni en la model card.
- El modelo está etiquetado como candidato (`candidate`) y con solo 31 descargas y 0 likes, lo que sugiere un estado experimental y poca validación comunitaria.
- El formato de salida (`@SS.s <spkN> texto`, `[NO_SPEECH]`) es específico del proyecto Halo; integrarlo en producción exige un parser dedicado.
- Los datos de entrenamiento y su composición no se detallan, por lo que no se puede evaluar el riesgo de sesgos de dominio o de acentos no cubiertos.
- Aunque la licencia es Apache 2.0, el modelo base `google/gemma-4-E4B-it` puede imponer condiciones adicionales que conviene revisar antes de un uso comercial.
- La model card menciona etiquetas think para el razonamiento interno; no se documenta cómo afectan al formato de salida en producción.
- El rendimiento en hablantes solapados en Halo-300 (DER 45.55%, recuento exacto 41.00%) es notablemente inferior al de la hermana E2B en ese escenario, por lo que la elección de tamaño debe ajustarse al caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/vasanth009/gemma4-e4b-diar-v26-halo-candidate
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano E2B v17i: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Demo interactiva (Space): https://huggingface.co/spaces/vasanth009/halo-gemma4-e2b-diarization
- Repositorio GitHub (rama work, ft-gemma): https://github.com/VasanthSreeram/halo/tree/work
- Space de optimización de kernels: https://huggingface.co/spaces/vasanth009/halo-opt-gemma-wrapper-flce
- Dataset de trayectorias de agente: https://huggingface.co/datasets/vasanth009/halo-gemma4-trajectories
- Perfil del autor: https://github.com/VasanthSreeram
