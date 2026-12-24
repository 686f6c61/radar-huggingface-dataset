# Olaotse07/inworld-voice-isolator-realtime-onnx

## Resumen

`inworld-voice-isolator-realtime-onnx` es una exportación no oficial a ONNX del modelo `inworld/voice-isolator` de Inworld AI, publicada por el usuario Olaotse07. El modelo original es un aislador de voz en tiempo real que opera a 48 kHz, con 58,18 millones de parámetros y un backbone híbrido que combina 4 bloques Transformer con 3 bloques Dual-Path Mamba. Su función es la mejora de voz (speech enhancement) y la supresión de ruido en streaming causal, con look-ahead seleccionable en tiempo de ejecución entre 0, 20 y 40 ms.

La aportación de esta publicación no es el modelo en sí, sino su compilación en un único grafo ONNX de opset 17 sin operadores `Loop`, junto con un runtime de streaming en Python que no requiere PyTorch (solo `onnxruntime`, `numpy` y `soundfile`). Se ofrecen tres variantes cuantizadas: FP32 (269,20 MB), FP16W recomendada (135,25 MB) e INT8 (69,84 MB). Es relevante para despliegues en producción de aisladores de voz en CPU, GPU, CoreML, DirectML, Rust, Node.js o C++, donde evitar la dependencia de PyTorch simplifica el empaquetado y reduce el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 4 bloques Transformer (RoPE, KV cache con ventana deslizante y self-attention exclusiva) y 3 bloques Dual-Path Mamba (SSM temporal causal + SSM bidireccional en frecuencia de 46 bandas) |
| Parametros totales | 58,18 M (upstream `denoiser_realtime.safetensors`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de KV cache de 1200 frames (12 s a 48 kHz) |
| Tipos de cuantizacion | FP32, FP16W (pesos en FP16, operaciones en FP32) e INT8 |
| Idiomas soportados | no disponible (el modelo opera sobre señal de audio, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), con estados de streaming como tensores float32 explícitos; también `safetensors` en el repositorio upstream |

## Arquitectura y entrenamiento

El backbone del modelo combina dos familias de bloques. Cuatro bloques Transformer emplean RoPE, una KV cache con ventana deslizante de 1200 frames (12 s a 48 kHz) y self-attention exclusiva. Tres bloques Dual-Path Mamba integran un SSM temporal causal y un SSM bidireccional sobre 46 bandas de frecuencia, lo que permite modelar tanto la evolución temporal como las correlaciones espectrales de la señal. La exportación ONNX compila el escaneo temporal de Mamba (4 frames) y el escaneo de frecuencias (46 bandas) como grafos desplegados en la dimensión 0, sin `onnx::Loop`, residiendo en caché L2 y eliminando la sobrecarga de despacho de subgrafos de ONNX Runtime.

El modelo trabaja sobre espectros STFT con `n_fft = 2048`, `hop = 480` y ventana Hann; cada invocación del grafo procesa 4 frames (40 ms a 48 kHz) y produce un delta de máscara compleja más un residual acotado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El modelo base es `inworld/voice-isolator`, de Inworld AI, y los archivos `LICENSE` y `NOTICE` del upstream se preservan en el repositorio.

## Capacidades

- Aislamiento de voz y supresión de ruido en streaming causal a 48 kHz.
- Look-ahead seleccionable en tiempo de ejecución mediante un entero escalar (`lookahead_index`): 0 ms, 20 ms o 40 ms, sin recargar el modelo.
- Procesamiento por bloques de 40 ms (1920 muestras) con invarianza exacta al tamaño de chunk (verificado entre 40 ms y 200 ms, `max_abs_diff < 1e-5`).
- Gestión explícita de estados de streaming: KV caches de atención, estados de convolución causal por profundidad y estados ocultos de Mamba.
- Ejecución en CPU (`CPUExecutionProvider`), CUDA, CoreML, DirectML, Rust `ort`, Node.js `onnxruntime-node` y C++.
- Runtime Python sin PyTorch (`onnxruntime`, `numpy`, `soundfile`).
- Procesado tanto en streaming chunk a chunk como de clip completo.
- No se documentan capacidades de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Atención al cliente en telefonía y VoIP: el modelo suprime ruido de fondo en la voz del usuario con 40 ms de look-ahead y ventana de estado de 12 s, lo que mantiene la inteligibilidad en llamadas largas sin acumular latencia.
- Preprocesado para ASR en producción: integrar el grafo ONNX antes de un pipeline de reconocimiento de habla reduce el ruido y mejora la tasa de acierto, y la exportación sin PyTorch permite desplegar solo con `onnxruntime` en el contenedor del servicio.
- Reuniones y videoconferencia en tiempo real: el modelo procesa bloques de 40 ms y admite look-ahead de 0 ms para aplicaciones donde la latencia es crítica, integrándose en runtimes tipo LiveKit o Pipecat.
- Edición y postproducción de audio: la variante FP16W (135,25 MB) ofrece calidad casi sin pérdidas (diferencia máxima absoluta de 3,93e-05 frente al golden upstream, SI-SDR de 81,61 dB) para limpiar grabaciones de 48 kHz en servidor.
- Distribución en dispositivos con recursos limitados: la variante INT8 (69,84 MB) reduce el peso 3,85x respecto al checkpoint y mantiene un SI-SDR de 24,52 dB, adecuada para edge o aplicaciones móviles con restricciones de almacenamiento y ancho de banda.
- Automatización de podcasting y grabación doméstica: el runtime CLI (`voice_isolator_onnx.py`) permite limpiar ficheros WAV de 48 kHz en lote sin dependencias de GPU ni de PyTorch.
- Integración en pipelines nativos (Rust, Node.js, C++): el contrato de grafo expone estados de streaming como tensores float32 estándar, lo que facilita el consumo desde servicios no Python.

## Benchmarks y rendimiento

La model card proporciona métricas de paridad frente al checkpoint Python de oro (`tests/fixtures/realtime_stream_3s`, look-ahead 20 ms, tolerancia upstream 1,00e-04) y frente a audio real (`demo/examples/sample_14.wav`, 10,77 s):

| Variante | Fichero | Tamano en disco | Compresion | Max Abs Diff vs. golden | SI-SDR vs. golden | Similitud coseno |
|---|---|---:|---:|---:|---:|---:|
| Upstream PyTorch (ref) | `denoiser_realtime.safetensors` | 232,8 MB | 1,00x | 8,94e-08 | 137,12 dB | 1,000000 |
| ONNX FP32 | `onnx/voice_isolator_realtime_fp32.onnx` | 269,20 MB | 0,86x | 1,79e-07 | 132,74 dB | 1,000000 |
| ONNX FP16W (recomendada) | `onnx/voice_isolator_realtime_fp16w.onnx` | 135,25 MB | 1,99x | 3,93e-05 | 81,61 dB | 1,000000 |
| ONNX INT8 | `onnx/voice_isolator_realtime_int8.onnx` | 69,84 MB | 3,85x | 4,96e-02 | 24,52 dB (25,09 dB en `sample_14`) | 0,998239 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de texto o código. Las únicas métricas disponibles son las de paridad ONNX frente al modelo upstream y las de invarianza al tamaño de chunk y de look-ahead.

## Requisitos de hardware

- VRAM/RAM en inferencia: con pesos de 58,18 M de parámetros, el tamaño en disco de las variantes va de 69,84 MB (INT8) a 269,20 MB (FP32). No se proporciona una estimación explícita de VRAM; el modelo está pensado para ejecutarse en CPU con un runtime ligero.
- GPU recomendadas: no disponible. La model card menciona compatibilidad con `CUDAExecutionProvider`, `CoreMLExecutionProvider` y `DirectML`, pero no enumera modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible como dato explícito; las variantes FP16W e INT8 están diseñadas para CPU y GPU de forma universal, pero no se citan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPUs y GPUs, CoreML, DirectML), Rust `ort`, Node.js `onnxruntime-node`, C++, y LiveKit o Pipecat para streaming en producción. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput: no disponible. La model card advierte que es un modelo neuronal de 58 M de parámetros y 46 bandas a 48 kHz y que, en un portátil de 2017 (Intel Core i7-7700HQ a 2,80 GHz con AVX2), el tiempo por ejecución de flujo único queda por describir, pero el texto está truncado en la información disponible, por lo que no se puede citar una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Olaotse07/inworld-voice-isolator-realtime-onnx` (esta ficha) | 58,18 M | KV cache de 1200 frames (12 s a 48 kHz) | ONNX (FP32/FP16W/INT8) | Apache-2.0 | Exportación ONNX sin PyTorch del upstream |
| `inworld/voice-isolator` | 58,18 M | KV cache de 1200 frames | `safetensors` (PyTorch) | Apache-2.0 | Modelo base, requiere PyTorch/CUDA/Metal/C |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se documentan modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una exportación no oficial: los pesos pertenecen a Inworld AI (`inworld/voice-isolator`, Apache-2.0); los archivos `LICENSE` y `NOTICE` upstream se preservan, pero el usuario Olaotse07 es el autor de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La variante INT8 degrada notablemente las métricas de paridad (diferencia máxima absoluta de 4,96e-02 y SI-SDR de 24,52 dB frente al golden), lo que exige validación adicional antes de usarla en producción.
- La variante FP16W es la única no FP32 que supera la tolerancia de golden (1,00e-04) y se recomienda como opción de producción, pero no garantiza paridad bit-exacta.
- Solo se ha verificado la paridad con el fixture golden de Inworld (look-ahead 20 ms) y un audio de ejemplo; no hay evaluación exhaustiva en condiciones acústicas diversas.
- No se documentan sesgos ni comportamiento del modelo en idiomas o acentos concretos, ni evaluaciones de robustez frente a ruido adverso.
- No se dispone de especificaciones de licencia adicionales más allá de Apache-2.0; el uso comercial está permitido por esa licencia, siempre que se respeten las atribuciones de Inworld AI y se conserven los avisos.
- Las cifras de rendimiento en CPU en equipos antiguos no están completas en la información disponible; conviene medir el throughput real antes de planificar despliegues en hardware limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Olaotse07/inworld-voice-isolator-realtime-onnx
- Modelo base upstream: https://huggingface.co/inworld/voice-isolator
- Model card del autor (contenido referenciado en esta ficha): README del repositorio anterior.
- No se proporcionan enlaces adicionales a papers, blogs, repositorios de código ni demos en la información disponible.
