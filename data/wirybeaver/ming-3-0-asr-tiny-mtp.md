# wirybeaver/Ming-3.0-asr-tiny-mtp

## Resumen

Ming-3.0-asr-tiny-mtp es un modelo borrador (draft) de decodificación especulativa de tipo MTP (multi-token prediction) nativo, afinado para emparejarse con el verificador congelado inclusionAI/Ming-3.0-asr-tiny, un modelo de reconocimiento automático del habla. Lo desarrolla el usuario independiente wirybeaver y se publica bajo licencia MIT. No es un modelo ASR autónomo: es un acelerador de inferencia que se sirve junto al verificador para reducir el coste de decodificación.

El modelo resuelve un problema concreto de eficiencia: la decodificación autorregresiva de un ASR de ~316 millones de parámetros es secuencial y costosa. Este borrador propone varios tokens por ronda de verificación, que el verificador acepta o rechaza, aumentando la longitud de aceptación (AL) y el throughput sin alterar sustancialmente la precisión del transcriptor base. La arquitectura declarada es bailing_moe_v3 con un bloque MTP nativo de una capa, hidden size de 1.536 y vocabulario de 157.184 tokens.

Es relevante ahora porque demuestra que el ajuste fino de borradores MTP nativos para modelos de audio abre ganancias medibles de throughput (+17,58 % a concurrencia 1 en inglés) frente al MTP oficial del modelo base, y porque se integra en stacks de serving reales como SGLang-Omni y vLLM. El repositorio solo contiene los pesos del borrador; las embeddings compartidas y la LM head se toman del verificador fijado a una revisión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 con bloque MTP nativo (1 capa, índice de capa 24) |
| Parametros totales | 316.604.800 |
| Parametros activos | no disponible (no se documenta configuración MoE del borrador) |
| Longitud de contexto | no disponible (el empaquetado de entrenamiento usa 16.384 tokens de entrada, no equivale a contexto de inferencia) |
| Tipos de cuantizacion | BF16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Hidden size | 1.536 |
| Tamano de vocabulario | 157.184 |
| Pasos de borrador recurrentes | 3 |
| Modelo base (verificador) | inclusionAI/Ming-3.0-asr-tiny, revisión ac95e7b1678c08ea6f4a2581a051e432ed63e9b7 |
| Tamano del repositorio | 0,6 GB |
| Libreria de serving | vLLM / SGLang-Omni |

## Arquitectura y entrenamiento

El borrador es un bloque MTP nativo de una sola capa que reutiliza la arquitectura bailing_moe_v3 del verificador. El checkpoint contiene únicamente los 403 tensores nativos `model.layers.24.*`; las embeddings compartidas y los pesos de la LM head se obtienen por separado del modelo base fijado. La configuración conserva la profundidad objetivo de 24 para que el cargador nativo direccione la capa 24, mientras que `num_nextn_predict_layers=1` fija la profundidad del borrador. Se mantiene el vocabulario completo, por lo que no hacen falta ficheros de mapeo de vocabulario. El entrenamiento hace tres pasos recurrentes de borrador a través de la misma capa.

El ajuste fino usó Speculators con un adaptador nativo de Ming, entropía cruzada ponderada de tres pasos (pesos proporcionales a 1, 0,6 y 0,36), AdamW fusionado con tasa 3e-5, weight decay 0,01, decaimiento coseno con 3 % de warmup y 16.384 tokens empaquetados por GPU. Los parámetros entrenables usan precisión maestra FP32 con activaciones BF16; el verificador, las embeddings compartidas, la LM head y la normalización final permanecen congelados. El entrenamiento completó 6 épocas en dos GPU H200 en unas 5,60 horas, con un mínimo de 6 épocas, máximo de 10 y parada temprana tras dos épocas de validación sin nuevo mínimo. Se publicó la época 3, seleccionada por menor pérdida de validación.

Los datos provienen de LibriSpeech train-clean-360, People's Speech clean, VoxPopuli inglés, AISHELL-1 train/dev oficial y FLEURS inglés/chino/japonés. El conjunto final retuvo 356.954 clips (999,51 horas de audio) y 2.575 clips de validación: 231.515 clips en inglés (832,32 h), 123.340 en chino (160,54 h) y 2.099 en japonés (6,64 h). Las etiquetas son las transcripciones greedy del verificador congelado, incluyendo el prefijo de idioma y EOS. Las secuencias condicionadas por audio se reproducen mediante vLLM para capturar embeddings reales en el límite 0 y estados pre-norm finales en el límite 24; prompt, audio, padding y objetivos entre documentos se excluyen de la pérdida. Emilia-YODAS y Common Voice 17 quedaron excluidos.

## Capacidades

- Predicción especulativa multi-token para ASR: propone hasta tres tokens por ronda de verificación, que el verificador acepta o rechaza.
- Aceleración de decodificación en inglés, chino y japonés, alineada con los idiomas del verificador.
- Integración con SGLang-Omni mediante el algoritmo NEXTN y con captura de características de vLLM.
- Modo no determinista (normal) y modo determinista evaluados en el PR de serving.
- No realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling por sí mismo: su función es exclusivamente servir como borrador del verificador ASR.
- No soporta agentes ni razonamiento multi-paso más allá de los tres pasos recurrentes de borrador.
- Las capacidades multilingües se limitan a en, zh y ja, según los datos de entrenamiento.

## Casos de uso

- Serving de ASR en producción con SGLang-Omni: se arranca el verificador Ming-3.0-asr-tiny con `--thinker.engine.speculative_algorithm NEXTN` y este repositorio como `speculative_draft_model_path`, obteniendo ganancias de throughput medibles.
- Transcripción por lotes de audio en inglés a gran escala: con concurrencia 8 se midió +14,28 % de throughput frente a decodificación estándar, adecuado para pipelines de transcripción masiva.
- Subtitulado y transcripción en chino: el borrador cubre mandarín con 123.340 clips de entrenamiento, útil en flujos de ASR para contenido en zh.
- Evaluación comparativa de estrategias de decodificación especulativa: sirve como referencia de borrador MTP afinado frente al MTP oficial del modelo base en pruebas de aceptación y latencia.
- Despliegue con requisitos de latencia ajustados en una sola GPU H200: el PR de serving reporta resultados en BF16 con TP1, lo que permite planificar capacidad en hardware único.
- Investigación en decodificación especulativa para modelos de audio: el repositorio documenta el pipeline completo (Speculators, captura vLLM, validación offline y online) y facilita reproducir el ajuste con otros verificadores.

## Benchmarks y rendimiento

Validación offline con maestro congelado (mediciones condicionadas por caché):

| Checkpoint | Pérdida CE ponderada | Prefijo correcto ≥1 | Prefijo correcto ≥2 | Prefijo correcto ≥3 |
|---|---:|---:|---:|---:|
| MTP nativo inicial | 5,531582 | 37,30 % | 3,39 % | 0,17 % |
| Época 3 seleccionada | 0,269103 | 93,65 % | 84,88 % | 77,38 % |

Pérdida de validación por época:

| Época | Pérdida de validación |
|---|---:|
| 1 | 0,318932 |
| 2 | 0,281512 |
| 3 (seleccionada) | 0,269103 |
| 4 | 0,280994 |
| 5 | 0,290502 |
| 6 | 0,284293 |

Serving online de ASR en inglés (SeedTTS, modo normal, una H200, BF16, TP1). Las ganancias son relativas a decodificación estándar a la misma concurrencia; AL es la longitud de aceptación en tokens de salida por ronda de verificación:

| Concurrencia | Ganancia (MTP afinado) | Ganancia (MTP oficial) | AL (MTP afinado) | AL (MTP oficial) |
|---|---:|---:|---:|---:|
| c1 | +17,58 % | +11,84 % | 3,3238 | 2,9201 |
| c8 | +14,28 % | +3,79 % | 3,3188 | 2,9065 |
| c16 | +10,28 % | +6,12 % | 3,3166 | 2,9274 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni cifras de WER/CER en esta ficha; el autor remite al PR de SGLang-Omni para precisión, modo determinista y ASR en chino.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB en BF16 para el borrador; el verificador Ming-3.0-asr-tiny (≈316 M de parámetros) añade su propio consumo, no cuantificado en la información disponible.
- GPU recomendadas: el autor midió entrenamiento en 2× H200 y serving en 1× H200 (BF16, TP1).
- GPU de consumo: no se documenta compatibilidad ni rendimiento en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: SGLang-Omni con NEXTN (comando documentado) y vLLM (captura de características y soporte de Speculators). No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: ganancias de +17,58 % (c1), +14,28 % (c8) y +10,28 % (c16) frente a decodificación estándar en inglés; no se publican latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wirybeaver/Ming-3.0-asr-tiny-mtp | 316,6 M | no disponible | Borrador MTP nativo para ASR | MIT | Hugging Face |
| MTP oficial de Ming-3.0-asr-tiny | no disponible | no disponible | Borrador MTP de referencia | MIT (según base) | Integrado en el modelo base |
| wirybeaver/Ming-3.0-asr-tiny-dspark | no disponible | no disponible | Borrador de decodificación especulativa alternativo | MIT | Hugging Face |

Frente al MTP oficial, el borrador afinado logra mayor longitud de aceptación (3,32 vs 2,92 en c1) y mayor ganancia de throughput en todas las concurrencias medidas. No se dispone de comparación numérica con Ming-3.0-asr-tiny-dspark en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ASR autónomo: requiere el verificador inclusionAI/Ming-3.0-asr-tiny fijado a la revisión ac95e7b1678c08ea6f4a2581a051e432ed63e9b7; usar otra revisión puede romper la correspondencia de pesos.
- El checkpoint contiene solo los tensores de la capa 24; sin las embeddings y la LM head del verificador no es funcional.
- Cobertura lingüística desequilibrada: el japonés tiene solo 6,64 horas de entrenamiento frente a 832,32 en inglés, por lo que el rendimiento en ja es probablemente inferior.
- Emilia-YODAS y Common Voice 17 se excluyeron del entrenamiento; el dominio y los acentos de esos corpus no están representados.
- Las comprobaciones de duplicados usan solapamiento exacto de PCM16 a 16 kHz y no garantizan disjunción de hablantes ni detectan casi-duplicados.
- Las métricas offline están condicionadas por el maestro y no equivalen a la aceptación real en serving; las cifras online se limitan a inglés SeedTTS en modo normal.
- No se documentan sesgos demográficos ni evaluaciones de robustez; el riesgo de alucinación recae en el verificador, no en el borrador, aunque una aceptación errónea puede propagar errores.
- Licencia MIT, lo que permite uso comercial, pero el verificador subyacente debe verificarse por separado.
- No se documentan requisitos de VRAM del sistema completo ni rendimiento en GPU consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wirybeaver/Ming-3.0-asr-tiny-mtp
- Modelo base (verificador): https://huggingface.co/inclusionAI/Ming-3.0-asr-tiny
- Borrador alternativo dspark: https://huggingface.co/wirybeaver/Ming-3.0-asr-tiny-dspark
- PR de evaluación de serving en SGLang-Omni: https://github.com/sgl-project/sglang-omni/pull/3887
- Speculators (entrenamiento): https://github.com/vllm-project/speculators
- PR de captura de audio en vLLM: https://github.com/vllm-project/vllm/pull/66050
- PR de soporte de captura en vLLM: https://github.com/vllm-project/vllm/pull/54174
