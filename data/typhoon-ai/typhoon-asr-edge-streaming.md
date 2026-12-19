# typhoon-ai/typhoon-asr-edge-streaming

## Resumen

Typhoon ASR Edge Streaming es la variante en modo streaming del modelo de reconocimiento automático del habla Typhoon ASR Edge, desarrollado por Typhoon AI (OpenTyphoon) para transcripción de tailandés en dispositivos con recursos limitados. Se trata de un FastConformer de 33,1 millones de parámetros con cabezas híbridas TDT y CTC, inicializado a partir del modelo offline y ajustado con convoluciones causales y un contexto de atención acotado para permitir inferencia en tiempo real con latencia algorítmica de 0,96 s o 0,48 s.

Su relevancia radica en que un único checkpoint sirve tres modos de operación (look-ahead de 0,96 s, look-ahead de 0,48 s e inferencia de contexto completo) gracias a un entrenamiento dual, y en que incorpora soporte nativo de Typhoon Keyword Boosting con un verificador propio. El modelo está pensado para despliegue en el borde: el motor de inferencia en Rust reporta 6,9 ms de cómputo por fragmento de 1,04 s y 651 flujos en tiempo real en una máquina de 4 núcleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer con attention `chunked_limited`) con cabezas híbridas TDT y CTC |
| Parametros totales | 33,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto de atención configurable: [130, 12] frames (0,96 s look-ahead, 10,4 s de pasado), [70, 6] frames (0,48 s look-ahead, 5,6 s de pasado) o [-1, -1] (contexto completo). Frames de 80 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC-BY-SA-4.0 (sujeto a OpenTyphoon Terms and Conditions) |
| Formato de pesos | `.nemo` (NeMo); tokenizer SentencePiece; verificador en JSON; transliterador en `.pt` |

## Arquitectura y entrenamiento

El encoder es un FastConformer con `att_context_style chunked_limited`, convoluciones causales y subsampling causal en todos los modos, con frames de 80 ms. Las cabezas de decodificación son híbridas TDT y CTC, y el tokenizer SentencePiece se comparte con el modelo offline Typhoon ASR Edge. El modelo se inicializó desde Typhoon ASR Edge y se ajustó sobre el mismo corpus de 4.219,4 horas y las mismas etiquetas.

El entrenamiento es dual: cada lote se codifica en contexto completo y en un contexto streaming muestreado de {[130, 12], [70, 6]}, con pérdida sobre ambas pasadas más una divergencia KL (peso 1,0) entre las posteriores CTC de contexto completo y streaming. Las locuciones se concatenan con probabilidad 0,7, hasta 6 locuciones y 40 s, para evitar el colapso en audio largo. Se usó AdamW, learning rate pico de 1,5e-4, schedule coseno con 1.000 pasos de warm-up hasta 1e-6, 200 s de audio por micro-lote con acumulación de gradiente 2, precisión mixta bf16, 8 épocas (303.797 pasos) y una H100 durante 25,3 h.

## Capacidades

- Reconocimiento automático del habla en tailandés con streaming real y caches de encoder (el texto no se revisa una vez emitido en el motor Rust).
- Tres modos de inferencia con un solo checkpoint: 0,96 s de look-ahead (por defecto), 0,48 s de look-ahead y contexto completo.
- Decodificación híbrida TDT y CTC.
- Typhoon Keyword Boosting con verificador publicado (`verifier_v5.json`, 55 características, umbrales 0,6 para tailandés y 0,2 para latino) y transliterador latino-a-tailandés.
- Evaluación de paridad mediante transcripciones de referencia incluidas en el repo.
- No se indica soporte de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con 33 M de parámetros y 6,9 ms de cómputo por fragmento de 1,04 s, puede ejecutarse en CPU de bajo consumo para subtitulado o dictado local en tailandés.
- Atención al cliente por voz: el modo de 0,96 s de look-ahead permite transcribir llamadas con latencia inferior a un segundo y boosting de nombres de producto o entidades bancarias con el verificador incluido.
- Subtitulado de vídeo y retransmisiones: el modo de 0,48 s reduce la latencia a medio segundo para subtítulos en directo, con la opción de contexto completo para transcripción posterior de mayor calidad.
- Asistentes de voz embebidos: el tamaño de 0,3 GB del repositorio y la compatibilidad con NeMo facilitan la integración en asistentes locales sin dependencia de la nube.
- Procesado de audio largo por lotes: el modo de contexto completo (CER de 6,44 en gigaspeech2-typhoon y 7,51 en TVSpeech) sirve para transcripción offline de grabaciones, mientras que los modos streaming cubren el mismo pipeline en directo.
- Reconocimiento de entidades habladas en dominios específicos: el keyword boosting con `verifier_v5.json` eleva el recall del 31,6 % al 87,8 % con una tasa de falsos positivos de 0,05 en el benchmark `thai-contextasr-bench`.
- Despliegue en servidores modestos: el motor Rust sostiene 651 flujos concurrentes en tiempo real en una VM de 4 núcleos Sapphire Rapids, adecuado para centralitas o servicios de transcripción multi-cliente.

## Benchmarks y rendimiento

CER macro normalizado en % (espacios eliminados, números y partículas unificados, CER por locución limitado al 100 %). LOTUSDIS es la media de los tres micrófonos cercanos del conjunto de test.

| Modelo | Parametros | Look-ahead | gigaspeech2-typhoon | TVSpeech | LOTUSDIS (micrófonos cercanos) |
|---|---|---|---|---|---|
| Typhoon ASR Edge Streaming | 33 M | 0,48 s | 8,61 | 9,84 | 32,12 |
| Typhoon ASR Edge Streaming | 33 M | 0,96 s | 7,64 | 8,72 | 30,42 |
| Typhoon ASR Edge Streaming (contexto completo) | 33 M | – | 6,44 | 7,51 | 29,31 |
| Typhoon ASR Streaming | 0,6 B | 0,48 s | 6,66 | 9,97 | 29,69 |
| Typhoon ASR Streaming | 0,6 B | 1,0 s | 6,63 | 9,88 | 29,50 |
| OpenThai2.0-ASR-Streaming | 0,64 B | 0,48 s | 6,67 | 10,14 | 21,81 |
| OpenThai2.0-ASR-Streaming | 0,64 B | 1,0 s | 6,78 | 9,75 | 21,58 |
| Typhoon ASR Edge (offline) | 33 M | – | 6,63 | 7,38 | 31,58 |

Keyword boosting en `wayu-ai/thai-contextasr-bench`, modo 0,96 s (bias@50 = entidades habladas más 50 distractores no hablados):

| Sistema | Sin boosting: CER / recall | bias@50: CER / recall / P(FA) |
|---|---|---|
| Typhoon ASR Edge Streaming, 0,96 s | 7,07 / 31,6 | – |
| + Typhoon Keyword Boosting | – | 5,29 / 87,8 / 0,05 |
| Typhoon ASR Edge (offline) + Typhoon Keyword Boosting | 6,65 / 32,7 | 4,85 / 87,8 / 0,03 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 33,1 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una H100, pero la inferencia está orientada a dispositivos de borde y CPU.
- Cabe en GPU consumer: sí, por tamaño (33 M de parámetros), aunque no hay cifras publicadas de VRAM por cuantización.
- Opciones de despliegue: NeMo (`ASRModel.restore_from`), script CLI `inference/transcribe.py` del repositorio companion y motor de inferencia en Rust (`typhoon-asr-inference`) con streaming real por fragmentos y caches de encoder.
- Latencia y throughput: 6,9 ms de cómputo por fragmento de 1,04 s con look-ahead de 0,96 s; 651 flujos en tiempo real en una VM de 4 núcleos Sapphire Rapids. La latencia algorítmica es de 0,96 s o 0,48 s según el modo.

## Comparativa con modelos similares

| Modelo | Parametros | Look-ahead | gigaspeech2-typhoon | TVSpeech | LOTUSDIS | Licencia |
|---|---|---|---|---|---|---|
| Typhoon ASR Edge Streaming | 33 M | 0,96 s | 7,64 | 8,72 | 30,42 | CC-BY-SA-4.0 |
| Typhoon ASR Streaming | 0,6 B | 1,0 s | 6,63 | 9,88 | 29,50 | no disponible |
| OpenThai2.0-ASR-Streaming | 0,64 B | 1,0 s | 6,78 | 9,75 | 21,58 | no disponible |
| Typhoon ASR Edge (offline) | 33 M | – | 6,63 | 7,38 | 31,58 | no disponible |

Frente a Typhoon ASR Streaming (0,6 B) y OpenThai2.0-ASR-Streaming (0,64 B), el modelo Edge Streaming es unas 18-19 veces más pequeño y obtiene peor CER en gigaspeech2-typhoon (7,64 frente a 6,63 y 6,78) y en LOTUSDIS (30,42 frente a 29,50 y 21,58), pero mejora a ambos en TVSpeech (8,72 frente a 9,88 y 9,75) en el modo de 0,96 s. Su ventaja principal es el coste de despliegue, no la precisión bruta.

## Limitaciones y advertencias

- Solo soporta tailandés; no hay capacidades multilingües.
- El CER en LOTUSDIS (30,42 en modo 0,96 s) es notablemente alto, lo que sugiere degradación en audio de campo lejano o con ruido; conviene validar en el dominio de destino.
- El modo streaming no revisa el texto ya emitido; el keyword boosting se aplica al cerrar la locución o segmento endpointado, no de forma retroactiva.
- El verificador de keyword boosting se ajustó en un benchmark interno bancario y no en `thai-contextasr-bench`, por lo que el rendimiento puede variar en otros dominios.
- Licencia CC-BY-SA-4.0 con términos adicionales (OpenTyphoon Terms and Conditions): el uso comercial está sujeto a esas condiciones y a la obligación de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación y errores de transcripción en nombres propios, préstamos y números, mitigado parcialmente por el boosting pero no eliminado.
- No se publican datos de cuantización ni de VRAM por configuración, lo que dificulta planificar despliegues en hardware concreto sin pruebas propias.
- Modelo creado y actualizado en noviembre-diciembre de 2026; el ecosistema de herramientas (NeMo, motor Rust) puede estar en evolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-asr-edge-streaming
- Modelo offline: https://huggingface.co/typhoon-ai/typhoon-asr-edge
- Paper: https://arxiv.org/abs/2611.39339
- Keyword Boosting y evaluación: https://github.com/warit-s/typhoon-asr-edge
- Motor de inferencia en Rust: https://github.com/pongib/typhoon-asr-inference
- Web oficial: https://opentyphoon.ai
- Términos y condiciones: https://opentyphoon.ai/tac
- Demo: https://huggingface.co/spaces/Warit/typhoon-asr-edge-demo
