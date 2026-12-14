# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

Xylolabs/whisper-large-v3-turbo-QC es una compilación precompilada de binarios de contexto QNN para el NPU Qualcomm Hexagon HTP v68 del modelo openai/whisper-large-v3-turbo, orientada a reconocimiento automático del habla (ASR) en dispositivos edge. El repositorio no contiene pesos en el formato habitual de Hugging Face, sino binarios QNN `W8A16` del encoder y del decoder, junto con un runner en NumPy puro que ejecuta la inferencia íntegramente en el NPU Hexagon mediante ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).

El modelo base es Whisper large-v3-turbo, un modelo de reconocimiento de voz multilingüe de OpenAI con encoder de audio de 32 capas y decoder autorregresivo de 4 capas con atención cruzada. Esta versión cuantizada reduce el peso del contexto binario a 1.188,1 MB (encoder dividido en dos shards de 514,9 MB y 512,7 MB, más decoder de 160,4 MB) y está pensada para plataformas con NPU Hexagon, como el QCS6490 DragonWing (Radxa Dragon Q6A).

Es relevante porque demuestra que un modelo ASR de gran tamaño puede ejecutarse 100 % en NPU de gama edge con latencia y consumo contenidos: 5,421 s de latencia de encoder para una ventana de 30 s (RTF 0,246), 18,22 tokens/s en el decoder y 204 MB de RSS en host. La licencia MIT y la disponibilidad de un runner reproducible facilitan su evaluación en producción embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder Transformer de 32 capas + decoder autorregresivo de 4 capas con atención cruzada), compilado a QNN para Hexagon HTP v68 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel); longitud de contexto textual no disponible |
| Tipos de cuantizacion | `W8A16` por canal en encoder y decoder; caché KV propia en `UINT16` |
| Idiomas soportados | Multilingüe (etiquetas: multilingual, en, ko); el modelo base Whisper large-v3-turbo soporta múltiples idiomas, aunque la model card solo declara explícitamente en y ko |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (`.bin`/context binaries) para HTP v68; no se distribuyen safetensors ni GGUF |
| Libreria | onnxruntime (con `onnxruntime-qnn`) |
| Tamano del repo | 1,3 GB |
| Huella de contexto binario | 1.188,1 MB (enc0 514,9 MB, enc1 512,7 MB, dec 160,4 MB) |
| Modelo base | openai/whisper-large-v3-turbo (commit `41f01f3fe87f`) |
| Hardware objetivo | Qualcomm Hexagon HTP v68 (p. ej. QCS6490 DragonWing / Radxa Dragon Q6A) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder de audio de 32 capas que procesa ventanas log-mel de 30 s y un decoder autorregresivo de 4 capas con atención cruzada sobre la salida del encoder. En esta distribución, el encoder se divide en dos shards (`enc0`, `enc1`) y tanto encoder como decoder se compilan a binarios de contexto QNN para ejecutarse en el Hexagon HTP v68 con cuantización `W8A16` por canal. La caché KV propia del decoder se almacena en `UINT16`.

No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de que el modelo base es openai/whisper-large-v3-turbo. La innovación técnica destacable de esta versión es la ejecución 100 % en NPU sin fallback a CPU, con una paridad de encoder frente a FP32 de coseno 0,9994 (paridad estática FP32 frente a HF), y un runner en NumPy puro que reproduce la inferencia. El proceso de calibración, cuantización, compilación y empaquetado fue realizado por Jiyong Youn (Xylolabs Inc.), según la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe sobre ventanas de audio de 30 s.
- Transcripción de audio en inglés y coreano declarados explícitamente; el modelo base soporta más idiomas, pero la model card solo etiqueta `en` y `ko` junto a `multilingual`.
- Ejecución íntegra en NPU Hexagon HTP v68 mediante ONNX Runtime QNN, sin fallback a CPU.
- Inferencia autorregresiva del decoder con caché KV propia en `UINT16`.
- Runner en NumPy puro incluido (`run_whisper_qc.py`) para reproducir la transcripción.
- No se declaran capacidades de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en tiempo real en dispositivos edge con NPU Qualcomm: el modelo ejecuta encoder y decoder en el Hexagon HTP v68 con RTF 0,246 para ventanas de 30 s, lo que permite subtitulado o dictado en dispositivos con recursos limitados (204 MB de RSS en host).
- Asistentes de voz embebidos en hardware con QCS6490: la latencia de encoder de 5,421 s por ventana de 30 s y 18,22 tokens/s en decoder permiten integrar ASR local sin depender de la nube.
- Procesamiento de audio en dispositivos de bajo consumo térmico: el pico de temperatura medido es de 48,1 °C, adecuado para equipos sin ventilación activa.
- Pipelines de transcripción multilingüe en inglés y coreano: el modelo declara soporte para `en` y `ko`, útil en aplicaciones de atención al cliente o documentación en esos idiomas.
- Evaluación y benchmarking de NPU Hexagon: el repositorio incluye `BENCHMARKS.md`, `MANIFEST` y datos cruzados de NPU en el repositorio `npu-benchmarks`, lo que facilita comparar rendimiento entre plataformas.
- Integración en sistemas de transcripción offline para privacidad: al ejecutarse localmente en NPU, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado de ASR en entornos Qualcomm: el quickstart con `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0` permite validar el modelo en pocos pasos sobre hardware compatible.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2 kernel `6.18.2-3-qcom`, QNN en modo `burst`, 2026-12-14, ventana log-mel de 30 s):

| Metrica | Valor |
|---|---|
| Precision | `W8A16` por canal en encoder y decoder; caché KV propia en `UINT16` |
| Huella de contexto binario | 1.188,1 MB (enc0 514,9 MB, enc1 512,7 MB, dec 160,4 MB) |
| Tiempo de carga del modelo | 5,51 s |
| Latencia del encoder (audio de 30 s) | 5.421 ms |
| Throughput del decoder (`AR=1`) | 18,22 tokens/s (54,89 ms por token) |
| RTF en ventana de 30 s | 0,246 |
| RSS en host / temperatura pico | 204 MB / 48,1 °C |
| Coseno del encoder frente a FP32 | 0,9994 (paridad estática FP32 frente a HF) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: huella de contexto binario de 1.188,1 MB; RSS en host de 204 MB durante la inferencia.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (p. ej. QCS6490 DragonWing / Radxa Dragon Q6A con 12 GB de RAM).
- No está pensado para GPU convencional (A100, H100, RTX 4090) ni para ejecución en CPU: los binarios son específicos de QNN/HTP v68 y el runner usa `onnxruntime-qnn` con fallback a CPU desactivado.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) más `numpy`, `tokenizers` y `huggingface-hub`; el runner incluido es `run_whisper_qc.py`.
- No se declaran opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga 5,51 s, encoder 5.421 ms por ventana de 30 s, decoder 18,22 tokens/s (54,89 ms/token), RTF 0,246.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QC | no disponible | Ventana de audio de 30 s | RTF 0,246, 18,22 tokens/s en HTP v68 | MIT | Hugging Face, binarios QNN para HTP v68 |
| openai/whisper-large-v3-turbo | no disponible | Ventana de audio de 30 s | no disponible en esta ficha | MIT | Hugging Face, pesos estándar |
| Otras variantes cuantizadas de Whisper large-v3-turbo | no disponible | Ventana de audio de 30 s | no disponible | MIT (heredada) | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios QNN están compilados para Hexagon HTP v68; no son portables a otras NPU, GPU o CPU sin recompilación.
- Idiomas declarados limitados a `en` y `ko` (más la etiqueta `multilingual`), aunque el modelo base soporta más; conviene validar el idioma objetivo antes de producción.
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente en audio con ruido, acentos o vocabulario técnico.
- No se han publicado métricas de calidad (WER) en la información disponible; las métricas publicadas son de rendimiento y paridad numérica.
- La cuantización `W8A16` introduce una degradación numérica frente a FP32 (coseno de encoder 0,9994), aceptable en la mayoría de casos pero a evaluar en dominios sensibles.
- La caché KV en `UINT16` y el modo `burst` de QNN condicionan el rendimiento medido; otros modos o configuraciones pueden variar los resultados.
- Licencia MIT heredada del modelo base; se recomienda revisar `NOTICE` y `LICENSE` del repositorio para obligaciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC/blob/main/BENCHMARKS.md
- Manifest: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC/blob/main/MANIFEST
- Datos cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas relacionadas: https://github.com/XylolabsInc/tensix-bfp-gptq
