# sepsy070716/Qwen4-35B-A3B-AMQ5-VLM-PD1

## Resumen

Qwen4-35B-A3B-AMQ5-VLM-PD1 es una cuantización AMQ 5.0/5.1 del modelo multimodal Qwen4-35B-A3B, publicada por el usuario sepsy070716 en Hugging Face. Se distribuye en formato MLX y safetensors, pensada para ejecutarse en Apple Silicon (MLX/Metal) con memoria unificada. El repositorio ocupa 18,9 GB e incluye los pesos cuantizados del VLM en cinco shards, además de un drafter MTP de 913 MB y el código de runtime para decodificación especulativa.

El modelo combina una arquitectura MoE (Mixture of Experts) con capacidades de visión y lenguaje (pipeline image-text-to-text) y un proceso de cuantización que el autor denomina AMQ-PD 1.0, con técnicas como Zipf Hot/Cold expert splitting, Ridge-GPTQ, CJKLogitGuard y decodificación especulativa (DFlash2 y True MTP). El autor publica benchmarks propios sobre un Mac con chip M4 y 32 GB de memoria unificada.

Su relevancia radica en que demuestra una posible implementación de inferencia multimodal MoE cuantizada para hardware Apple Silicon, con métricas de rendimiento y calidad medidas por el autor. No obstante, el modelo cuenta con 0 descargas y 0 likes en el momento de la ficha, y el recuento de parámetros no está verificado por la plataforma, por lo que debe tratarse como una publicación experimental y no como un modelo de referencia validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (visión+lenguaje), formato MLX |
| Parámetros totales | No disponible (el nombre indica 35B-A3B, no verificado) |
| Parámetros activos | No disponible (el nombre indica 3B activos, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AMQ 5.0/5.1 (esquema propio del autor: Zipf Ridge-GPTQ, 4-bit referenciado en benchmarks; MTP drafter en 8-bit) |
| Idiomas soportados | No disponible (benchmarks mencionan inglés, coreano, código y matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards de 17,96 GB) + mtp_full_8bit.safetensors (913 MB); librería mlx |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE multimodal cuantizada mediante el esquema AMQ 5.0/5.1, que aplica Zipf Hot/Cold expert splitting (separación de expertos calientes y fríos) y Ridge-GPTQ. La rama de visión se conserva completa con 27 capas. El autor menciona además un componente MTP (Multi-Token Prediction) de 31 tensores en 8 bits como drafter para decodificación especulativa, junto con CJKLogitGuard para filtrar fugas de caracteres CJK (55.328 tokens Hanja enmascarados, 0,09 ms/token).

No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se describe el origen del checkpoint base Qwen4-35B-A3B más allá de la referencia al modelo del que deriva la cuantización. El runtime incluye módulos propios de decodificación especulativa denominados DFlash2 y True MTP, con técnicas de expert coalescing dedup.

## Capacidades

- Generación de texto con rama de visión integrada (image-text-to-text).
- Capacidades de razonamiento evaluadas por el autor en ARC-val, OpenBookQA y GSM8K.
- Generación de código, con benchmarks propios de tareas de programación (LRU en Python, Dijkstra).
- Multilingüe, con soporte destacado para inglés y coreano según los benchmarks publicados.
- Tool routing / function calling, con pruebas de selección de herramienta en texto y voz (30/30 en coreano ASR).
- Decodificación especulativa mediante MTP y DFlash2 para acelerar la generación.
- Mecanismo CJKLogitGuard para evitar fugas de caracteres CJK en salidas no CJK.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar imágenes adjuntas y texto en conversaciones, aunque la ventana de contexto no está especificada y debe validarse antes de producción.
- Análisis de documentos e imágenes: los benchmarks de OCR (4/4), gráficos (8/8) y gradientes indican que puede extraer información estructurada de capturas y tablas.
- Enrutamiento de herramientas en asistentes de voz: el resultado 30/30 en selección de tool con voz coreana sugiere uso en asistentes de voz con function calling.
- Generación asistida de código en local: los benchmarks de código (LRU, Dijkstra) y el soporte de decodificación especulativa lo hacen viable para autocompletado en entornos Apple Silicon.
- Razonamiento matemático offline: GSM8K 97/100 en modo greedy sugiere utilidad para resolución de problemas matemáticos en dispositivos con memoria unificada.
- Prototipado de investigación en cuantización MoE: el repositorio incluye código de runtime y benchmarks replicables, útil para estudiar esquemas de cuantización para Apple Silicon.
- Evaluación de pipelines de decodificación especulativa: el drafter MTP y DFlash2 pueden integrarse como referencia para experimentos con speculative decoding.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple Silicon M4 con 32 GB de memoria unificada:

| Métrica | Valor | Notas |
|---|---|---|
| Holdout PPL (EN/KO/Code/Math) | 14,191 / 13,032 / 1,246 / 1,843 | Holdouts multilingües no vistos |
| VLM QA real (OCR/Chart/Grad/Grid) | 4/4, 8/8, 2/2, 4x4 | 19,7–23,9 tok/s, pico 17,445 GiB |
| Chat ARC-val (80) | 91,25 % (73/80) | Greedy |
| OpenBookQA (150) | 91,33 % (137/150) | Greedy |
| GSM8K (30) | 100 % (30/30) | 153,3 s |
| GSM8K (n=100) | 97/100 greed / 96,33 % ± 1,15 % | Pico 16,548 GiB |
| Tool routing (texto/voz) | 30/30 y 30/30 | 4 ejecuciones |
| Throughput estándar (M=1) | 30,57 tok/s | Autoregresivo |
| Throughput json_schema (DFlash2 M=8) | 65,40 tok/s | 74,54 % acc |
| Throughput código LRU (DFlash2) | 53,88 tok/s | 55,88 % acc |
| Throughput código Dijkstra (DFlash2) | 47,74 tok/s | 49,17 % acc |
| Throughput coreano técnico (True MTP) | 39,68 tok/s | 68,15 % acc |
| Throughput reasoning EN (True MTP) | 36,79 tok/s | 59,59 % acc |

## Requisitos de hardware

- Hardware de referencia: Apple Silicon M4 con 32 GB de memoria unificada; pico observado de 18,053 GiB en decodificación AMQ-PD 1.0 y 17,445 GiB en VLM QA.
- VRAM/memoria estimada: el repositorio ocupa 18,9 GB en disco, pero el pico en memoria unificada durante la inferencia ronda los 18 GiB. En GPU NVIDIA no aplica directamente porque los pesos están en formato MLX.
- GPU recomendadas: Apple Silicon con al menos 24–32 GB de memoria unificada; no se especifican GPUs NVIDIA soportadas.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon de 32 GB o superior según los datos del autor; no hay datos para NVIDIA consumer.
- Opciones de despliegue: runtime MLX propio del repositorio (amq5, amq_pd, amq3); requiere tablas N-gram PLE en disco generadas desde un checkpoint Qwen4 4-bit o BF16. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 30,57 tok/s en autoregresivo estándar, hasta 65,40 tok/s con DFlash2 en json_schema.

## Comparativa con modelos similares

No se han proporcionado datos de modelos alternativos en la información disponible. El autor compara internamente contra su propia versión AMQ 4.0-Fast (mejora de +4,33 puntos porcentuales en GSM8K n=100), pero no hay benchmarks frente a otros modelos MoE o VLM de referencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AMQ5-VLM-PD1 | 35B-A3B (según nombre, no verificado) | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por la plataforma; el tamaño real y los parámetros activos del MoE deben confirmarse antes de usar.
- Solo está disponible en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA u otros backends.
- Requiere tablas externas Zero-RAM en disco (PLE N-gram) generadas desde otro checkpoint Qwen4; sin ellas el modelo no funciona.
- Los benchmarks son del propio autor, sin validación independiente; el modelo tiene 0 descargas y 0 likes.
- La longitud de contexto y los idiomas soportados no están documentados; los benchmarks solo cubren inglés, coreano, código y matemáticas.
- Riesgo de alucinación no cuantificado externamente; las métricas de benchmarks son en modo greedy y con muestras pequeñas (por ejemplo, GSM8K n=30).
- La licencia es Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B del que deriva.
- Es una publicación experimental con runtime propio; la estabilidad en producción no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen4-35B-A3B-AMQ5-VLM-PD1
