# typhoon-ai/typhoon-asr-edge-streaming

## Resumen

Typhoon ASR Edge Streaming es la variante en streaming del modelo de reconocimiento automático del habla Typhoon ASR Edge, desarrollado por el equipo de Typhoon AI (OpenTyphoon). Se trata de un FastConformer de tan solo 33 millones de parámetros con cabezas híbridas TDT y CTC, inicializado a partir del modelo offline homónimo y afinado con convoluciones causales y un contexto de atención acotado para permitir la transcripción incremental de audio en tailandés.

Su relevancia radica en la combinación de un tamaño muy reducido (0,3 GB de repositorio) con un rendimiento competitivo frente a modelos de más de 600 millones de parámetros en tareas de streaming, lo que lo hace apto para despliegue en dispositivos de borde. Un único checkpoint sirve tres modos de inferencia (0,96 s de look-ahead por defecto, 0,48 s de baja latencia y contexto completo) gracias a un entrenamiento dual, y admite la técnica Typhoon Keyword Boosting con un verificador propio publicado.

El modelo está especializado exclusivamente en tailandés y se distribuye bajo licencia CC BY-SA 4.0. Incluye artefactos auxiliares como el tokenizador SentencePiece, el verificador de keyword boosting y pesos de transliteración latín-tailandés, además de un motor de inferencia en Rust para streaming real por chunks con cachés del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezas híbridas TDT y CTC, convoluciones y subsampling causales |
| Parametros totales | 33,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto de atención configurable: [130, 12] frames pasado/futuro (por defecto), [70, 6] (baja latencia), [-1, -1] (contexto completo); frames de 80 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.nemo` (NeMo), tokenizador SentencePiece, verificador JSON, pesos PyTorch (`.pt`) para transliterador |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con atención de contexto fragmentado y limitado (`chunked_limited`) y tamaño de contexto `[[130, 12], [70, 6], [-1, -1]]`. Tanto las convoluciones como el subsampling son causales en todos los modos, con frames de 80 ms. Los frames pasados no añaden latencia; son los frames futuros los que determinan la latencia algorítmica: 0,96 s en el modo por defecto (10,4 s de contexto pasado) y 0,48 s en el modo de baja latencia (5,6 s de contexto pasado).

El entrenamiento parte del modelo offline Typhoon ASR Edge y utiliza el mismo corpus de 4.219,4 horas con las mismas etiquetas. La innovación clave es el entrenamiento dual: cada lote se codifica en contexto completo y en un contexto de streaming elegido de {[130, 12], [70, 6]}, con la pérdida calculada sobre ambas pasadas más una divergencia KL (peso 1,0) entre las posteriores CTC de contexto completo y de streaming. Las utterances se concatenan con probabilidad 0,7, hasta 6 utterances y 40 s, para evitar el colapso en audio largo. Se usó AdamW con learning rate máximo de 1,5e-4, schedule coseno con 1.000 pasos de warm-up hasta 1e-6, 200 s de audio por micro-lote con acumulación de gradiente 2, precisión mixta bf16, 8 épocas (303.797 pasos) y una H100 durante 25,3 h.

## Capacidades

- Reconocimiento automático del habla en tailandés con transcripción incremental en streaming.
- Tres modos de inferencia con un único checkpoint: 0,96 s de look-ahead (por defecto), 0,48 s de baja latencia y contexto completo.
- Decodificación dual: greedy TDT y greedy CTC.
- Streaming real chunk-by-chunk con cachés del encoder, sin revisión del texto ya emitido (implementado en el motor Rust).
- Keyword boosting con verificador publicado (`verifier_v5.json`, 55 características, umbrales 0,6 para tailandés y 0,2 para latín).
- Transliteración latín-tailandés mediante pesos `translit_nn.pt`.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Subtitulado en directo de contenido en tailandés: el modo de 0,96 s de look-ahead permite generar subtítulos con menos de un segundo de retraso sobre audio en vivo, adecuado para retransmisiones y reuniones.
- Asistentes de voz en dispositivos de borde: con 33 M de parámetros y 0,3 GB de repositorio, el modelo cabe en hardware embebido y puede ejecutarse localmente sin conexión.
- Transcripción de atención al cliente: el motor Rust reporta 651 streams en tiempo real en una VM de 4 núcleos Sapphire Rapids, lo que permite procesar muchas llamadas concurrentes en un servidor modesto.
- Dictado y notas de voz en aplicaciones móviles: el modo de 0,48 s reduce la latencia percibida en interfaces de dictado interactivo.
- Reconocimiento de entidades habladas con keyword boosting: el verificador permite sesgar el reconocimiento hacia nombres propios, entidades bancarias o términos de dominio, con una recall del 87,8 y P(FA) de 0,05 en el benchmark thai-contextasr-bench.
- Transcripción por lotes de archivos largos: el modo de contexto completo ofrece la menor CER (6,44 en gigaspeech2-typhoon) para procesamiento offline de grabaciones.
- Integración en pipelines de análisis de audio: la salida JSONL de referencia y el formato NeMo facilitan la validación de paridad y la integración en sistemas existentes.

## Benchmarks y rendimiento

CER macro normalizada en % (espacios eliminados; números, préstamos y partículas coloquiales unificados; CER por utterance limitada al 100%). LOTUSDIS es la media de los tres micrófonos cercanos del conjunto de test.

| Modelo | Params | Look-ahead | gigaspeech2-typhoon | TVSpeech | LOTUSDIS (micrófonos cercanos) |
|---|---|---|---|---|---|
| Typhoon ASR Edge Streaming | 33M | 0,48 s | 8,61 | 9,84 | 32,12 |
| Typhoon ASR Edge Streaming | 33M | 0,96 s | 7,64 | 8,72 | 30,42 |
| Typhoon ASR Edge Streaming, contexto completo | 33M | – | 6,44 | 7,51 | 29,31 |
| Typhoon ASR Streaming | 0,6B | 0,48 s | 6,66 | 9,97 | 29,69 |
| Typhoon ASR Streaming | 0,6B | 1,0 s | 6,63 | 9,88 | 29,50 |
| OpenThai2.0-ASR-Streaming | 0,64B | 0,48 s | 6,67 | 10,14 | 21,81 |
| OpenThai2.0-ASR-Streaming | 0,64B | 1,0 s | 6,78 | 9,75 | 21,58 |
| Typhoon ASR Edge (offline) | 33M | – | 6,63 | 7,38 | 31,58 |

Keyword boosting en `wayu-ai/thai-contextasr-bench` en modo 0,96 s (bias@50 = entidades habladas más 50 distractores no hablados):

| Sistema | none: CER / recall | bias@50: CER / recall / P(FA) |
|---|---|---|
| Typhoon ASR Edge Streaming, 0,96 s | 7,07 / 31,6 | – |
| + Typhoon Keyword Boosting | | 5,29 / 87,8 / 0,05 |
| Typhoon ASR Edge (offline) + Keyword Boosting | 6,65 / 32,7 | 4,85 / 87,8 / 0,03 |

En el motor Rust, con 0,96 s de look-ahead: 6,9 ms de cómputo por chunk de 1,04 s y 651 streams en tiempo real en una VM de 4 núcleos Sapphire Rapids.

## Requisitos de hardware

- VRAM estimada: muy baja; con 33 M de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento usó una H100, pero la inferencia es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU; el motor Rust demuestra 651 streams en tiempo real en 4 núcleos.
- Opciones de despliegue: NeMo (`ASRModel.restore_from`), script `inference/transcribe.py` del repositorio compañero y motor de inferencia en Rust (https://github.com/pongib/typhoon-asr-inference).
- Latencia y throughput: 6,9 ms de cómputo por chunk de 1,04 s a 0,96 s de look-ahead; 651 streams en tiempo real en una VM de 4 núcleos Sapphire Rapids.

## Comparativa con modelos similares

| Modelo | Params | Look-ahead | CER gigaspeech2-typhoon | CER TVSpeech | Licencia |
|---|---|---|---|---|---|
| Typhoon ASR Edge Streaming | 33M | 0,96 s | 7,64 | 8,72 | CC BY-SA 4.0 |
| Typhoon ASR Streaming | 0,6B | 1,0 s | 6,63 | 9,88 | no disponible |
| OpenThai2.0-ASR-Streaming | 0,64B | 1,0 s | 6,78 | 9,75 | no disponible |

El modelo de 33 M ofrece una CER competitiva en TVSpeech frente a modelos casi 20 veces mayores, con una penalización mayor en gigaspeech2-typhoon y en LOTUSDIS. Su ventaja principal es el coste computacional y la viabilidad en dispositivos de borde.

## Limitaciones y advertencias

- Solo soporta tailandés; no hay capacidades multilingües.
- El rendimiento en micrófonos cercanos (LOTUSDIS) es notablemente peor que en otros conjuntos (30,42 frente a 8,72 en TVSpeech), lo que sugiere sensibilidad a condiciones acústicas.
- La model card indica que las limitaciones son las mismas que las del modelo offline, pero el texto disponible se corta en ese punto; no se detallan más caveats.
- El verificador de keyword boosting se ajustó en un benchmark interno de dominio bancario y nunca se afinó en `thai-contextasr-bench`, por lo que su generalización a otros dominios no está garantizada.
- En streaming, el reemplazo por keyword boosting se aplica al cerrar una utterance o segmento endpointado, no revisando texto ya emitido; esto limita la corrección retroactiva.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribuir al autor.
- No se publican datos sobre cuantización ni sobre sesgos específicos del modelo.
- Riesgo de alucinación inherente a los sistemas ASR, especialmente en audio ruidoso o con habla solapada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-asr-edge-streaming
- Modelo offline: https://huggingface.co/typhoon-ai/typhoon-asr-edge
- Paper: https://arxiv.org/abs/2611.39339
- Keyword boosting y evaluación: https://github.com/warit-s/typhoon-asr-edge
- Motor de inferencia en Rust: https://github.com/pongib/typhoon-asr-inference
- Web oficial: https://opentyphoon.ai
- Demo: https://huggingface.co/spaces/Warit/typhoon-asr-edge-demo
