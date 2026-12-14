# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

whisper-large-v3-turbo-QCS6490 es un paquete de binarios de contexto QNN precompilados para el acelerador Hexagon HTP v68 de Qualcomm, derivado de openai/whisper-large-v3-turbo (commit 41f01f3fe87f) y publicado por Xylolabs. Incluye un encoder de audio de 32 capas dividido en dos shards y un decoder autorregresivo de 4 capas con cross-attention, ambos cuantizados en W8A16 y ejecutados íntegramente en la NPU Hexagon mediante ONNX Runtime QNN (onnxruntime 1.27.0, onnxruntime-qnn 2.9.0), con `session.disable_cpu_ep_fallback=1`, es decir, sin fallback a CPU.

El modelo resuelve el problema de ejecutar reconocimiento automático de voz (ASR) multilingüe de alta calidad en hardware edge con NPU Qualcomm, en concreto la plataforma QCS6490, sin depender de la CPU ni de la nube. El repositorio, de 1,3 GB, incluye además un runner en NumPy puro (`run_whisper_qcs6490.py`) y está distribuido bajo licencia MIT.

Su relevancia radica en que demuestra una inferencia 100 % en NPU con métricas medidas: RTF de 0,246 para ventanas de 30 s, 18,22 tokens/s en el decoder y una huella de binarios de contexto de 1.188,1 MB, lo que lo convierte en una referencia práctica para despliegues de ASR en dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder Transformer de 32 capas + decoder autorregresivo de 4 capas con cross-attention), compilado a binarios QNN para Hexagon HTP v68 |
| Parametros totales | no disponible (modelo base openai/whisper-large-v3-turbo; el repo no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel); longitud de contexto textual no disponible |
| Tipos de cuantizacion | Per-channel W8A16 en encoder y decoder, con caché self-KV en UINT16 |
| Idiomas soportados | Multilingüe (etiquetas: multilingual, en, ko) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (`.bin`) para Hexagon HTP v68; runner en NumPy puro; librería onnxruntime |

## Arquitectura y entrenamiento

El modelo es una cuantización y compilación del checkpoint openai/whisper-large-v3-turbo (commit 41f01f3fe87f). La arquitectura subyacente es la de Whisper: un encoder de audio de 32 capas que procesa ventanas log-mel de 30 s y un decoder autorregresivo de 4 capas con cross-attention sobre la salida del encoder. En este paquete, el encoder se divide en dos shards (`enc0` de 514,9 MB y `enc1` de 512,7 MB) y el decoder ocupa 160,4 MB, sumando 1.188,1 MB de binarios de contexto.

La cuantización es per-channel W8A16 tanto en encoder como en decoder, con la caché self-KV en UINT16. La compilación se realizó para el Hexagon HTP v68 de Qualcomm con QNN en modo `burst`. Según el autor, el encoder alcanza una similitud coseno de 0,9994 frente a FP32 en paridad estática con Hugging Face. No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), ya que este repositorio solo contiene artefactos de cuantización y compilación, no un proceso de entrenamiento propio.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe sobre ventanas de audio de 30 s.
- Ejecución 100 % en NPU Hexagon HTP v68 sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).
- Decodificación autorregresiva con caché self-KV en UINT16.
- Soporte de idiomas etiquetados como multilingüe, inglés (en) y coreano (ko); el modelo base Whisper large-v3-turbo es multilingüe, pero el repo solo declara explícitamente esos idiomas.
- Runner de referencia en NumPy puro (`run_whisper_qcs6490.py`) con selección de idioma por parámetro (`--language`).
- No se declaran capacidades de tool calling, agentes, visión, audio distinto de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción en dispositivos edge con NPU Qualcomm: el modelo ejecuta el encoder y el decoder íntegramente en el HTP v68 de un QCS6490, lo que permite ASR local sin CPU ni nube en equipos como la Radxa Dragon Q6A.
- Subtitulado y actas de reuniones en tiempo casi real: con un RTF de 0,246 para ventanas de 30 s, el sistema procesa audio más rápido que tiempo real en el dispositivo, adecuado para transcripción de voz a texto en kioscos o terminales.
- Asistentes de voz embebidos: el decoder a 18,22 tokens/s y 54,89 ms por token permite generar transcripciones interactivas en dispositivos con 12 GB de RAM y bajo consumo térmico (48,1 °C medidos).
- Procesamiento de audio en industrias reguladas: al ejecutarse localmente en la NPU, evita enviar audio sensible a la nube, útil en sanidad, banca o entornos industriales.
- Integración en pipelines de ONNX Runtime QNN: el paquete incluye binarios de contexto y un runner de referencia, lo que facilita su incorporación en aplicaciones C++/Python sobre QNN 2.9.0.
- Evaluación y benchmarking de NPU: el repositorio publica métricas de latencia, throughput, RSS y temperatura, y enlaza a datos cross-NPU, lo que lo hace útil como referencia para comparar aceleradores edge.
- Transcripción multilingüe en inglés y coreano: el repo declara soporte explícito para en y ko, adecuado para aplicaciones de dictado o atención al cliente en esos idiomas.

## Benchmarks y rendimiento

Datos medidos por el autor en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom, QNN en modo `burst`, 2026-12-14, ventana log-mel de 30 s):

| Metrica | Valor |
|---|---|
| Precision | W8A16 per-channel en encoder y decoder, caché self-KV UINT16 |
| Huella de binarios de contexto | 1.188,1 MB (enc0 514,9 MB, enc1 512,7 MB, dec 160,4 MB) |
| Tiempo de carga del modelo | 5,51 s |
| Latencia del encoder (audio de 30 s) | 5.421 ms |
| Throughput del decoder (AR=1) | 18,22 tokens/s (54,89 ms por token) |
| RTF en ventana de 30 s | 0,246 |
| RSS del host / temperatura pico | 204 MB / 48,1 °C |
| Similitud coseno del encoder vs FP32 | 0,9994 (paridad estática FP32 vs HF) |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible; el autor remite a BENCHMARKS.md para salidas de transcripción multilingüe en vivo.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 con Hexagon HTP v68; el modelo está compilado específicamente para esa NPU y no es portable a otras plataformas sin recompilación.
- Memoria: binarios de contexto de 1.188,1 MB; RSS del host medido de 204 MB; plataforma de referencia con 12 GB de RAM.
- GPU: no aplica; la inferencia se ejecuta en la NPU Hexagon, no en GPU.
- Cabida en GPU de consumo: no aplica (artefacto específico para NPU Qualcomm).
- Despliegue: ONNX Runtime QNN (onnxruntime 1.27.0, onnxruntime-qnn 2.9.0) con QNN en modo `burst`; el repo incluye un runner en NumPy puro. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder 5.421 ms para 30 s de audio; decoder 54,89 ms por token (18,22 tokens/s); RTF 0,246; carga del modelo 5,51 s; temperatura pico 48,1 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-QCS6490 (este) | no disponible (base large-v3-turbo) | Ventana de audio de 30 s | RTF 0,246 en QCS6490; 18,22 tokens/s en decoder | MIT | Hugging Face, binarios QNN para HTP v68 |
| openai/whisper-large-v3-turbo (base) | no disponible en la información | Ventana de audio de 30 s | no disponible | MIT | Hugging Face, pesos originales |
| Otras cuantizaciones de Whisper large-v3-turbo | no disponible | Ventana de audio de 30 s | no disponible | MIT (heredada) | no disponible en la información |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los binarios de contexto QNN están compilados para Hexagon HTP v68 (QCS6490) y no funcionan en otras NPU o GPU sin recompilación.
- Versiones fijadas: requiere onnxruntime 1.27.0 y onnxruntime-qnn 2.9.0; otras versiones pueden no ser compatibles con los binarios.
- Idiomas declarados: aunque la etiqueta es multilingüe, el repo solo declara explícitamente inglés y coreano; el rendimiento en otros idiomas no está verificado en la información disponible.
- Ventana de audio de 30 s: como todo Whisper, procesa ventanas de 30 s; audio más largo requiere segmentación externa.
- Riesgo de alucinación: no se documentan tasas de error (WER) ni comportamiento en audio ruidoso o silencioso en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia MIT: permite uso comercial, pero se recomienda revisar NOTICE y la licencia del modelo base openai/whisper-large-v3-turbo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-14; se trata de un artefacto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Benchmarks del repo: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifest del repo: MANIFEST (en el repositorio de Hugging Face)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
