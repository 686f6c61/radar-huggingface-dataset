# typhoon-ai/typhoon-asr-edge

## Resumen

Typhoon ASR Edge es un modelo de reconocimiento automático del habla (ASR) en tailandés de 33,1 millones de parámetros, desarrollado por Typhoon AI (OpenTyphoon) y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. Emplea un encoder FastConformer de 16 capas con subsampling 8x y una cabeza híbrida que combina un transductor token-and-duration (TDT) con una cabeza CTC auxiliar, entrenado desde cero sobre 4.219 horas de audio en tailandés con licencias abiertas.

Su relevancia radica en dos factores: por un lado, está diseñado para inferencia en CPU y dispositivos edge, con un motor en Rust que procesa una locución de 3,7 segundos en 6,5 ms usando 8 hilos y 0,4 GB de memoria residente; por otro, la cabeza CTC habilita "Typhoon Keyword Boosting", una técnica de decodificación que permite sesgar el reconocimiento hacia una lista de palabras clave en tiempo de inferencia sin reentrenar, elevando el recall de entidades en el benchmark `thai-contextasr-bench` del 32,7% al 87,8%.

El modelo forma parte de una familia más amplia que incluye una variante streaming (`typhoon-asr-edge-streaming`) y un modelo de mayor tamaño (`Typhoon ASR Real-time`, 115M), todos orientados al ecosistema tailandés de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (16 capas, d=256, 4 cabezas de atención, subsampling 8x) con cabeza TDT + CTC auxiliar |
| Parámetros totales | 33,1M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio procesada por frames de 80 ms; sin límite explícito documentado) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC-BY-SA-4.0 (sujeto a OpenTyphoon Terms and Conditions) |
| Formato de pesos | NeMo (`.nemo`), checkpoint `typhoon_asr_edge.nemo` |
| Entrada de audio | 16 kHz mono, 80-bin log-mel, ventana de 25 ms, hop de 10 ms |
| Tokenizer | SentencePiece BPE, 2.048 piezas (caracteres tailandeses completos, a-z, A-Z, 0-9) |
| Framework | NeMo (`EncDecHybridRNNTCTCBPEModel`) |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida FastConformer con subsampling 8x, lo que produce un frame por cada 80 ms de audio. Sobre el encoder se sitúan dos cabezas: una cabeza TDT (Token-and-Duration Transducer) con duraciones 0-4, que es la que se usa en decodificación greedy por defecto, y una cabeza CTC auxiliar con peso de pérdida 0,3. La elección de un tokenizer BPE de 2.048 piezas (aproximadamente tres caracteres por pieza) responde a una restricción técnica: la cabeza CTC solo puede emitir un token por frame, y el tailandés supera habitualmente los diez caracteres por segundo, por lo que un tokenizer a nivel de carácter exigiría un frame rate más fino.

El entrenamiento se realizó desde cero sobre 4.219 horas de audio en tailandés procedente de datasets públicos con licencias permisivas o share-alike (de ahí la licencia final CC-BY-SA-4.0). El corpus fue reetiquetado mediante consenso de profesores (Typhoon Whisper Large V3, Typhoon Whisper Turbo y Qwen3-ASR-1.7B) utilizando el modelo Typhoon ASR Real-time como referencia. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales.

La innovación técnica más destacable es **Typhoon Keyword Boosting**: dada una lista de palabras clave, el pipeline (1) busca cada keyword en las posteriores CTC, (2) verifica cada candidato re-puntuando la frase editada bajo ambas cabezas con un clasificador gradient-boosted de 55 características, y (3) inserta las keywords aceptadas en la transcripción. El verificador publicado (`keyword_boosting/verifier_v5.json`) tiene umbrales 0,6 para tailandés y 0,3 para latino, y se ajustó sobre un benchmark interno del dominio bancario, nunca sobre `thai-contextasr-bench`. Incluye un transliterador latino-a-tailandés (`translit_nn.pt`) para keywords en alfabeto latino.

## Capacidades

- Reconocimiento automático del habla en tailandés, con salida de texto y transcripción offline (modo batch) o streaming (modelo companion `typhoon-asr-edge-streaming`).
- Decodificación híbrida: TDT greedy por defecto y CTC auxiliar, lo que permite operar con cualquiera de las dos cabezas.
- Keyword boosting en tiempo de decodificación: sesgo hacia listas de entidades (nombres propios, topónimos, marcas) sin reentrenamiento.
- Transliteración de keywords en alfabeto latino a tailandés para el boosting.
- Escritura de números como palabras tailandesas, coherente con las etiquetas de entrenamiento.
- Inferencia en CPU y dispositivos edge con motor en Rust (HTTP compatible con OpenAI y streaming WebSocket).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido, al ser un modelo puramente ASR.

## Casos de uso

- **Transcripción de audio en dispositivos edge sin GPU**: el modelo cabe en 0,3 GB de repo y procesa una locución de 3,7 s en 6,5 ms sobre 8 hilos de una VM Sapphire Rapids de 4 núcleos, con 0,4 GB de memoria residente. Es adecuado para raspberry pi, cajas de voz o dispositivos IoT que transcriben tailandés sin conexión a la nube.
- **Atención al cliente en tailandés con vocabulario específico**: el keyword boosting eleva el recall de entidades del 32,7% al 87,8% con una tasa de falsos positivos del 0,03% (bias@50), lo que permite reconocer nombres de productos, sucursales o titulares de cuentas en conversaciones de call center sin reentrenar el modelo.
- **Transcripción de reuniones y actas en tailandés**: el modelo soporta modo offline y modo streaming, y la variante streaming en modo full-context obtiene 6,44 CER en gigaspeech2-typhoon, lo que permite generar actas con marcas temporales y corrección posterior mediante boosting de nombres de asistentes.
- **Servicio HTTP compatible con OpenAI**: el motor Rust expone endpoints HTTP y WebSocket con boosting incluido, con 17.019 peticiones por minuto y 8 workers, lo que permite sustituir APIs comerciales de ASR en pipelines existentes sin cambiar el cliente.
- **Sesgo de vocabulario en dominios regulados**: el verificador `verifier_v5.json` se ajustó sobre un benchmark interno bancario, por lo que el modelo con boosting es directamente aplicable a transcripción de llamadas con números de cuenta, DNI o productos financieros en tailandés.
- **Evaluación y benchmarking de ASR tailandés**: el repositorio companion incluye el scorer y las hipótesis para reproducir las tablas de `gigaspeech2-typhoon`, `TVSpeech`, `LOTUSDIS` y `thai-contextasr-bench`, útil para investigadores que necesiten una línea base reproducible.
- **Transcripción de audio con números hablados**: al escribir los números como palabras tailandesas, encaja en pipelines que posteriormente normalizan a dígitos, sin ambigüedad entre formas numéricas y palabras.

## Benchmarks y rendimiento

CER macro normalizado en % (espacios eliminados; dígitos frente a palabras numéricas tailandesas, grafías de préstamos y partículas coloquiales unificadas en ambos lados; CER por locución limitado al 100%). LOTUSDIS es la media de los tres micrófonos cercanos (solapa, micrófono de conferencia, altavoz) del conjunto de test.

| Modelo | Params | gigaspeech2-typhoon | TVSpeech | LOTUSDIS (close mics) |
|---|---|---|---|---|
| Gemini 3.5 Transcribe | – | 4,95 | 5,06 | 23,24 |
| Typhoon Whisper Large V3 | 1,55B | 4,51 | 4,74 | 26,41 |
| Qwen3-ASR-1.7B | 1,7B | 5,35 | 7,70 | 24,09 |
| Typhoon ASR Real-time | 115M | 5,50 | 7,23 | 29,32 |
| **Typhoon ASR Edge** | **33M** | 6,63 | 7,38 | 31,58 |
| Typhoon ASR Edge Streaming (full-context) | 33M | 6,44 | 7,51 | 29,31 |

Keyword boosting sobre `wayu-ai/thai-contextasr-bench` (2.062 locuciones; bias@50 = entidades habladas más 50 distractores no hablados). Recall y P(FA) (porcentaje de distractores no hablados que aparecen en la transcripción) según el scorer del propio benchmark:

| Sistema | none: CER / recall | bias@50: CER / recall / P(FA) | bias@500: recall / P(FA) |
|---|---|---|---|
| Typhoon ASR Edge | 6,65 / 32,7 | – | – |
| **Typhoon ASR Edge + Typhoon Keyword Boosting** | – | **4,85 / 87,8 / 0,03** | **80,2 / 0,01** |
| Qwen3-ASR-1.7B, keyword list en el prompt | 5,89 / 39,1 | 6,18 / 52,3 / 0,43 | 41,1 / 0,01 |
| Nemotron-3.5-Transcribe, keyword list en el prompt | 12,75 / 43,6 | 5,86 / 75,4 / 0,15 | 37,0 / 19,4 |
| Azure AI Speech + phrase list | 5,02 / 45,3 | 4,65 / 56,4 / 0,01 | 55,4 / 0,01 |
| Gemini 3.5 Transcribe + custom vocabulary | 3,57 / 65,7 | 2,76 / 90,6 / 0,01 | 82,1 / 0,01 |

Rendimiento del motor Rust en CPU: 6,5 ms por locución de 3,7 s sobre 8 hilos de una VM Sapphire Rapids de 4 núcleos, 15,8 ms en un solo hilo, 17.019 peticiones por minuto con 8 workers y 0,4 GB de memoria residente.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint NeMo ocupa aproximadamente 0,3 GB en disco; en CPU el motor Rust reporta 0,4 GB de memoria residente. No se documentan requisitos de VRAM en GPU porque el modelo está orientado a CPU y edge.
- **GPU recomendadas**: no aplica de forma específica; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer con unos pocos cientos de MB de VRAM, aunque la documentación prioriza despliegue en CPU.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer moderna (RTX 3060 o superior, o incluso inferiores) por el tamaño del modelo (33M parámetros).
- **Opciones de despliegue**:
  - NeMo (`ASRModel.restore_from` con `typhoon_asr_edge.nemo`), en CPU o GPU.
  - Motor Rust `typhoon-asr-inference` con servidor HTTP compatible con OpenAI y WebSocket streaming, keyword boosting incluido.
  - Repositorio companion `typhoon-asr-edge` con CLI de transcripción, pipeline de boosting y scorer.
- **Latencia y throughput estimados**: 6,5 ms por locución de 3,7 s con 8 hilos en Sapphire Rapids de 4 núcleos; 15,8 ms en un hilo; 17.019 peticiones por minuto con 8 workers; 0,4 GB de memoria residente.

## Comparativa con modelos similares

| Modelo | Params | Contexto / modalidad | CER gigaspeech2-typhoon | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon ASR Edge | 33M | ASR tailandés offline, CPU/edge | 6,63 | CC-BY-SA-4.0 | Hugging Face, motor Rust |
| Typhoon ASR Real-time | 115M | ASR tailandés streaming | 5,50 | No disponible en la información | Hugging Face (familia Typhoon) |
| Typhoon Whisper Large V3 | 1,55B | ASR multilingüe basado en Whisper | 4,51 | No disponible en la información | Hugging Face (familia Typhoon) |
| Qwen3-ASR-1.7B | 1,7B | ASR multilingüe con prompt de keywords | 5,35 | No disponible en la información | Hugging Face |
| Gemini 3.5 Transcribe | – | ASR en la nube con vocabulario personalizado | 4,95 | Propietaria | API de Google |

El modelo se sitúa como la opción más pequeña de la comparativa (33M frente a 115M-1,7B), con un CER entre 1 y 2 puntos por encima de los modelos de mayor tamaño en los benchmarks limpios, pero con la ventaja de ejecutarse en CPU y de incorporar keyword boosting que iguala o supera a los modelos comerciales en recall de entidades (87,8% frente a 52,3% de Qwen3-ASR-1.7B con la lista en el prompt y 56,4% de Azure con phrase list en bias@50).

## Limitaciones y advertencias

- **Solo tailandés**: el modelo está entrenado exclusivamente en tailandés; no soporta otros idiomas ni code-switching documentado, salvo keywords en alfabeto latino mediante transliteración.
- **Riesgo de alucinación en ASR**: como todo modelo de transcripción, puede producir inserciones o sustituciones en audio ruidoso o con acentos no representados en el corpus de entrenamiento; el CER en LOTUSDIS (31,58) es notablemente peor que en audio limpio, lo que refleja la dificultad con micrófonos lejanos.
- **Keyword boosting con falsos positivos**: aunque la tasa de falsos positivos es muy baja (0,03% en bias@50 y 0,01% en bias@500), el verificador se ajustó sobre un benchmark interno bancario y podría no generalizar a otros dominios; conviene recalibrar los umbrales (0,6 tailandés / 0,3 latino) si el dominio cambia.
- **Licencia share-alike**: la licencia CC-BY-SA-4.0 obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos comerciales cerrados; además, el uso está sujeto a los OpenTyphoon Terms and Conditions.
- **Números como palabras**: el modelo escribe los números como palabras tailandesas, por lo que cualquier pipeline posterior debe normalizar a dígitos si se necesita esa representación.
- **Sin cuantizaciones publicadas**: no se documentan versiones GGUF, ONNX ni cuantizadas; el despliegue está atado al formato NeMo o al motor Rust proporcionado.
- **Ventana de contexto no documentada**: no se especifica una longitud máxima de audio por llamada; el modo streaming (modelo companion) es la opción recomendada para audio largo.
- **Dependencia de NeMo**: la carga en Python requiere la librería NeMo y sus dependencias, lo que puede complicar despliegues ligeros fuera del motor Rust.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-asr-edge
- Modelo streaming companion: https://huggingface.co/typhoon-ai/typhoon-asr-edge-streaming
- Paper: https://arxiv.org/abs/2611.39339
- Repositorio de keyword boosting y evaluación: https://github.com/warit-s/typhoon-asr-edge
- Motor de inferencia en Rust: https://github.com/pongib/typhoon-asr-inference
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Warit/typhoon-asr-edge-demo
- Web de OpenTyphoon: https://opentyphoon.ai
- Términos y condiciones de OpenTyphoon: https://opentyphoon.ai/tac
