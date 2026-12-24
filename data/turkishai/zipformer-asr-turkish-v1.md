# turkishai/zipformer-asr-turkish-v1

## Resumen

zipformer-asr-turkish-v1 es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado con el framework icefall (k2-fsa) y distribuido en una réplica comunitaria bajo la organización turkishai, que atribuye el trabajo original a oayk. Se trata de un modelo compacto de unos 19,9 millones de parámetros orientado a dispositivos edge, con un codificador Zipformer2 causal, una cabeza transductora RNN-T podada y una cabeza CTC auxiliar. Su problema principal es ofrecer transcripción en streaming en tiempo real con latencia de 640 ms sobre una única hebra de CPU, manteniendo una precisión competitiva frente a modelos mucho más grandes.

El modelo se entrenó con aproximadamente 2,1 mil horas de audio en turco y un vocabulario SentencePiece unigram de 500 tokens. Los pesos se exportan a ONNX en int8 para su uso con sherpa-onnx, con variantes de chunks de 640 ms, 320 ms y contexto completo (no streaming) a partir del mismo checkpoint. Con decodificación beam 8, un pequeño LM LSTM opcional de 10,2 millones de parámetros e ILME alcanza un 5,28 % de WER en FLEURS turco (normalizador balbal) y un 8,59 % en MediaSpeech bajo normalización Damga, cifras comparables a modelos de 45-66M y por debajo de Whisper large-v3 en el mismo corpus.

Es relevante ahora porque combina licencia Apache 2.0, tamaño reducido, soporte nativo de streaming y despliegue en CPU, y se publica con comparativas reproducibles sobre los mismos clips y normalizadores que otros modelos turcos abiertos, lo que facilita una evaluación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 causal (encoder) + RNN-T (transducer) con cabeza CTC auxiliar |
| Parametros totales | 19,9M (ASR) + 10,2M (LM LSTM opcional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como texto; chunks de streaming de 640 ms, 320 ms o contexto completo |
| Tipos de cuantizacion | ONNX int8 (variantes streaming-640ms, streaming-320ms, offline-full-context); pesos PyTorch en el checkpoint original |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) y checkpoint PyTorch/icefall |

## Arquitectura y entrenamiento

El modelo usa un codificador Zipformer2 causal con un encoder de estado espacial y una cabeza pruned RNN-T (transducer) junto a una cabeza CTC auxiliar, siguiendo la implementación de icefall. La entrada es audio mono a 16 kHz con características log-mel fbank de 80 dimensiones. La salida es texto en turco hablado, en minúsculas, sin puntuación, con los números escritos como palabras y con las muletillas conservadas. El vocabulario es SentencePiece unigram de 500 tokens.

El entrenamiento se realizó con icefall sobre aproximadamente 2,1 mil horas de audio en turco. El checkpoint publicado corresponde al epoch 29 (media de los epochs 26-29). Los datos de desarrollo y test son conjuntos internos no publicados de aproximadamente 7,9 horas cada uno. No se detalla en la información disponible si hubo etapas de RLHF o DPO; son entrenamientos puramente supervisados de ASR. La variante de decodificación con mejor rendimiento combina beam 8, un LM LSTM externo de 10,2 millones de parámetros con LODR (length-based output dropout) e ILME (internal language model estimation).

## Capacidades

- Transcripción de voz en turco en streaming en tiempo real, con chunks de 640 ms o 320 ms, y también en modo offline de contexto completo.
- Decodificación con reconocimiento greedy, beam search y rescoring con LM LSTM adicional.
- Detección de fin de utterance (endpoint detection) mediante la API de sherpa-onnx.
- Salida en formato hablado normalizado: minúsculas, sin puntuación, números escritos como palabras y muletillas conservadas.
- Ejecución en un único hilo de CPU con modelo ONNX int8, adecuada para edge y dispositivos con recursos limitados.
- No es un modelo multimodal: no procesa imagen, no genera código, no realiza razonamiento simbólico general ni llamadas a herramientas.

## Casos de uso

- Subtitulación en directo en dispositivos embebidos: con chunks de 640 ms, latencia de 640 ms y RTF de 0,020 en una hebra de Intel/AMD, el modelo puede integrarse en Raspberry Pi o mini-PCs para subtítulos de vídeo o retransmisiones en turco sin depender de la nube.
- Asistentes de voz en local: la API de sherpa-onnx expone detección de fin de utterance, lo que permite construir un pipeline de captura de micrófono, streaming y envío del texto a un chatbot sin enviar audio fuera del dispositivo.
- Transcripción de llamadas de atención al cliente: el modo offline con contexto completo ofrece menor WER (5,91 % balbal en FLEURS) que el modo streaming y resulta adecuado para post-procesado por lotes de grabaciones en turco.
- Sistemas de accesibilidad: dictado por voz y generación de apuntes en turco para personas con movilidad reducida, aprovechando la ejecución en CPU y la licencia Apache 2.0 sin restricciones de uso comercial.
- Búsqueda de palabras clave en archivos de audio: transcripción rápida de horas de grabaciones turcas con el modo offline a RTF 0,013, seguida de indexación de texto.
- Pipelines de ASR híbrido en kioscos o cajeros: el modelo puede actuar como primer paso de reconocimiento en dispositivos con poca memoria RAM (menos de 0,5 GB), y usar un LM LSTM adicional o un servicio en la nube solo para los segmentos de baja confianza.
- Investigación comparativa de ASR turco: el repositorio publica scripts y normalizadores (Damga y balbal) para evaluar otros modelos sobre los mismos clips, por lo que es útil como referencia reproducible en estudios de idioma.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del modelo original. Todas las filas corresponden al mismo checkpoint (epoch 29, media de epochs 26-29).

| Decodificación | Runtime | FLEURS Damga | FLEURS balbal | MediaSpeech Damga | MediaSpeech balbal | dev | test |
|---|---|---|---|---|---|---|---|
| 640 ms, greedy | PyTorch | 7,99 | 6,75 | 10,34 | 10,31 | 4,24 | 4,21 |
| 640 ms, beam 4 | PyTorch | 7,82 | 6,57 | 9,77 | 9,73 | 4,00 | 4,00 |
| 640 ms, beam 4 + LSTM LM + LODR | PyTorch | 6,86 | 5,77 | 8,94 | 8,89 | 3,67 | 3,59 |
| 640 ms, beam 8 + LSTM LM + ILME | PyTorch | 6,50 | 5,28 | 8,59 | 8,44 | 3,47 | 3,51 |
| 640 ms, greedy | ONNX int8 | 8,05 | 6,80 | 10,22 | 10,23 | — | — |
| 320 ms, greedy | ONNX int8 | 8,66 | 7,42 | 10,87 | 10,81 | — | — |
| contexto completo, greedy | ONNX int8 | 7,09 | 5,91 | 8,73 | 8,71 | — | — |

Comparativa con otros sistemas sobre los mismos clips (WER %, FLEURS tr test 743 clips y MediaSpeech tr 252 clips):

| Sistema | Parámetros | Streaming | FLEURS Damga | FLEURS balbal | MediaSpeech Damga | MediaSpeech balbal |
|---|---|---|---|---|---|---|
| Google Chirp 3 (cloud) | — | no | 2,34 | 1,72 | — | — |
| ElevenLabs Scribe (cloud) | — | no | 2,84 | 2,41 | 9,67 | 6,59 |
| Whisper large-v3 | 1,55B | no | 4,75 | 3,77 | 11,12 | 10,41 |
| Whisper large-v3-turbo | 809M | no | 5,39 | 4,42 | 10,24 | 9,46 |
| balbal-v2 (KenLM) | 45,4M | no | — | 5,22 | — | — |
| mihuai/turkish-stt-66m-v2 | 66M | sí | 6,21 | 5,26 | 10,95 | — |
| omniASR LLM 7B | 7B | no | — | 5,31 | — | — |
| Qwen3-ASR 1,7B | 1,7B | no | — | 6,52 | — | — |
| Duyu-small | 49,3M | no | — | 6,62 | — | — |
| zipformer-asr-turkish-v1, beam 8 + LM + ILME, 640 ms | 19,9M + 10,2M LM | sí | 6,50 | 5,28 | 8,59 | 8,44 |
| zipformer-asr-turkish-v1, contexto completo, greedy, ONNX int8 | 19,9M | no | 7,09 | 5,91 | 8,73 | 8,71 |
| zipformer-asr-turkish-v1, 640 ms, greedy, ONNX int8 | 19,9M | sí | 8,05 | 6,80 | 10,22 | 10,23 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval ni GSM8K, por tratarse de un modelo de reconocimiento de voz.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ONNX int8 del repositorio ocupan 0,5 GB en disco y permiten ejecución en CPU sin GPU; no hay cifra oficial de VRAM para GPU.
- GPU recomendadas: no se especifican; al ser un modelo de 19,9M de parámetros cabe en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) si se usa PyTorch, aunque el diseño está pensado para CPU.
- CPU: una única hebra de CPU de escritorio es suficiente para tiempo real; RTF 0,020 en greedy 640 ms con ONNX int8 (0,028 a 320 ms y 0,013 en contexto completo), lo que equivale a entre 35 y 77 veces tiempo real.
- Despliegue: sherpa-onnx (recomendado), icefall para PyTorch y exportación a ONNX. No se documenta soporte nativo para vLLM, llama.cpp ni Ollama, dado que no es un LLM.
- Memoria: el LM LSTM opcional añade 10,2M de parámetros al proceso de decodificación; conviene reservar alrededor de 0,5-0,7 GB de RAM total durante la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Streaming | Mejor FLEURS balbal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zipformer-asr-turkish-v1 | 19,9M + 10,2M LM | sí (640/320 ms) | 5,28 | Apache 2.0 | Hugging Face (mirror turkishai y versión original oayk) |
| mihuai/turkish-stt-66m-v2 | 66M | sí (320 ms) | 5,26 (card) | no disponible en la información | Hugging Face |
| balbal-v2 | 45,4M | no | 5,22 (card) | no disponible en la información | Hugging Face |
| Whisper large-v3 | 1,55B | no | 3,77 | MIT (según modelo original) | Hugging Face / OpenAI |
| Duyu-small | 49,3M | no | 6,62 (card) | no disponible en la información | Hugging Face |

Frente a Whisper large-v3, este modelo introduce más errores en FLEURS (5,28 % frente a 3,77 % en balbal) pero usa alrededor de 77 veces menos parámetros y es nativo de streaming. Frente a mihuai/turkish-stt-66m-v2 y balbal-v2, queda igualado en precisión con un tamaño menor. La ventaja frente a servicios en la nube (Chirp 3, Scribe) es la operación en local; la desventaja, el WER mayor.

## Limitaciones y advertencias

- Sesgos: no se documentan; el entrenamiento con 2,1 mil horas puede sobrerrepresentar ciertos acentos o dominios y no se detalla la composición del dataset.
- Alucinación: el modelo transcribe audio; en segmentos con ruido, silencio prolongado o música pueden aparecer inserciones o repeticiones típicas de RNN-T.
- Salida normalizada: no genera puntuación ni mayúsculas, y convierte los números a palabras; es necesario un paso de post-procesado si se necesita texto con puntuación.
- Idioma: está entrenado exclusivamente para turco; no se garantiza el comportamiento en otras lenguas ni code-switching.
- Licencia Apache 2.0 permisiva para uso comercial, pero se trata de un mirror comunitario; el autor original es oayk y conviene citar el trabajo original.
- Los conjuntos dev y test no son públicos, por lo que los WER de esas filas no son verificables de forma externa.
- El repositorio comunitario tiene 0 descargas y 0 likes; la versión original oayk/zipformer-asr-turkish-v1 es la fuente recomendada para producción.
- El uso con LM LSTM requiere cargar el modelo adicional de 10,2M de parámetros; el modo greedy ONNX int8 pierde entre 0,5 y 1,5 puntos de WER frente a beam 8 + LM + ILME.

## Enlaces

- Hugging Face (mirror comunitario): https://huggingface.co/turkishai/zipformer-asr-turkish-v1
- Modelo original: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio icefall: https://github.com/k2-fsa/icefall
- Sherpa-onnx: no se incluye URL en la información proporcionada
- Normalizador Damga: https://pypi.org/project/damga/
- Normalizador balbal: https://github.com/erayyap/balbal/tree/main/balbal/normalizer
- Paper: no disponible en la información proporcionada
