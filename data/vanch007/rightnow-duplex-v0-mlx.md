# vanch007/RightNow-Duplex-v0-MLX

## Resumen

RightNow-Duplex-v0-MLX es un port nativo a MLX de `RightNowAI/duplex-v0`, un componente de control de turnos y deteccion de interrupciones full-duplex para agentes de voz. El modelo combina un codificador de audio causal en streaming (38,78 M de parametros) con un controlador de interrupciones y backchannels (88,99 M de parametros), sumando unos 127,77 M de parametros y 489,69 MiB de pesos. Su proposito es decidir, en tiempo real y con latencia de 80 ms, cuando el agente debe escuchar, interrumpir o emitir senales de acompanamiento durante una conversacion hablada.

La relevancia de esta release es de ingenieria: elimina por completo las dependencias de PyTorch, torchaudio, scipy y CUDA, ejecutandose de forma nativa sobre GPU Metal de Apple Silicon. Incluye una correccion de precision de RoPE en `float64` que evita la deriva de `1,15e-02` a `pos=50000` del `mx.fast.rope` estandar, y un servidor WebSocket de tiempo real en el puerto 8791. No es un modelo de generacion de voz completo: solo aporta el encoder de audio y el controlador de turnos, y requiere un backbone de sintesis aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio causal en streaming + controlador full-duplex (transformer con RoPE) |
| Parametros totales | 127.767.828 (38.775.056 encoder + 88.992.772 controller) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por tramas de 80 ms; ventana `w` configurable, probada hasta 375 tramas) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa MLX; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX nativo (tensores MLX; repo de 0,5 GB; `encoder.json` y `controller.json` de referencia) |

## Arquitectura y entrenamiento

El modelo se compone de dos modulos encadenados. El primero es un encoder de audio causal en streaming de 38.775.056 parametros (147,93 MiB) que procesa audio a 16 kHz en tramas de 80 ms (25 Hz). El segundo es un controlador full-duplex de 88.992.772 parametros (339,49 MiB) que consume las representaciones del encoder y produce logits sobre clases de comportamiento conversacional (escucha, interrupcion, backchannel). La model card menciona un test con "4 classes" en el stream de overlap real, aunque no detalla la lista completa de clases.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplico RLHF o DPO. La innovacion tecnica destacable de este port es la precision numerica: el `RotaryCache` precalcula angulos en `np.float64` y los pasa a `mx.fast.scaled_dot_product_attention` compilado en Metal, logrando una diferencia maxima absoluta inferior a `1e-06` frente al RoPE en `float64` de PyTorch a `pos=50000` (unos 33 minutos a 25 Hz). Ademas, corrige el crash de `duplex/streaming.py:_rope` en Apple MPS (`TypeError: Cannot convert a MPS Tensor to float64 dtype`). La paridad verificada con los checkpoints originales es exacta: 100 % de acuerdo de argmax en los cinco streams de prueba (46, 46, 129, 129 y 400 tramas).

## Capacidades

- Deteccion de turnos de palabra (turn-taking) en tiempo real con tramas de 80 ms.
- Deteccion de interrupciones (barge-in) del usuario sobre la voz del agente.
- Generacion de backchannels (senales de acompanamiento como "ajá", "mmm") en conversacion.
- Procesamiento de audio causal en streaming, apto para pipelines de voz en vivo.
- Controlador full-duplex con logits y probabilidades por clase, con argmax determinista.
- Integracion con backends de sintesis mediante adaptadores: `MockEchoBackend`, `OMLXHTTPBackend` y `StepAudioBackend`.
- Servidor WebSocket en tiempo real en el puerto 8791.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues (solo ingles).

## Casos de uso

- Agentes de voz full-duplex en local: el controlador decide en 80 ms si el usuario ha terminado de hablar o si ha interrumpido, lo que permite construir un asistente conversacional que no habla por encima del usuario.
- Atencion al cliente automatizada: combinado con un backbone de sintesis (por ejemplo `stepfun-ai/Step-Audio-2-mini`), gestiona conversaciones multi-turno con deteccion de barge-in, evitando que el bot ignore interrupciones del cliente.
- Telefonia y call centers: el encoder causal en streaming procesa audio a 16 kHz con 6,958 ms de media por trama de 80 ms en M3 Max, lo que deja margen para el resto del pipeline en entornos de baja latencia.
- Asistentes de voz en macOS/iOS: al ejecutarse en MLX sobre Metal sin dependencias de CUDA ni PyTorch, se integra en aplicaciones nativas de Apple Silicon con 581 MiB de `ru_maxrss`.
- Transcripcion asistida con backchannels: el controlador puede emitir senales de acompanamiento durante dictados o reuniones largas, mejorando la percepcion de escucha activa.
- Evaluacion y benchmarking de sistemas de voz: el servidor WebSocket con `--backend mock` permite probar el comportamiento de turnos sin un modelo de sintesis real, util en CI y pruebas de regresion.
- Portabilidad de pipelines PyTorch a Apple Silicon: el repositorio sirve como referencia para migrar modelos de audio con RoPE a MLX manteniendo paridad numerica.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), pero si benchmarks de rendimiento de inferencia en Apple M3 Max con 30 tramas de warmup y 400 tramas estables de 80 ms:

| Motor | Carga (ms) | Media estable (ms / 80 ms) | p99 estable (ms) | RTF estable | Concurrencia 1 hilo | `ru_maxrss` (MiB) | `phys_footprint` (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch CPU (sin modificar) | 864,05 | 20,172 | 22,182 | 0,252x | 3,97 | 1052,02 | 850,17 |
| PyTorch MPS (parche RoPE) | 1041,20 | 17,241 | 29,151 | 0,216x | 4,64 | 1031,19 | 1394,24 |
| MLX puro (sin compilar) | 27,10 | 7,832 | 10,673 | 0,098x | 10,21 | 577,53 | 841,61 |
| MLX puro (`mx.compile`) | 29,93 | 6,958 | 9,104 | 0,087x | 11,50 | 581,17 | 844,99 |

Conclusiones declaradas por el autor: 2,90x mas rapido que PyTorch CPU y 2,48x que PyTorch MPS parcheado; carga en frio 29x-35x mas rapida; 44,8 % menos `ru_maxrss` que PyTorch CPU y 39,4 % menos `phys_footprint` que PyTorch MPS.

Tabla de paridad numerica frente al checkpoint original:

| Stream de prueba | Tramas | `max_abs_diff` encoder | `max_abs_diff` logits | `max_abs_diff` probs | Acuerdo argmax |
|---|---:|---:|---:|---:|---:|
| `prompt_af_heart_short.wav` (solo) | 46 | 1,29e-05 | 1,81e-05 | 1,49e-07 | 46/46 (100 %) |
| `prompt_af_heart_short.wav` (overlap) | 46 | 4,82e-05 | 3,34e-05 | 6,11e-06 | 46/46 (100 %) |
| `prompt_af_heart.wav` (solo, `w=250`) | 129 | 1,94e-05 | 2,10e-05 | 1,49e-07 | 129/129 (100 %) |
| `prompt_af_heart.wav` (overlap real, 4 clases) | 129 | 1,34e-04 | 2,19e-05 | 1,91e-06 | 129/129 (100 %) |
| Stream sintetico de 32 s (`w=375`) | 400 | 7,39e-05 | 7,68e-05 | 1,70e-05 | 400/400 (100 %) |

## Requisitos de hardware

- VRAM/unified memory: 489,69 MiB de pesos (147,93 MiB encoder + 339,49 MiB controller); `ru_maxrss` medido de 577,53-581,17 MiB y `phys_footprint` de 841,61-844,99 MiB en M3 Max.
- GPU recomendadas: cualquier Apple Silicon con Metal (M1, M2, M3, M4); no hay soporte CUDA ni ROCm en esta release.
- Cabe en consumer GPU: si, en todos los Mac con Apple Silicon; no aplica a GPU NVIDIA o AMD.
- Opciones de despliegue: MLX puro (libreria `mlx`), CLI `mlx-duplex` y servidor WebSocket `mlx-duplex-server` en el puerto 8791; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,958 ms de media por trama de 80 ms con `mx.compile` (RTF 0,087x), p99 de 9,104 ms y concurrencia de 11,50 en un hilo; carga en frio de 29,93 ms.
- Dependencias: Python 3.12, `uv` para el entorno virtual; cero dependencias de PyTorch, torchaudio, scipy o CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RightNow-Duplex-v0-MLX | 127,77 M (encoder + controller) | Streaming 80 ms, ventana `w` configurable | 6,958 ms/trama en M3 Max (RTF 0,087x) | Apache-2.0 | MLX, Apple Silicon |
| RightNowAI/duplex-v0 (origen PyTorch) | 127,77 M | Igual | 20,172 ms/trama CPU, 17,241 ms/trama MPS | Apache-2.0 | PyTorch, CPU/MPS |
| stepfun-ai/Step-Audio-2-mini (`token2wav/`) | no disponible | no disponible | no disponible | no disponible | Backbone de sintesis complementario (1,15 GiB) |
| stepfun-ai/Step-Audio-R1.1 | no disponible | no disponible | no disponible | no disponible | Backbone de sintesis complementario (62,39 GiB) |

La comparativa directa solo es posible frente al modelo origen, del que este port es una reimplementacion con paridad numerica y mejoras de rendimiento en Apple Silicon. Los modelos de Step Audio son backbones de sintesis complementarios, no alternativas equivalentes al controlador de turnos.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- No es un modelo de generacion de voz: requiere un backbone de sintesis externo (`Step-Audio-R1.1` o `Step-Audio-2-mini`); sin el, solo produce decisiones de turno.
- Dependencia exclusiva de Apple Silicon: no hay soporte para CUDA, ROCm ni CPU x86 en esta release.
- Sin datos de entrenamiento publicados: no se conoce la composicion del dataset, el numero de tokens ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en la deteccion de interrupciones y backchannels, especialmente en audio ruidoso o con solapamiento de voces.
- Ventana de contexto de streaming limitada: las pruebas cubren hasta 375 tramas (32 s); el comportamiento en sesiones muy largas depende de la correccion de RoPE en `float64`, pero no hay validacion publicada mas alla de `pos=50000`.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base y los backbones complementarios tienen sus propias condiciones que deben verificarse.
- Repositorio con 71 descargas y 0 likes: ecosistema y soporte comunitario muy limitados; el mantenimiento depende de un unico autor.
- El servidor WebSocket expone adaptadores `MockEchoBackend`, `OMLXHTTPBackend` y `StepAudioBackend`; el backend `mock` no produce audio real y solo sirve para pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/RightNow-Duplex-v0-MLX
- Modelo base: https://huggingface.co/RightNowAI/duplex-v0
- GitHub (inferencia MLX, runtime de streaming 80 ms y servidor WebSocket): https://github.com/vanch007/mlx-rightnow-duplex
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
- Backbone complementario Step-Audio-R1.1: https://huggingface.co/stepfun-ai/Step-Audio-R1.1
- Backbone complementario Step-Audio-2-mini: https://huggingface.co/stepfun-ai/Step-Audio-2-mini
