# nurikw3/stt_kk_ru_fastconformer_kazmedspeech

## Resumen

`nurikw3/stt_kk_ru_fastconformer_kazmedspeech` es un modelo de reconocimiento automático del habla (ASR) para kazajo y ruso, especializado en habla médica con alternancia de idiomas (code-switching) entre ambas lenguas. Lo publica el usuario nurikw3 como ajuste fino del modelo base `nvidia/stt_kk_ru_fastconformer_hybrid_large`, entrenado sobre la partición `recorded` del conjunto de datos KazMedSpeech (132,8 horas, 31.891 clips; no se usó el subconjunto sintético).

El modelo tiene 115 millones de parámetros y emplea una arquitectura FastConformer híbrida con cabezas TDT (Transducer) y CTC. Su relevancia radica en que iguala o supera ligeramente al mejor sistema publicado con el conjunto de datos (Whisper large-v3-turbo ajustado, ~809 millones de parámetros) con un modelo aproximadamente 7 veces más pequeño, lo que reduce de forma notable los requisitos de cómputo y memoria para despliegue en producción.

El repositorio incluye, además del checkpoint en formato NeMo, un modelo de lenguaje n-grama de 6-gramas a nivel de tokens (`kmed_tok6.arpa`) para decodificación con beam search y fusión superficial, y los ficheros JSON con las métricas de cada configuración evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida con cabezas TDT (Transducer) y CTC |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio de 16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk), ruso (ru), con code-switching kazajo-ruso |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.nemo` (checkpoint NeMo); LM auxiliar en `.arpa` |
| Tamano del repositorio | 0,6 GB |
| Tokenizador | SentencePiece unigram, 1024 tokens |
| Frecuencia de muestreo | 16 kHz mono |
| Modelo base | nvidia/stt_kk_ru_fastconformer_hybrid_large |
| Conjunto de datos de ajuste | NU-UWaterloo-MedAI/KazMedSpeech (split `recorded`) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante de Conformer con downsampling de la secuencia de entrada que reduce el coste computacional del codificador. Sobre el codificador se sitúan dos cabezas de decodificación: una cabeza TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, y una cabeza CTC, aproximadamente 40 veces más rápida en inferencia con un coste de ~0,5 puntos de WER. Ambas cabezas comparten el codificador, lo que permite elegir el compromiso entre velocidad y precisión en tiempo de despliegue.

El ajuste fino se realizó exclusivamente sobre la partición `recorded/train` de KazMedSpeech (31.891 clips, 132,8 horas). Los objetivos se normalizaron con el normalizador oficial `kk-v1` del conjunto de datos y se conservó el tokenizador original del modelo base (SentencePiece unigram, 1024 tokens). No se empleó el subconjunto sintético del dataset. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación, ni sobre el número total de tokens de audio procesados durante el ajuste.

Como innovación práctica, el repositorio distribuye un modelo de lenguaje de 6-gramas a nivel de tokens (interpolación Kneser-Ney) construido a partir de las transcripciones de entrenamiento, utilizable con el `NGramGPULanguageModel` de NeMo para beam search con fusión superficial (α = 0,05). El autor advierte que pesos de LM ≥ 0,1 empeoran los resultados en dev, probablemente porque el LM se solapa con el LM interno de la red de predicción del modelo.

## Capacidades

- Reconocimiento automático del habla en kazajo y ruso, incluyendo enunciados con alternancia de idiomas dentro de la misma frase.
- Transcripción de vocabulario médico especializado (términos clínicos), con métrica específica de tasa de error en términos (TER).
- Dos modos de decodificación seleccionables: TDT (mayor precisión) y CTC (mayor velocidad, ~40× más rápida).
- Decodificación con beam search y LM n-grama de 6-gramas mediante fusión superficial.
- Salida en cirílico en minúsculas, sin puntuación; se conservan caracteres latinos cuando aparecen en los datos de entrenamiento.
- Entrada de audio a 16 kHz mono.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido (es un modelo ASR puro).

## Casos de uso

- Dictado clínico en consulta: transcripción de notas médicas dictadas por profesionales sanitarios en kazajo, ruso o mezcla de ambos, aprovechando el ajuste específico sobre vocabulario médico y la ventana de audio sin límite fijo del codificador FastConformer.
- Documentación hospitalaria automatizada: conversión de grabaciones de anamnesis y evolución de pacientes en texto estructurado, con la cabeza TDT y beam search + LM para maximizar la precisión en términos clínicos (TER de 21,10 % en test).
- Sistemas de transcripción en tiempo real o de baja latencia: uso de la cabeza CTC, ~40× más rápida que TDT, en aplicaciones donde el coste de ~0,5 puntos de WER adicional es aceptable, como subtitulado en directo de sesiones clínicas.
- Asistentes de voz para personal sanitario: integración en aplicaciones de historia clínica electrónica que permiten dictar diagnósticos y tratamientos en un entorno bilingüe kazajo-ruso.
- Análisis de llamadas o grabaciones de telemedicina: transcripción por lotes de conversaciones médico-paciente para posterior extracción de información, con despliegue en GPU mediante NeMo.
- Investigación en ASR multilingüe y code-switching: el modelo sirve como referencia reproducible (checkpoint y LM incluidos) para estudiar alternancia de idiomas en dominios especializados.
- Evaluación de calidad asistencial: transcripción masiva de grabaciones para auditar terminología médica, usando la métrica TER como indicador de fidelidad en términos clínicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la partición `recorded/test` de KazMedSpeech (719 clips, 3,0 h), tras la normalización oficial `kk-v1`. Errores en %, menor es mejor.

| Sistema | Parámetros | Decodificación | WER | TER |
|---|---:|---|---:|---:|
| Este modelo, cabeza TDT | 115 M | beam 4 + LM 6-gramas (α = 0,05) | 15,41 | 21,10 |
| Este modelo, cabeza TDT | 115 M | greedy | 15,67 | 21,68 |
| Este modelo, cabeza CTC | 115 M | greedy | 16,16 | 23,26 |
| Whisper large-v3-turbo ajustado (paper del dataset) | ~809 M | greedy | 15,8 | 21,9 |
| OmniASR LLM 1B v2 ajustado (paper del dataset) | ~1 B | greedy | 17,6 | 23,8 |
| MMS 1B ajustado (paper del dataset) | ~1 B | greedy | 23,1 | 35,0 |
| Modelo base sin ajustar, TDT | 115 M | greedy | 22,43 | 27,69 |

Partición `recorded/dev` (645 clips, 2,7 h):

| Sistema | Decodificación | WER | TER |
|---|---|---:|---:|
| Este modelo, TDT | beam 4 + LM 6-gramas (α = 0,05) | 14,82 | 20,41 |
| Este modelo, TDT | greedy | 14,94 | 20,93 |
| Este modelo, CTC | greedy | 15,51 | 21,73 |
| Modelo base sin ajustar, TDT | greedy | 22,28 | 28,53 |

Desglose por idioma en test (TDT greedy): kazajo dominante sin alternancia 14,02 WER; ruso dominante 12,68 WER; code-switching 17,94 WER.

Notas del autor: los ajustes de decodificación (tamaño de beam, peso del LM) se eligieron solo en dev y test se decodificó una única vez. La ventaja sobre el mejor sistema publicado es pequeña (−0,4 WER / −0,8 TER con beam + LM; −0,1 / −0,2 greedy) y debe interpretarse como "igual o ligeramente mejor", no como una mejora decisiva. El phrase boosting de términos médicos con el árbol de boosting de NeMo empeoró tanto WER como TER en todos los pesos probados y no se recomienda con este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~0,6 GB en disco (115 M de parámetros); la VRAM real depende del framework y del tamaño de lote, pero cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; modelos como A100, H100, L4 o RTX 4090 son sobredimensionados para este modelo, aunque permiten lotes grandes. Una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 4 GB de VRAM.
- Opciones de despliegue: NeMo (`pip install "nemo_toolkit[asr]"`), con `ASRModel.from_pretrained`. El LM n-grama requiere `NGramGPULanguageModel` de NeMo (GPU). No se indica soporte para llama.cpp, Ollama ni vLLM, ya que el formato `.nemo` no es GGUF.
- Latencia y throughput: la cabeza CTC es ~40× más rápida que TDT, con un coste de ~0,5 puntos de WER. No se publican cifras absolutas de latencia ni de throughput (RTF, segundos de audio por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER test (KazMedSpeech) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (TDT, beam + LM) | 115 M | kk, ru | 15,41 | cc-by-4.0 | Hugging Face (NeMo) |
| Whisper large-v3-turbo ajustado | ~809 M | multilingüe | 15,8 | no disponible en la información | paper del dataset |
| OmniASR LLM 1B v2 ajustado | ~1 B | multilingüe | 17,6 | no disponible en la información | paper del dataset |
| MMS 1B ajustado | ~1 B | multilingüe | 23,1 | no disponible en la información | paper del dataset |
| nvidia/stt_kk_ru_fastconformer_hybrid_large | 115 M | kk, ru | 22,43 | no disponible en la información | Hugging Face |

La comparativa muestra que este modelo obtiene el mejor WER y TER de la tabla con el menor número de parámetros, aproximadamente 7 veces menos que Whisper large-v3-turbo.

## Limitaciones y advertencias

- El margen sobre el mejor sistema publicado es muy pequeño (−0,1 WER greedy, −0,4 WER con beam + LM en 719 clips); no debe presentarse como una mejora decisiva.
- El modelo está especializado en habla médica kazajo-rusa; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de modelos generalistas.
- El WER en code-switching (17,94) es notablemente peor que en kazajo dominante (14,02) o ruso dominante (12,68).
- La salida es en minúsculas y sin puntuación; si se necesita texto con puntuación o mayúsculas, hay que aplicar un postprocesado externo.
- El phrase boosting de términos médicos empeora los resultados y no se recomienda con este modelo.
- Pesos del LM ≥ 0,1 empeoran los resultados en dev por solapamiento con el LM interno del modelo.
- Riesgo de alucinación y errores en términos médicos: el TER de 21,10 % implica que aproximadamente uno de cada cinco términos médicos de referencia no aparece en la hipótesis, lo que exige revisión humana en contextos clínicos.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero no se incluye información sobre sesgos demográficos ni sobre el origen exacto de los datos de entrenamiento del modelo base.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No se dispone de información sobre cuantización ni sobre despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nurikw3/stt_kk_ru_fastconformer_kazmedspeech
- Modelo base: https://huggingface.co/nvidia/stt_kk_ru_fastconformer_hybrid_large
- Conjunto de datos KazMedSpeech: https://huggingface.co/datasets/NU-UWaterloo-MedAI/KazMedSpeech
- Ficheros del repositorio: `stt_kk_ru_fastconformer_kazmedspeech.nemo`, `kmed_tok6.arpa`, `eval/*.json` (disponibles en la misma URL del modelo)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs o demos.
