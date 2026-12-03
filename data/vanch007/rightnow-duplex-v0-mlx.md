# vanch007/RightNow-Duplex-v0-MLX

## Resumen

RightNow-Duplex-v0-MLX es una implementación nativa en MLX del modelo `RightNowAI/duplex-v0`, un sistema de audio a audio diseñado para gestionar el turno de palabra (turn-taking) en conversaciones habladas: detecta interrupciones del usuario y emite señales de retroalimentación (backchannel) en tiempo real. El autor de esta conversión es vanch007, que la publica bajo licencia Apache-2.0 y la orienta exclusivamente a Apple Silicon, eliminando cualquier dependencia de PyTorch, torchaudio, scipy o CUDA.

El modelo no genera respuestas de voz por sí mismo: se compone de dos módulos, un codificador de audio causal en streaming (38,78 M de parámetros, 147,93 MiB) y un controlador de full-duplex (88,99 M de parámetros, 339,49 MiB), con un total de 489,69 MiB. Su función es decidir, frame a frame, si el asistente debe escuchar, responder, interrumpir o emitir un backchannel, lo que lo convierte en una pieza de infraestructura para agentes de voz más que en un modelo generativo completo.

La relevancia de esta versión concreta es de ingeniería: corrige el desajuste numérico de RoPE en sesiones largas precalculando los ángulos en `float64`, evita el fallo del backend MPS de PyTorch y consigue un rendimiento en streaming de 80 ms por frame con un factor de tiempo real (RTF) de 0,087x sobre un Apple M3 Max, unas 2,9 veces más rápido que la versión PyTorch en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de audio causal en streaming + controlador full-duplex (transformer con RoPE) |
| Parámetros totales | 127,77 M (38.775.056 del codificador + 88.992.772 del controlador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (streaming continuo; RoPE validado hasta pos=50000, ~33 minutos a 25 Hz) |
| Tipos de cuantización | No disponible (pesos preservados sin pérdida en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors gestionados por MLX (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura se divide en dos componentes acoplados. El codificador de audio es causal y procesa el flujo de entrada en ventanas solapadas con un paso de 80 ms, generando representaciones frame a frame sin acceso al futuro (condición necesaria para streaming de baja latencia). El controlador full-duplex consume esas representaciones y produce logits sobre un conjunto reducido de clases de comportamiento conversacional (turno propio, solapamiento, backchannel, etc.), tal como reflejan los tests de paridad con 4 clases en solapamiento real.

La conversión a MLX es numéricamente fiel: los 152 tensores del codificador y los 152 del controlador se preservan sin pérdida y se verifican contra `encoder.json` y `controller.json`. La innovación técnica destacable es el `RotaryCache` en `float64`: `mx.fast.rope` usa ángulos en `float32` y deriva 1,15e-02 en pos=50000, mientras que esta implementación precalcula los ángulos en `np.float64` y los pasa al kernel compilado de Metal SDPA, igualando a PyTorch `float64` con un error inferior a 1e-06 en pos=50000. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Detección de turno de palabra en tiempo real sobre audio de 16 kHz, con procesamiento en frames de 80 ms.
- Detección de interrupciones (barge-in) del usuario durante la respuesta del asistente.
- Emisión de backchannels (señales de escucha activa) en conversaciones solapadas.
- Codificación de audio causal en streaming, apta para pipelines de baja latencia.
- Servidor WebSocket en el puerto 8791 con backend de respuesta intercambiable (`MockEchoBackend`, `OMLXHTTPBackend`, `StepAudioBackend`).
- Ejecución nativa en GPU Metal sin dependencias de PyTorch, torchaudio, scipy ni CUDA.
- Compatibilidad numérica con la implementación PyTorch de referencia (concordancia de argmax del 100% en los flujos de prueba).
- No incluye generación de voz: requiere un modelo de respuesta companion separado (Step-Audio-R1.1 o Step-Audio-2-mini).

## Casos de uso

- Agentes de voz en tiempo real: el controlador decide cuándo el asistente debe callar o responder, integrándose con un backend TTS/LLM mediante el servidor WebSocket del puerto 8791 para construir un agente conversacional completo de baja latencia.
- Atención al cliente telefónica: la detección de interrupciones permite que el usuario corte al bot sin esperar a que termine la frase, mejorando la naturalidad en llamadas multi-turno.
- Asistentes locales en Mac: al ejecutarse íntegramente en MLX sobre Apple Silicon, permite desplegar un detector de turno en un MacBook o Mac Studio sin GPU dedicada ni CUDA, con un consumo de memoria de unos 580 MiB.
- Investigación en interacción conversacional: el modelo sirve como componente etiquetador de solapamientos y backchannels para anotar corpus de diálogo o evaluar sistemas de voz.
- Reuniones y transcripción con diarización de turnos: el controlador puede marcar en un flujo de audio continuo los momentos de cambio de hablante y solapamiento para segmentar la transcripción.
- Pruebas de integración de pipelines de voz: el `MockEchoBackend` permite validar la lógica de turn-taking y el servidor WebSocket en CI sin depender de un modelo de síntesis pesado.
- Sistemas de accesibilidad: detección de pausas e interrupciones para interfaces de voz que deben reaccionar con rapidez a comandos del usuario.

## Benchmarks y rendimiento

Paridad numérica frente a la implementación PyTorch de referencia (extracto de la model card):

| Flujo de prueba | Frames | Codificador `max_abs_diff` | Logits controlador `max_abs_diff` | Probs `max_abs_diff` | Concordancia argmax |
|---|---:|---:|---:|---:|---:|
| `prompt_af_heart_short.wav` (solo) | 46 | 1,29e-05 | 1,81e-05 | 1,49e-07 | 46/46 (100%) |
| `prompt_af_heart_short.wav` (solapamiento) | 46 | 4,82e-05 | 3,34e-05 | 6,11e-06 | 46/46 (100%) |
| `prompt_af_heart.wav` (solo, w=250) | 129 | 1,94e-05 | 2,10e-05 | 1,49e-07 | 129/129 (100%) |
| `prompt_af_heart.wav` (solapamiento real, 4 clases) | 129 | 1,34e-04 | 2,19e-05 | 1,91e-06 | 129/129 (100%) |
| Stream sintético de 32 s (w=375) | 400 | 7,39e-05 | 7,68e-05 | 1,70e-05 | 400/400 (100%) |

Rendimiento en Apple M3 Max (30 frames de calentamiento + 400 frames estables de 80 ms):

| Motor | Carga (ms) | Media estable (ms / 80 ms) | p99 estable (ms) | RTF estable | Concurrencia 1 hilo | `ru_maxrss` (MiB) | `phys_footprint` (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PyTorch CPU (sin modificar) | 864,05 | 20,172 | 22,182 | 0,252x | 3,97 | 1052,02 | 850,17 |
| PyTorch MPS (con parche RoPE) | 1041,20 | 17,241 | 29,151 | 0,216x | 4,64 | 1031,19 | 1394,24 |
| MLX puro (sin compilar) | 27,10 | 7,832 | 10,673 | 0,098x | 10,21 | 577,53 | 841,61 |
| MLX puro (`mx.compile`) | 29,93 | 6,958 | 9,104 | 0,087x | 11,50 | 581,17 | 844,99 |

La versión MLX compilada es 2,90x más rápida que PyTorch CPU y 2,48x más rápida que PyTorch MPS con parche, con una carga en frío entre 29 y 35 veces más rápida y un 44,8% menos de `ru_maxrss` frente a PyTorch CPU. No se han publicado resultados de benchmarks de calidad conversacional (tasa de acierto de turno, falsos positivos de interrupción) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 580 MiB de `ru_maxrss` en ejecución con MLX, y 489,69 MiB de pesos en disco.
- GPU recomendadas: Apple Silicon con Metal (validado en M3 Max); no requiere GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con Apple Silicon (M1 o superior) con memoria unificada suficiente; no aplica a GPU de consumo NVIDIA por tratarse de una build MLX.
- Opciones de despliegue: CLI `mlx-duplex` para inferencia sobre WAV, servidor WebSocket `mlx-duplex-server` en el puerto 8791, y backend de respuesta pluggable. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,958 ms de media por frame de 80 ms (RTF 0,087x) con `mx.compile`, p99 de 9,104 ms y concurrencia de 11,50 en un solo hilo.
- Dependencias: Python 3.12 con `uv`; sin PyTorch, torchaudio, scipy ni runtime CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RightNow-Duplex-v0-MLX | 127,77 M | Streaming continuo | Control de turno full-duplex en Apple Silicon | Apache-2.0 | Hugging Face + GitHub |
| RightNowAI/duplex-v0 (PyTorch) | 127,77 M | Streaming continuo | Control de turno full-duplex | Apache-2.0 | Hugging Face |
| stepfun-ai/Step-Audio-R1.1 | No disponible (62,39 GiB en disco) | No disponible | Modelo de respuesta de voz companion | No disponible | Hugging Face |
| stepfun-ai/Step-Audio-2-mini (`token2wav/`) | No disponible (1,15 GiB en disco) | No disponible | Sintetizador de voz companion | No disponible | Hugging Face |

La comparación relevante es frente al original PyTorch: misma arquitectura y pesos, pero la build MLX elimina dependencias y mejora latencia y memoria en Apple Silicon. Los modelos Step-Audio son complementarios, no alternativas directas, ya que cubren la generación de respuesta que este modelo no incluye.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No genera voz ni texto de respuesta: es un controlador de turno que necesita un modelo companion para completar el pipeline.
- No se documentan sesgos del dataset de entrenamiento ni evaluación de robustez ante acentos, ruido o dominios distintos al de validación.
- Riesgo de falsos positivos o negativos en la detección de interrupciones en entornos ruidosos; no hay métricas de calidad publicadas para cuantificarlo.
- La precisión de RoPE se degrada más allá de pos=50000 (~33 minutos a 25 Hz) en la implementación estándar; esta build lo corrige, pero no se documenta el comportamiento más allá de ese punto.
- Dependencia exclusiva de Apple Silicon y Metal: no es desplegable en servidores con GPU NVIDIA ni en CPU convencional.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los modelos companion (Step-Audio) antes de un uso comercial conjunto.
- Repositorio con 45 descargas y 0 likes: ecosistema pequeño, sin garantías de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/RightNow-Duplex-v0-MLX
- Modelo base original: https://huggingface.co/RightNowAI/duplex-v0
- Repositorio GitHub (inferencia MLX, runtime de streaming de 80 ms y servidor WebSocket): https://github.com/vanch007/mlx-rightnow-duplex
- Modelo companion Step-Audio-R1.1: https://huggingface.co/stepfun-ai/Step-Audio-R1.1
- Modelo companion Step-Audio-2-mini: https://huggingface.co/stepfun-ai/Step-Audio-2-mini
