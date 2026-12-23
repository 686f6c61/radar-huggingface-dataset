# semantique-team/moth-stt

## Resumen

Moth-20 (anteriormente `moth-stt`, versión 0.8.1) es un modelo de reconocimiento automático del habla (ASR) muy compacto, especializado en *code-switching* italiano-inglés, desarrollado por semantique-team. Parte del encoder de `openai/whisper-tiny` (licencia MIT), al que añade dos bloques transformer adicionales y una cabeza CTC lineal sobre un vocabulario SentencePiece BPE compartido para italiano e inglés, totalizando 11,6 millones de parámetros.

El modelo se distribuye como un grafo ONNX int8 de 11,9 MB, acompañado de un modelo de lenguaje trigrama de 5,4 MB y un detector de actividad de voz Silero de 2,3 MB, con un paquete total de 19,7 MB. Está diseñado para ejecutarse íntegramente en CPU y en navegador mediante ONNX Runtime Web (WASM), en modo "grabar y transcribir" (no streaming).

Su relevancia radica en cubrir un nicho poco atendido: transcripción de habla italiana con términos ingleses intercalados, en entornos sin GPU. La versión 0.8.1 es una actualización exclusivamente de decodificación (reconstrucción del LM trigrama con bigramas completos y repetición ×3 de frases con términos), que mejora la precisión en términos raros sin cambiar los pesos acústicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-tiny + 2 bloques transformer adicionales + cabeza CTC lineal sobre SentencePiece BPE compartido IT+EN |
| Parametros totales | 11,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana dependiente de la arquitectura Whisper-tiny) |
| Tipos de cuantizacion | int8 (grafo ONNX int8 de 11,9 MB) |
| Idiomas soportados | Italiano (it), inglés (en), con soporte de code-switching IT+EN |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8); LM trigrama BPE (5,4 MB); VAD Silero (2,3 MB) |
| Modelo base | openai/whisper-tiny (MIT) |
| Libreria | onnxruntime |
| Tamano del paquete | 19.706.289 bytes (~19,7 MB) |
| Decodificacion | Beam+LM: beam 12, top-k 10, peso LM trigrama 0.55, bonus por token 2.7 |
| Modo de operacion | Record-then-transcribe (no streaming) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-tiny` como inicialización y le añade dos bloques transformer extra, seguidos de una cabeza CTC lineal. El vocabulario es un SentencePiece BPE compartido entre italiano e inglés, lo que permite emitir transcripciones con mezcla de ambos idiomas sin cambiar de modelo. La decodificación combina CTC con un LM trigrama sobre BPE (peso 0.55) y un bonus por token de 2.7, con beam de 12 y top-k 10.

Los datos de entrenamiento declarados incluyen `google/fleurs`, `openslr/librispeech_asr` y `facebook/multilingual_librispeech`. La versión 0.8.1 no modifica los pesos acústicos respecto a 0.8.0 (el grafo `model.int8.onnx` es byte-idéntico, sha256 `7bbfad7e…`): el cambio es únicamente en el lado de decodificación, reconstruyendo el LM trigrama desde un corpus congelado con todos los bigramas (los trigramas siguen con umbral ≥2) y repitiendo ×3 las frases que contienen términos. Esto añade 579 trigramas retenidos por encima del umbral (801.858 → 802.437), sin añadir tipos de n-grama nuevos. El autor indica que la mejora medida proviene de esta ponderación en tiempo de construcción del LM, no de sesgo contextual en tiempo de decodificación.

## Capacidades

- Reconocimiento automático del habla en italiano e inglés con *code-switching* (términos ingleses embebidos en habla italiana).
- Decodificación CTC con LM trigrama BPE y beam search (beam 12, top-k 10).
- Detección de actividad de voz integrada mediante Silero VAD (2,3 MB).
- Ejecución en CPU y en navegador vía ONNX Runtime Web (WASM), sin GPU.
- Modo "grabar y transcribir"; no soporta streaming ni transcripción incremental.
- No es un modelo multilingüe general: su uso previsto es italiano con términos ingleses.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en navegador sin backend: al ejecutarse en ONNX Runtime Web (WASM) con un paquete de ~19,7 MB, puede integrarse en una aplicación web para dictado o subtitulado local, sin enviar audio a servidores.
- Atención al cliente en italiano con terminología técnica inglesa: el modelo está entrenado para emitir términos ingleses intercalados en habla italiana, útil en soporte de software donde aparecen nombres de producto o comandos en inglés.
- Dispositivos embebidos y edge computing: el grafo int8 de 11,9 MB y la ejecución solo en CPU permiten desplegarlo en Raspberry Pi o dispositivos con recursos muy limitados.
- Subtitulado de grabaciones cortas en italiano: el modo record-then-transcribe encaja con pipelines de post-procesado de audio ya grabado, donde no se requiere latencia de streaming.
- Preprocesado de voz para pipelines de datos: transcripción masiva de audios italianos en CPU para alimentar índices de búsqueda o datasets, usando el VAD Silero para segmentar.
- Prototipado y demos educativas: su tamaño reducido y licencia Apache 2.0 facilitan su uso en entornos de aprendizaje de ASR y en pruebas de concepto de code-switching.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio: el paquete de ~20 MB es viable para distribución ligera en clientes sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card). Todas las métricas son WER / ETA (precisión en términos ingleses) tras la misma normalización de texto usada en entrenamiento y evaluación, con decodificación beam+LM (beam 12, top-k 10, peso LM 0.55, bonus 2.7).

| Conjunto | n | WER (%) | ETA (%) |
|---|---:|---:|---:|
| Mixed test T, todos los hablantes | 600 | 24,08 | 55,23 |
| T, hablante S3 (sin audio de entrenamiento) | 200 | 24,96 | 51,27 |
| T, hablante S1 (hablante de entrenamiento) | 200 | 20,98 | 63,28 |
| T, hablante S2 (hablante de entrenamiento) | 200 | 26,32 | 51,56 |
| FLEURS-IT test | 697 | 20,16 | — |
| FLEURS-EN test | 525 | 49,81 | — |

Comparativa 0.8.0 frente a 0.8.1 (mismo decodificador):

| Conjunto | 0.8.0 | 0.8.1 | Delta | IC 95% |
|---|---:|---:|---:|---|
| T-600 WER | 24,71 | 24,08 | −0,63 | [−1,11, −0,20] |
| T-600 ETA | 54,17 | 55,23 | +1,06 | [+0,09, +2,04] |
| T-S3 WER / ETA | 25,21 / 50,14 | 24,96 / 51,27 | empate | — |
| FLEURS-IT / EN | 20,25 / 49,81 | 20,16 / 49,81 | empates | — |

Términos raros (foco de 0.8.1):

| Lectura | 0.7.0 int8 | 0.8.0 int8 | 0.8.1 int8 |
|---|---:|---:|---:|
| ETA alineada, 81 tokens en 47 enunciados con términos raros | 22,2% | 28,4% | 46,9% |
| Presencia de raros (47 enunciados) | 8/47 | 11/47 | 24/47 |
| Rare WER | 40,2% | 35,9% | 28,2% |
| Presencia de términos naturales | 441/817 | 436/817 | 432/817 |
| Regresión gold de 16 términos | 22/27 | 19/27 | 19/27 |
| T-600 ETA alineada | 570/1043 | 565/1043 | 576/1043 |

Nota del autor: S1 y S2 aportaron audio al entrenamiento; S3 nunca lo hizo, por lo que S3 es la cifra honesta de hablante no visto. El número agregado de T es optimista por esa misma razón. La auditoría de hipótesis retenidas mide ETA alineada solo-objetivo 24/47 (51,1%) frente a 11/47 (23,4%), delta +27,66 pp [14,89, 40,43], pero es un recálculo post-hoc sobre el mismo subconjunto T reutilizado, no un test independiente.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecución solo en CPU); el grafo int8 ocupa 11,9 MB y el paquete completo 19,7 MB.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y navegador.
- Cabe en cualquier CPU moderna y en dispositivos edge (Raspberry Pi y similares); no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web (WASM) en navegador; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo CTC ONNX de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Modo de operación: record-then-transcribe; no soporta streaming, lo que implica procesar el audio completo antes de emitir la transcripción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moth-20 (0.8.1) | 11,6 M | No disponible (record-then-transcribe) | IT + EN (code-switching) | Apache 2.0 | Hugging Face (ONNX int8, ~19,7 MB) |
| MOTH-50 | No disponible (paquete 49,2 MB) | No disponible | IT + EN | No disponible | Hugging Face (semantique-team/moth-50) |
| openai/whisper-tiny | 39 M | Ventana de 30 s | Multilingüe (99 idiomas) | MIT | Hugging Face / OpenAI |

Moth-20 es aproximadamente 3,4 veces más pequeño que whisper-tiny y está especializado en code-switching IT+EN, mientras que whisper-tiny es multilingüe general pero no está optimizado para mezcla de idiomas ni para despliegue int8 en CPU. MOTH-50 es la variante mayor del mismo autor (49,2 MB), pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo multilingüe general: su uso previsto es italiano con términos ingleses embebidos; el WER en FLEURS-EN es 49,81%, muy alto.
- No soporta streaming: el modo record-then-transcribe impide su uso en aplicaciones de transcripción en tiempo real.
- Los datos de evaluación del conjunto T incluyen hablantes (S1, S2) que aportaron audio al entrenamiento, por lo que el WER agregado de T-600 (24,08%) es optimista; la cifra honesta de hablante no visto es S3 (24,96% WER, 51,27% ETA).
- La evidencia de calidad en mezcla de idiomas es un conjunto T guionizado, no un benchmark independiente de conversación natural.
- La mejora de 0.8.1 es exclusivamente de decodificación (LM trigrama); no hay nuevos pesos acústicos y no se aísla el efecto causal de cada componente del cambio (refresco de corpus, poda y ponderación).
- El coste de cuantización int8 no está establecido: el grafo int8 es byte-idéntico a 0.8.0, pero se requiere una comparación emparejada fp32/int8 con el mismo LM para medirlo.
- La regresión gold de 16 términos bajó de 22/27 (0.7.0) a 19/27 (0.8.0 y 0.8.1), lo que indica una pérdida en algunos términos concretos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo CTC pequeño, la precisión en términos raros sigue siendo limitada (Rare WER 28,2%).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base whisper-tiny es MIT, lo que debe verificarse en la cadena de licencias.

## Enlaces

- Hugging Face: https://huggingface.co/semantique-team/moth-stt
- MOTH-50 (variante mayor): https://huggingface.co/semantique-team/moth-50
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Datasets referenciados: google/fleurs, openslr/librispeech_asr, facebook/multilingual_librispeech (en Hugging Face)
- Repositorio GitHub: semantique-team/moth-20 (según la model card)
