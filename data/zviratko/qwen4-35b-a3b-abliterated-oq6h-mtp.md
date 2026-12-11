# zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ6h-mtp es una cuantización de 6 bits del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario zviratko para el runtime oMLX sobre Apple Silicon. El modelo base es una variante "abliterated" del Qwen4-35B-A3B original de Qwen, en la que se ha proyectado fuera un subespacio de rechazo tridimensional de todos los pesos que escriben en el flujo residual, reduciendo sustancialmente la alineación de seguridad. Esta versión cuantizada conserva la torre de visión y la cabeza de predicción multi-token (MTP).

La cuantización emplea el formato oQh de oMLX: pesos codificados con trellis (código t6) en 33 capas y bloques afines de 8 bits en las 7 capas más sensibles (17, 22, 23, 25, 26, 33 y 36), calibrada con imatrix sobre el dataset oqe_code_multilingual. El resultado ocupa 45,2 GB en disco y unos 29,5 GiB de memoria residente con offload de la tabla PLE a SSD, frente a los 68 GiB del BF16, con una mejora de velocidad de aproximadamente el 50 % según el autor.

El modelo es relevante para quienes despliegan modelos MoE de gran tamaño en Macs con memoria unificada: permite ejecutar un MoE de 35 000 millones de parámetros (3 000 millones activos) con visión y contexto de 1M de tokens en hardware Apple Silicon, a costa de requerir una versión específica de oMLX (0.8.6 o superior con soporte oQh v2) y de asumir la reducción de alineación de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención completa + DeltaNet), torre de visión y cabeza MTP; 40 capas, 256 expertos (8 activos) |
| Parametros totales | 35.173.647.747 |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 1M tokens (según el modelo original Qwen4-35B-A3B) |
| Tipos de cuantizacion | oQ6h (trellis t6 + bloques afines 8 bits en 7 capas); PLE en 6 bits grupo 32; MTP en 6/8 bits; torre de visión en BF16 sin cuantizar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato oMLX oQh, requiere runtime específico) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35 000 millones de parámetros con 3 000 millones activos, 256 expertos de los cuales 8 se activan por token, 40 capas, atención híbrida que combina atención completa con capas DeltaNet, torre de visión y cabeza de predicción multi-token (MTP). La variante abliterated de orcarouter elimina un subespacio de rechazo tridimensional de todos los pesos que escriben en el flujo residual: salidas de atención y atención lineal, proyecciones de salida de expertos enrutados y compartidos, proyección de valor del embedding n-gram, embedding de tokens y cabeza MTP. No se entrenó nada; la torre de visión queda intacta.

La cuantización de zviratko aplica el esquema oQh de oMLX: 132 tensores codificados con trellis (código t6) y bloques afines de 8 bits en las 7 capas más sensibles. La calibración usó imatrix con el dataset oqe_code_multilingual (128 muestras de 512 tokens), cubriendo 31 473 de 31 488 expertos (99,95 %). La cabeza MTP se conserva del modelo fuente: 28 de sus 31 tensores son idénticos byte a byte a la cabeza "1207" de Qwen, y los 3 restantes (escritores residuales) difieren un 4 %, coherente con la edición de rechazo. El build se realizó con una versión de desarrollo de oMLX del 10 de diciembre de 2026 sobre un M5 Max de 128 GB, apoyado en tres GPUs CUDA alquiladas (RTX PRO 6000 en Runpod), con un tiempo total de 1 h 27 min.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en esta cuantización).
- Razonamiento agéntico multi-paso (heredado del modelo base).
- Modo de razonamiento desactivable mediante `reasoning_effort: "off"`.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.

## Casos de uso

- Despliegue local en Macs Apple Silicon: el modelo cabe en unos 29,5 GiB de memoria con offload de PLE a SSD, lo que permite ejecutar un MoE de 35B en un M5 Max de 128 GB sin GPU dedicada.
- Procesamiento de documentos largos con visión: la ventana de 1M tokens y la torre de visión permiten analizar informes extensos con figuras y tablas en una sola pasada.
- Generación de código en local: el modelo hereda las capacidades de código de Qwen4 y puede integrarse en flujos de desarrollo sin conexión a servicios en la nube.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos con alineación reducida y comparar con la versión original.
- Evaluación de cuantizaciones: útil para medir la degradación de precisión de oQ6h frente a BF16 en tareas de razonamiento y visión.
- Prototipado de asistentes multimodales: la combinación de visión, contexto largo y MTP permite construir demos interactivas con baja latencia relativa en hardware de consumo.
- Análisis de imágenes técnicas: la torre de visión en BF16 sin cuantizar conserva la precisión original para tareas de inspección o descripción de imágenes.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona comparaciones de precisión y velocidad entre cuantizaciones y los dos modelos BF16 (abliterated y Uncensored), pero la información proporcionada se interrumpe antes de mostrar las tablas de resultados.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Aceleracion frente a BF16 | ~50 % (según el autor, en su prueba paralela) |
| Memoria residente (oMLX, PLE offload) | 29,5 GiB |
| Memoria BF16 de referencia | 68 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,5 GiB en oMLX con offload de PLE a SSD; 45,2 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (el build se realizó en un M5 Max de 128 GB).
- No cabe en GPUs de consumo con 24 GB o menos; requiere al menos 32 GB de memoria unificada o VRAM para el modo con offload.
- Runtime obligatorio: oMLX 0.8.6 o superior con soporte oQh v2 (trellis) y la mejora de bloques de 8 bits oQ6h. Stock mlx-lm y mlx-vlm no pueden cargarlo.
- Opciones de despliegue: exclusivamente oMLX; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta aproximadamente un 50 % más rápido que BF16 en su prueba paralela, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp | 35B (3B activos) | 1M | oQ6h (6 bits) | apache-2.0 | Hugging Face, solo oMLX |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (3B activos) | 1M | BF16 | apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | BF16 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la alineación de seguridad está sustancialmente reducida; el autor remite a la model card del modelo fuente para los usos previstos y las responsabilidades del usuario.
- Riesgo elevado de generar contenido dañino o no filtrado en comparación con el Qwen4 original.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado.
- Compatibilidad restringida: requiere oMLX 0.8.6+ con oQh v2; no funciona en mlx-lm, mlx-vlm, llama.cpp, Ollama ni vLLM.
- El KV cache no se cuantiza de forma efectiva en esta versión de oMLX (los ajustes Affine8, Affine4 y TurboQuant 4-bit producen log-probs idénticos), lo que limita el ahorro de memoria en contextos muy largos.
- La calibración se realizó sobre un dataset de código multilingüe, lo que puede sesgar la precisión hacia ese dominio.
- El autor no repitió la verificación de equivalencia bit a bit entre el build con GPUs CUDA y el build solo en Mac para el tamaño de paso utilizado.
- Licencia apache-2.0 permite uso comercial, pero la reducción de alineación puede incumplir políticas de despliegue de algunas organizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de soporte oQh v2: https://github.com/jundot/omlx/pull/6211
- PR de bloques de 8 bits oQ6h: https://github.com/jundot/omlx/pull/6293
- PR de helpers CUDA: https://github.com/jundot/omlx/pull/6304
