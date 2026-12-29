# Olaotse07/clickformer-mini-v1

## Resumen

ClickFormer-Mini v1 es un modelo de reconocimiento automático del habla (ASR) multilingüe de aproximadamente 300 millones de parámetros, desarrollado por el usuario Olaotse07 y publicado bajo licencia Apache-2.0. Está orientado a las lenguas del sur de África, incluidas las lenguas de clics khoisan, y cubre las 11 lenguas oficiales de Sudáfrica más Khoekhoegowab (`naq`) y ndebele del norte (`nde`), con un total de 13 idiomas.

El modelo parte de `hf-audio/omniasr-ctc-300m-v2` y se distribuye como paquetes ONNX cuantizados a INT8 para ejecución en CPU, con dos modos de funcionamiento: uno offline y otro de streaming causal en vivo con fragmentos de 320 ms. Su relevancia radica en que ofrece ASR de calidad razonable para lenguas africanas con recursos escasos y sonidos de clic, sin identificador de idioma explícito (zero-LID) y con inferencia en CPU sin GPU: aproximadamente 23,6× tiempo real en modo offline y 28,45 ms por fragmento de 320 ms en streaming.

La arquitectura es de tipo TDT (Token-and-Duration Transducer) con un mecanismo de enrutamiento "soft-MoE" entre familias lingüísticas. El repositorio ocupa 3,3 GB e incluye puntuaciones de evaluación completas sobre 38.138 fragmentos de prueba con separación estricta de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con enrutamiento soft-MoE por familias lingüísticas, derivada de `hf-audio/omniasr-ctc-300m-v2` |
| Parametros totales | ~300M |
| Parametros activos | no disponible |
| Longitud de contexto | Fragmentos de 5 s y 15 s en offline; ventana de streaming de 320 ms en modo causal en vivo |
| Tipos de cuantizacion | INT8 (MatMul-only INT8 con Conv1d y cabezas en FP32) para los motores ONNX de CPU; checkpoint PyTorch EMA completo (~1,3 GB) |
| Idiomas soportados | 13: `afr`, `eng`, `nbl`, `nso`, `sot`, `ssw`, `tsn`, `tso`, `ven`, `xho`, `zul`, `naq`, `nde` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (pares `.onnx` + `.weights`), checkpoint PyTorch `.pt` (EMA) y tokenizer SentencePiece (`sa2048`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `hf-audio/omniasr-ctc-300m-v2` y emplea una arquitectura TDT (Token-and-Duration Transducer) en lugar de CTC puro. Una ablación con el mismo checkpoint muestra que TDT supera a la cabeza CTC auxiliar en 17,72 puntos absolutos de WER (31,24 % frente a 48,96 % en macro WER). Incluye un router soft-MoE sin identificación previa de idioma que asigna las representaciones a familias lingüísticas; según la telemetría, las 13 lenguas se autoenrutan entre el 91,1 % y el 98,2 % hacia su familia (entropía media del router de 0,1597).

El entrenamiento utiliza varios corpus africanos y multilingües, entre ellos `basis-ai/basis-click-speech`, `dsfsi-anv/za-african-next-voices-compressed`, `dsfsi-anv/multilingual-nchlt-dataset`, `danielshaps/nchlt_speech_zul`, `dsfsi/lwazi-asr-corpus-compressed`, `DigitalUmuganda/Afrivoice_V2`, `andreoosthuizen/afrikaans-30s`, `fsicoli/common_voice_22_0`, `openslr/librispeech_asr` y `google/fleurs`. FLEURS y Sunbird son solo de evaluación. El número total de tokens de entrenamiento, la composición exacta del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada. Se menciona una cláusula de no-TTS de Swivuriso respetada por las licencias de los datasets originales.

## Capacidades

- Reconocimiento de voz multilingüe en 13 lenguas del sur de África, con cobertura de sonidos de clic.
- Detección automática de idioma (zero-LID) integrada en el router soft-MoE.
- Soporte de code-switching (cambio de idioma intra-utterance), según las etiquetas del modelo.
- Modo offline sobre clips de 5 s y 15 s.
- Modo de streaming causal en vivo con fragmentos de 320 ms.
- Robustez ante audio telefónico de 8 kHz (WER micro de 33,03 % en el conjunto de test).
- Ejecución en CPU sin GPU mediante motores ONNX Runtime cuantizados a INT8.
- Cabeza CTC auxiliar (`model_aux_ctc.int8`) para ablaciones.
- Tokenizer SentencePiece protegido de 2.048 tokens con 0,0 % de OOV.
- No hay soporte documentado de tool calling, agentes, visión ni audio de entrada más allá de ASR.

## Casos de uso

- Transcripción de audio telefónico en centros de atención al cliente en Sudáfrica: el modelo está entrenado y evaluado con audio de 8 kHz (WER micro de 33,03 %) y funciona en CPU, lo que permite desplegarlo en centralitas sin GPUs.
- Subtitulado en directo de reuniones o emisiones multilingües: el modo streaming con fragmentos de 320 ms y 28,45 ms de latencia por fragmento permite transcripción casi en tiempo real con detección automática de idioma.
- Sistemas de dictado o búsqueda por voz para lenguas con pocos recursos como `naq` (Khoekhoegowab), `nde` o `ven`, donde la oferta de ASR es escasa.
- Procesamiento por lotes de grandes archivos de audio en servidores CPU: el modo offline ofrece 22,9×–23,6× tiempo real con 1,47 GB de RSS pico, adecuado para transcripción masiva de archivos sin acelerador.
- Análisis de grabaciones de campo o entrevistas en ciencias sociales y lingüística: la separación estricta vocal y el soporte de clics permiten transcribir corpus africanos con un modelo bajo licencia Apache-2.0.
- Integración en aplicaciones móviles o de borde: los motores ONNX INT8 de ~344 MB y el consumo de 1,18 GB en streaming son compatibles con dispositivos sin GPU dedicada.
- Evaluación de modelos ASR para lenguas africanas: los JSON de evaluación (38.138 clips, ablaciones, FLEURS, Sunbird) sirven como referencia reproducible para comparar sistemas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 38.138 clips de test con separación de hablantes (60,8 h):

| Evaluación | Modo | Utterances | Macro WER | Macro CER | Micro WER / CER |
|---|---|---:|---:|---:|---|
| Test 13 lenguas (flagship) | Offline TDT | 38.138 | 31,24 % | 9,37 % | 30,58 % / 9,25 % |
| 13 lenguas — 16 kHz limpio | Offline TDT | 27.617 | — | — | 29,73 % / 8,92 % |
| 13 lenguas — telefonía 8 kHz | Offline TDT | 10.521 | — | — | 33,03 % / 10,26 % |
| Ablación CTC mismo checkpoint | Offline Aux-CTC | 38.138 | 48,96 % | 15,16 % | 47,56 % / 15,16 % |
| Streaming causal 320 ms | Streaming TDT | 38.138 | 47,90 % | 16,50 % | 47,30 % / 16,58 % |
| Zero-shot Sunbird SA (7 lenguas) | Offline TDT | 2.892 | 46,39 % | 16,72 % | 42,73 % / 15,70 % |
| Zero-shot FLEURS SA (5 lenguas) | Offline TDT | 3.596 | 49,90 % | 17,92 % | 50,45 % / 17,57 % |

WER y CER por lengua (offline TDT, conjunto de test):

| Lang | Lengua | Clips | WER | CER | Ruta soft-MoE | Precisión de clic |
|---|---|---:|---:|---:|---|---|
| `tsn` | Setswana | 4.273 | 24,68 % | 8,79 % | 98,2 % → Sotho-Venda-Tsonga | — |
| `afr` | Afrikaans | 2.332 | 24,74 % | 8,52 % | 97,0 % → Germanic/CS | — |
| `ven` | Tshivenda | 3.130 | 27,56 % | 8,24 % | 94,6 % → Sotho-Venda-Tsonga | — |
| `nso` | Sepedi | 2.674 | 28,55 % | 9,41 % | 94,5 % → Sotho-Venda-Tsonga | — |
| `tso` | Xitsonga | 3.512 | 28,74 % | 9,82 % | 91,6 % → Sotho-Venda-Tsonga | — |
| `sot` | Sesotho | 3.780 | 29,50 % | 10,65 % | 92,2 % → Sotho-Venda-Tsonga | 69,9 % recall |
| `eng` | Inglés sudafricano | 1.787 | 30,44 % | 8,67 % | 93,0 % → Germanic/CS | — |
| `ssw` | siSwati | 2.668 | 32,93 % | 7,90 % | 93,3 % → Nguni | 16,7 % Place CER · 81,2 % recall |
| `nde` | Ndebele del norte | 1.641 | 33,52 % | 8,22 % | 97,9 % → Nguni | 13,7 % Place CER · 83,8 % recall |
| `xho` | isiXhosa | 4.752 | 34,11 % | 8,96 % | 96,2 % → Nguni | 12,3 % Place CER · 82,6 % recall |
| `naq` | Khoekhoegowab | 265 | 35,17 % | 12,69 % | 96,0 % → Khoe-Kwadi | 10,9 % Place CER · 82,4 % recall |
| `nbl` | isiNdebele SA | 3.452 | 37,29 % | 9,26 % | 91,1 % → Nguni | 63,8 % recall |
| `zul` | isiZulu | 3.872 | 38,88 % | 10,70 % | 97,1 % → Nguni | 17,9 % Place CER · 80,5 % recall |

Latencia en CPU (4 hilos, x86_64 Linux, sin GPU):

| Modo | Tamaño del paquete | p50 / p95 | Throughput | Peak RSS (delta) |
|---|---:|---|---|---|
| Offline clip 5 s | 343,53 MB | 211,83 ms / 226,36 ms | 23,60× tiempo real | 1,47 GB (+811 MB) |
| Offline clip 15 s | 343,53 MB | 654,77 ms / 739,58 ms | 22,91× tiempo real | 1,47 GB (+811 MB) |
| Streaming 320 ms | 343,88 MB | 28,45 ms / 28,73 ms por chunk (348,45 ms e2e) | 11,25× tiempo real | 1,18 GB (+380 MB) |

## Requisitos de hardware

- VRAM: no aplica en los motores ONNX distribuidos; la inferencia se realiza en CPU con pico de 1,47 GB (offline) o 1,18 GB (streaming) de RSS sobre un sistema base.
- CPU: los datos de latencia se midieron con 4 hilos en x86_64 Linux; se desconoce el modelo de CPU exacto.
- GPU: no se documentan requisitos ni benchmarks en GPU; el checkpoint PyTorch EMA (~1,3 GB) se puede cargar en GPU pero no hay cifras publicadas.
- Cabe en GPUs de consumo, pero el propósito declarado del paquete es CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnx`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 211,83 ms p50 para un clip de 5 s (23,6× tiempo real) y 28,45 ms p50 por chunk de 320 ms en streaming (11,25× tiempo real).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClickFormer-Mini v1 | ~300M | Clips de 5–15 s offline; 320 ms streaming | 13 lenguas del sur de África | Apache-2.0 | ONNX en HF, checkpoint PyTorch |
| `hf-audio/omniasr-ctc-300m-v2` (modelo base) | ~300M | no disponible | no disponible en la información | no disponible en la información | Hugging Face |
| `Olaotse07/click-asr-omni-300m` v1.1 (CTC puro) | ~300M | no disponible | mismas 13 lenguas | Apache-2.0 | Hugging Face |
| Otros ASR multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `omniasr-ctc-300m-v2` sirve de referencia directa, ya que ClickFormer-Mini lo sustituye con cabeceras TDT y soft-MoE; la comparación con sistemas ASR genéricos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El WER macro todavía es de 31,24 % en el test de 13 lenguas; la calidad es inferior en `zul` (38,88 %), `nbl` (37,29 %) y `xho` (34,11 %), por lo que los casos con esas lenguas requieren validación adicional.
- En streaming el WER macro sube a 47,90 %, muy superior al modo offline; no es adecuado para transcripciones de alta precisión en tiempo real.
- La precisión en lugar de clics es baja en varias lenguas (`naq` 10,9 % Place CER, `xho` 12,3 %, `nde` 13,7 %, `ssw` 16,7 %, `zul` 17,9 %), aunque el recall esté por encima del 80 %.
- El número de clips de evaluación para `naq` es muy reducido (265), por lo que las cifras de esa lengua tienen alta incertidumbre.
- En zero-shot sobre FLEURS y Sunbird el macro WER ronda el 46–50 %, evidenciando degradación ante dominios y corpus no vistos durante el entrenamiento.
- Los motores distribuidos están cuantizados a INT8 y con ventana de 5–15 s en offline; clips más largos requieren segmentación manual o encadenamiento.
- Riesgo de alucinación y errores de segmentación en audio con ruido, música o solapamiento de hablantes; no se documentan medidas específicas contra ello.
- La licencia Apache-2.0 permite uso comercial, pero el audio bruto de entrenamiento no se redistribuye y existen restricciones de datasets originales (cláusula no-TTS de Swivuriso) que afectan a reentrenamientos.
- El modelo no incluye identificación explícita de idioma; el enrutamiento soft-MoE es interno y no expone etiquetas de idioma al usuario.
- No hay datos publicados sobre sesgos demográficos, de género o de acento fuera de los corpus de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olaotse07/clickformer-mini-v1
- Repositorio de código, configuraciones de entrenamiento e informes JSON: https://github.com/Olaotse07/ClickFormer-Mini
- Versión anterior CTC puro (v1.1): https://huggingface.co/Olaotse07/click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
