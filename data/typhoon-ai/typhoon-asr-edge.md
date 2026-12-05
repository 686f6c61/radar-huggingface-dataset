# typhoon-ai/typhoon-asr-edge

## Resumen

Typhoon ASR Edge es un modelo de reconocimiento automático del habla (ASR) en tailandés desarrollado por Typhoon AI (OpenTyphoon), diseñado específicamente para despliegue en CPU y dispositivos edge. Con solo 33,1 millones de parámetros, emplea un encoder FastConformer de 16 capas con una cabeza híbrida TDT (token-and-duration transducer) y una cabeza CTC auxiliar, y fue entrenado desde cero sobre 4.219 horas de audio en tailandés con licencias abiertas.

Su rasgo diferencial es el mecanismo Typhoon Keyword Boosting: aprovechando la cabeza CTC, el modelo acepta en tiempo de decodificación una lista de palabras clave que eleva el recall de entidades en el benchmark `thai-contextasr-bench` del 32,7% al 87,8% sin reentrenamiento. Esto lo hace especialmente útil para dominios con vocabulario específico (nombres propios, topónimos, terminología de dominio) en entornos con recursos limitados.

El modelo es relevante ahora porque demuestra que un ASR de 33M de parámetros puede competir en CER con sistemas mucho mayores en tailandés limpio, y porque su motor de inferencia en Rust ofrece latencia de milisegundos en CPU, abriendo el despliegue de ASR tailandés en servidores modestos y dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (16 capas, d=256, 4 cabezas de atención, subsampling 8x) con cabeza híbrida TDT + CTC auxiliar |
| Parametros totales | 33,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; procesa utterances completas, una trama por 80 ms) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Checkpoint NeMo (`.nemo`) |

## Arquitectura y entrenamiento

El modelo es un `EncDecHybridRNNTCTCBPEModel` de NeMo: un encoder FastConformer de 16 capas con dimensión 256 y 4 cabezas de atención, con subsampling de factor 8 (una trama cada 80 ms). Sobre el encoder operan dos cabezas: un transductor TDT con duraciones 0–4 y una cabeza CTC auxiliar con peso de pérdida 0,3. El tokenizador es SentencePiece BPE de 2.048 piezas, que cubre el conjunto completo de caracteres tailandeses, a–z, A–Z y 0–9. La elección de BPE de ~3 caracteres por pieza permite que la cabeza CTC emita a tramas de 80 ms sin necesidad de una tasa de trama más fina, manteniendo la eficiencia del subsampling 8x.

El entrenamiento se realizó desde cero sobre 4.219 horas de habla tailandesa de fuentes públicas con licencia permisiva o share-alike. El corpus se reetiquetó por consenso de profesores (Typhoon Whisper Large V3, Typhoon Whisper Turbo y Qwen3-ASR-1.7B) bajo la guía de transcripción de Typhoon ASR Real-time; las utterances con desacuerdo entre profesores (24,5% de las horas fuente) se descartaron. La entrada es audio mono a 16 kHz con log-mel de 80 bins, ventana de 25 ms y hop de 10 ms. El modelo escribe los números como palabras tailandesas, igual que sus etiquetas de entrenamiento.

## Capacidades

- Reconocimiento de voz en tailandés con salida de texto y puntuación implícita en el tokenizador.
- Decodificación greedy TDT y decodificación CTC.
- Keyword boosting: acepta una lista de palabras clave en tiempo de decodificación y eleva el recall de entidades sin reentrenamiento.
- Transliteración de palabras clave en alfabeto latino a tailandés mediante `translit_nn.pt`.
- Verificación de candidatos con un clasificador gradient-boosted de 55 características (`verifier_v5.json`).
- Inferencia en CPU y dispositivos edge con el motor Rust (HTTP compatible con OpenAI y streaming por WebSocket).
- No soporta tool calling, agentes ni visión; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en tailandés en portátiles sin GPU: el modelo corre en CPU con 0,4 GB de memoria residente y 15,8 ms por utterance de 3,7 s en un solo hilo.
- Subtitulado y transcripción de contenido audiovisual tailandés en servidores modestos: el motor Rust procesa 17.019 peticiones por minuto con 8 workers, adecuado para pipelines de transcripción por lotes.
- Asistentes de voz embebidos en dispositivos edge: los 33M de parámetros y la inferencia en CPU permiten desplegar ASR tailandés en hardware de bajo consumo.
- Reconocimiento de entidades de dominio (nombres de personas, topónimos, terminología bancaria) mediante keyword boosting, que sube el recall del 32,7% al 87,8% con una lista de palabras clave.
- Atención al cliente automatizada en tailandés: la combinación de transcripción rápida y boosting de vocabulario específico del negocio mejora la precisión sobre nombres de productos y marcas.
- Transcripción en streaming con el modelo companion `typhoon-asr-edge-streaming` para aplicaciones de dictado o voz en tiempo real.
- Procesamiento de audio de call centers y encuestas: el bajo coste computacional permite escalar horizontalmente en CPU sin GPUs.

## Benchmarks y rendimiento

CER macro normalizado en % (espacios eliminados; dígitos frente a palabras numéricas tailandesas, grafías de préstamos y partículas coloquiales unificadas; CER por utterance limitado al 100%). LOTUSDIS es la media de los tres micrófonos cercanos.

| Modelo | Params | gigaspeech2-typhoon | TVSpeech | LOTUSDIS (micrófonos cercanos) |
|---|---|---|---|---|
| Gemini 3.5 Transcribe | – | 4,95 | 5,06 | 23,24 |
| Typhoon Whisper Large V3 | 1,55B | 4,51 | 4,74 | 26,41 |
| Qwen3-ASR-1.7B | 1,7B | 5,35 | 7,70 | 24,09 |
| Typhoon ASR Real-time | 115M | 5,50 | 7,23 | 29,32 |
| Typhoon ASR Edge | 33M | 6,63 | 7,38 | 31,58 |
| Typhoon ASR Edge Streaming (contexto completo) | 33M | 6,44 | 7,51 | 29,31 |

Keyword boosting en `wayu-ai/thai-contextasr-bench` (2.062 utterances; bias@50 = entidades habladas más 50 distractores no hablados):

| Sistema | none: CER / recall | bias@50: CER / recall / P(FA) | bias@500: recall / P(FA) |
|---|---|---|---|
| Typhoon ASR Edge | 6,65 / 32,7 | – | – |
| Typhoon ASR Edge + Keyword Boosting | – | 4,85 / 87,8 / 0,03 | 80,2 / 0,01 |
| Qwen3-ASR-1.7B, lista en el prompt | 5,89 / 39,1 | 6,18 / 52,3 / 0,43 | 41,1 / 0,01 |
| Nemotron-3.5-Transcribe, lista en el prompt | 12,75 / 43,6 | 5,86 / 75,4 / 0,15 | 37,0 / 19,4 |
| Azure AI Speech + phrase list | 5,02 / 45,3 | 4,65 / 56,4 / 0,01 | 55,4 / 0,01 |
| Gemini 3.5 Transcribe + vocabulario | 3,57 / 65,7 | 2,76 / 90,6 / 0,01 | 82,1 / 0,01 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; inferencia en CPU con 0,4 GB de memoria residente.
- GPUs recomendadas: no necesarias; opcionalmente cualquier GPU para servir con NeMo.
- Cabe en cualquier CPU consumer; el motor Rust reporta 6,5 ms por utterance de 3,7 s en 8 hilos de una VM Sapphire Rapids de 4 núcleos y 15,8 ms en un solo hilo.
- Throughput: 17.019 peticiones por minuto con 8 workers en el motor Rust.
- Opciones de despliegue: NeMo (Python) para transcripción por lotes; motor Rust `typhoon-asr-inference` para HTTP compatible con OpenAI y streaming WebSocket; pipeline de keyword boosting en Python.
- No se documentan requisitos para vLLM, llama.cpp u Ollama (no aplican a este formato).

## Comparativa con modelos similares

| Modelo | Params | Idiomas | CER gigaspeech2-typhoon | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon ASR Edge | 33M | th | 6,63 | CC-BY-SA-4.0 | Hugging Face |
| Typhoon ASR Real-time | 115M | th | 5,50 | No disponible | Hugging Face |
| Qwen3-ASR-1.7B | 1,7B | multilingüe | 5,35 | No disponible | Hugging Face |
| Typhoon Whisper Large V3 | 1,55B | multilingüe | 4,51 | No disponible | Hugging Face |

Frente a modelos 5x–50x mayores, Typhoon ASR Edge sacrifica entre 1 y 2 puntos de CER en audio limpio a cambio de un coste computacional muy inferior y despliegue en CPU. Con keyword boosting, supera en recall de entidades a Qwen3-ASR-1.7B y Nemotron-3.5-Transcribe con listas en el prompt, y se acerca a Azure AI Speech con phrase list.

## Limitaciones y advertencias

- Solo reconoce tailandés; no soporta otros idiomas.
- En audio con ruido o micrófonos lejanos (LOTUSDIS) el CER sube a 31,58%, por encima de modelos mucho mayores.
- El verificador de keyword boosting está ajustado sobre un benchmark interno de dominio bancario; su comportamiento en otros dominios puede degradarse.
- El modelo escribe los números como palabras tailandesas, lo que puede requerir postprocesado para aplicaciones que esperen dígitos.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribución; revisar implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinación en transcripciones de audio ambiguo o de baja calidad, inherente a los modelos ASR.
- No dispone de tool calling ni capacidades multimodales.
- No se han publicado datos de cuantización; el despliegue se limita al checkpoint NeMo y al motor Rust.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-asr-edge
- Modelo streaming: https://huggingface.co/typhoon-ai/typhoon-asr-edge-streaming
- Paper: https://arxiv.org/abs/2611.39339
- Repositorio de keyword boosting y evaluación: https://github.com/warit-s/typhoon-asr-edge
- Motor de inferencia en Rust: https://github.com/pongib/typhoon-asr-inference
- Demo: https://huggingface.co/spaces/Warit/typhoon-asr-edge-demo
- Sitio web: https://opentyphoon.ai
