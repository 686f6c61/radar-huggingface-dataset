# thelabofferdi/enari-fon-fastconformer-v1

## Resumen

EnariLab Fon FastConformer CTC es un modelo de reconocimiento automático del habla (ASR) para fongbe (fon), una lengua tonal hablada en Benín, desarrollado por EnariLab (Cotonú, Benín). Se trata de un FastConformer con cabeza CTC y tokenizador BPE de 256 piezas más token en blanco, obtenido por ajuste fino del modelo inglés `nvidia/stt_en_fastconformer_ctc_large` sobre el corpus de voz J'aime Ma Langue Fongbe v1.

El modelo escribe fongbe con sus marcas de tono y el alfabeto propio (`ɖ`, `ɛ`, `ɔ`), lo que lo hace directamente utilizable para transcripción de una lengua con recursos escasos y sin dependencia de servicios comerciales. Su relevancia actual radica en que incluye variantes ONNX FP32 e INT8 listas para sherpa-onnx en CPU, con 137,6 MB de tamaño en INT8 y solo +0,34 puntos de WER frente a FP32, lo que lo acerca a despliegues locales sin GPU.

El entrenamiento se hizo sobre 240,73 horas y 655 hablantes del subconjunto `transcribed` (validado por lingüistas), con 18 capas de encoder, 15 épocas y 2,6 GPU-horas en una H100 SXM de 80 GB. La licencia es CC-BY-4.0 con atribución obligatoria a EnariLab, NVIDIA y J'aime Ma Langue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer CTC (18 capas de encoder, tokenizador BPE SentencePiece, 256 piezas + blank) |
| Parametros totales | no disponible (checkpoint NeMo de 441 MB; ONNX FP32 de 460 MB; ONNX INT8 de 137,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 (ONNX); checkpoints NeMo de 16 bits durante el entrenamiento |
| Idiomas soportados | fongbe (fon), con marcas de tono y alfabeto `ɖ`, `ɛ`, `ɔ` |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`), ONNX FP32 e INT8, SentencePiece (`.model`), KenLM (`lm.bin`) |
| Frecuencia de muestreo | 16 kHz mono |
| Modelo base | nvidia/stt_en_fastconformer_ctc_large |
| Dataset de entrenamiento | JaimeMaLangue/JML-fon-speech-v1 (subconjunto `transcribed`) |
| Librerias soportadas | NeMo (`EncDecCTCModelBPE`) y sherpa-onnx (`OfflineRecognizer.from_nemo_ctc`) |

## Arquitectura y entrenamiento

El modelo hereda de `stt_en_fastconformer_ctc_large` un encoder FastConformer de 18 capas con atención conformer y decodificador CTC, originalmente con 1.024 clases BPE. La cabeza se reemplazó por un vocabulario de 256 piezas BPE para fon más el token en blanco. No se documenta en la información disponible si se añadieron capas adicionales, mecanismos de decodificación especulativa o atención lineal.

El ajuste fino usó el subconjunto `transcribed` de JML-fon-speech-v1: 113.961 enunciados (240,73 h, 655 hablantes) en entrenamiento, 5.365 enunciados (11,12 h, 30 hablantes) en validación y 457 enunciados (0,95 h, 31 hablantes no vistos) en test; las líneas `unt_` se incluyeron en train y dev. Se entrenó durante 15 épocas con lr 1e-4, AdamW (0,9/0,98), weight decay 1e-3, schedule coseno con 200 pasos de warmup, batch 32 y precisión de 16 bits en una H100 SXM de 80 GB, consumiendo unas 2,6 GPU-horas. El mejor checkpoint alcanzó 20,84% de WER en validación. Además se entrenó un modelo de lenguaje KenLM de 4-gramos sobre 113.756 frases (18.121 palabras distintas, 12,7 MB), ajustado en 300 enunciados de dev con alpha 0,2 y beta 1,0 (WER de dev 14,73%).

## Capacidades

- Reconocimiento automático del habla de fongbe a partir de audio de 16 kHz mono, sin necesidad de normalización previa del texto.
- Transcripción con marcas de tono y caracteres especiales del alfabeto fongbe (`ɖ`, `ɛ`, `ɔ`).
- Decodificación CTC greedy y, opcionalmente, rescoring con KenLM de 4-gramos.
- Inferencia en CPU mediante sherpa-onnx (ONNX FP32 o INT8) sin GPU.
- Ajuste fino adicional o inferencia en PyTorch/NeMo a partir del checkpoint `.nemo`.
- Reconocimiento offline por flujo (`create_stream`, `accept_waveform`, `decode_stream`).
- Sin capacidades de texto generativo, diálogo, tool calling, agentes, visión ni audio más allá de ASR: es un modelo especializado de transcripción.

## Casos de uso

- Transcripción de grabaciones de campo en lingüística: el modelo procesa audio de 16 kHz con marcas tonales, lo que permite documentar fongbe de forma automática y con revisión posterior de un hablante nativo.
- Asistentes de voz locales en Benín: la variante ONNX INT8 de 137,6 MB cabe en un portátil o en un dispositivo de borde y permite interfaces de voz sin conexión y sin coste por minuto.
- Subtitulado y transcripción de radios comunitarias: con RTF de 0,015 (FP32) y 0,018 (INT8) en CPU, se pueden procesar horas de audio en unos minutos.
- Digitalización de archivos orales y patrimonio inmaterial: la CTC con KenLM de 4-gramos ayuda a obtener transcripciones coherentes para corpus de investigación y búsqueda posterior.
- Servicios de atención ciudadana en fongbe: se puede integrar como primer estadio de un pipeline de ASR + traducción al francés, siempre con revisión humana en decisiones médicas, legales o administrativas.
- Evaluación académica de ASR en lenguas de bajos recursos: los ficheros `results.json`, `int8/results_int8.json` y `lm/tuning_batch.json` facilitan reproducir comparativas de WER con intervalos de confianza.
- Sistemas de accesibilidad para hablantes de fongbe: dictado de notas o mensajes en dispositivos modestos usando sherpa-onnx con cuatro hilos de CPU.
- Análisis de corpus para entrenamiento de traductores: transcripción masiva de audio para construir alineaciones audio-texto con marcas tonales.

## Benchmarks y rendimiento

Evaluación en el test retenido de JML: 457 enunciados, 31 hablantes no vistos, 0,95 h. Métricas con intervalos de confianza al 95% obtenidos por bootstrap de 1.000 remuestreos con semilla 0.

| Sistema | WER % [IC 95%] | WER sin tonos % | CER % | CER sin tonos % | RTF | Tamano |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch greedy | 16,80 [15,66–17,89] | 12,45 | 5,68 | 4,54 | no disponible | no disponible |
| ONNX FP32 | 15,49 [14,48–16,57] | no disponible | 5,43 | no disponible | 0,015 | 460 MB |
| ONNX INT8 | 15,83 [14,74–16,89] | no disponible | 5,44 | no disponible | 0,018 | 137,6 MB |
| ONNX + 4-gram KenLM | 15,44 [14,35–16,56] | no disponible | 5,40 | no disponible | no disponible | +12,7 MB |

Notas publicadas por el autor: la variante INT8 pierde +0,34 puntos de WER frente a FP32 (IC 95% [0,02–0,65]) y mantiene el CER. La canalización ONNX/sherpa-onnx puntúa mejor que `m.transcribe` en PyTorch sobre el mismo modelo (15,49–15,83% frente a 16,80%) por diferencias de decodificación y detokenización, no de precisión. La ganancia del KenLM está en parte relacionada con la segmentación de la puntuación: normalizando la puntuación como separador en ambos sistemas se obtiene 15,36% (greedy) y 15,06% (LM), una diferencia no significativa de −0,30 puntos. La mejora robusta es frente al modelo run3 anterior (16,75% → 15,06%, −1,68 puntos, IC [−2,33; −0,95]). WER de validación en el mejor checkpoint: 20,84%; WER de dev con KenLM ajustado: 14,73%.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, por no ser aplicables a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño, el checkpoint `.nemo` (441 MB) y el ONNX FP32 (460 MB) caben en GPUs consumer de 4 GB o más.
- ONNX INT8 (137,6 MB): inferencia en CPU con sherpa-onnx, sin necesidad de GPU.
- GPU recomendadas: la información publicada solo documenta el entrenamiento en 1× NVIDIA H100 SXM 80 GB; no se publican requisitos de inferencia en GPU.
- Encaja en GPU consumer: previsiblemente sí para inferencia en FP32 (RTX 3060, RTX 4090, etc.), aunque el autor no publica mediciones al respecto.
- Opciones de despliegue: sherpa-onnx (recomendado para CPU, `provider="cpu"`, `num_threads=4`, `decoding_method="greedy_search"`), NeMo/PyTorch para ajuste fino, y rescoring opcional con KenLM de 4-gramos (12,7 MB).
- Latencia y throughput: RTF de 0,015 (ONNX FP32) y 0,018 (ONNX INT8) en CPU; no se especifica la CPU empleada ni el throughput en tiempo real (un RTF de 0,018 implica aproximadamente 55× más rápido que tiempo real en esas condiciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnariLab Fon FastConformer CTC | no disponible (ONNX INT8 de 137,6 MB) | no disponible | WER 15,44–16,80% en test JML (0,95 h, 31 hablantes) | CC-BY-4.0 | Hugging Face, ONNX + NeMo |
| nvidia/stt_en_fastconformer_ctc_large (base) | no disponible | no disponible | ASR en inglés; no evalúa fongbe | no disponible en esta ficha | Hugging Face (NVIDIA) |
| run3 anterior de EnariLab (citado en la model card) | no disponible | no disponible | WER 16,75% | no disponible | no disponible |
| FonBench (benchmark privado, no modelo) | no aplica | no aplica | No comparable: el autor advierte que este resultado no es FonBench | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos ASR publicados para fongbe con los que hacer una comparativa directa; el único punto de referencia numérico es la versión run3 del propio autor y el resultado FonBench, que el autor pide no comparar directamente.

## Limitaciones y advertencias

- No evaluado en audio telefónico: el test es habla leída y validada de JML, no audio de centro de llamadas ni de banda telefónica. No debe asumirse que el WER se transfiera a llamadas reales.
- No es FonBench: el autor advierte que este resultado corresponde al split retenido de JML (31 hablantes no vistos) y no debe compararse con la tabla pública de FonBench.
- Lengua tonal: los errores de tono son una parte significativa del WER; sin tonos el WER baja a 12,45% (PyTorch) frente a 16,80% con tonos.
- Derivación de dominio: entrenado con grabaciones voluntarias de JML; puede degradarse con otros micrófonos, ruido, dialectos o estilos de habla.
- Riesgo de error en transcripciones, con impacto directo porque un error de fonema o de tono cambia el significado en fongbe.
- No debe usarse como única base para decisiones médicas, legales, financieras o de seguridad; se recomienda revisión por un hablante nativo.
- Obligaciones de licencia: CC-BY-4.0 exige atribución a EnariLab, NVIDIA y J'aime Ma Langue (el texto de la model card aparece truncado en este punto).
- El corpus de entrenamiento y el audio no se redistribuyen en este repositorio; solo se publican pesos, tokenizador, configuración, LM y métricas agregadas.
- La ganancia del KenLM depende de la normalización de la puntuación; con puntuación tratada como separador en ambos sistemas la diferencia no es significativa (−0,30 puntos).
- Repositorio sin descargas ni "likes" en el momento de la consulta (0/0), con creación y actualización el 25 de diciembre de 2026; no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/thelabofferdi/enari-fon-fastconformer-v1
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Organización: https://enarilab.xyz
- Articulo citado en tags (arxiv:2612.00019): https://arxiv.org/abs/2612.00019
- Ficheros de datos y metricas: `results.json`, `int8/results_int8.json`, `lm/tuning_batch.json`, `epochs.json`, `train_summary.json` dentro del repositorio de Hugging Face
