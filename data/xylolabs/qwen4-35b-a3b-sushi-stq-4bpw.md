# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantización de 4 bits por peso del modelo Qwen4-35B-A3B, desarrollada por Xylolabs mediante su método STQ (Sushi Tensor Quantization) y publicada bajo licencia Apache 2.0. El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) con 30.937.951.635 parámetros totales (etiquetado comercialmente como 35B-A3B), diseñado por el equipo Qwen para inferencia eficiente con contexto nativo de hasta 1.000.000 de tokens y capacidades multimodales de imagen-texto.

La relevancia de esta ficha concreta reside en que se trata de una cuantización orientada a Apple Silicon: el pack ocupa 56,82 GiB en disco, con 18,671 GiB de pesos residentes en GPU y 16,263 GB de shards de expertos enrutados, pensado para equipos con 32 GB o más de memoria unificada. Incluye el backbone de lenguaje completo, la torre de visión (`model-trunk.safetensors`), el drafter MTP (`mtp-0.safetensors`) y una tabla n-gram por capa en BF16 (`ngram-00000..00010.safetensors`), sin omitir módulos.

El modelo solo es ejecutable con el runtime `sushi` (beamivalice/sushi, con soporte Qwen4 STQ PAIR1/SPEC1) sobre macOS en Apple Silicon; no es un checkpoint compatible con Transformers, vLLM o llama.cpp de forma directa. La cuantización preserva una fidelidad alta: KL media de 0,044292 frente al BF16 exacto en PyTorch, con 93,76 % de top-1 en el prompt estándar-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa, torre de visión y drafter MTP |
| Parametros totales | 30.937.951.635 |
| Parametros activos | no disponible (denominación A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 1.000.000 tokens (nativo, según el modelo base Qwen4) |
| Tipos de cuantizacion | STQ 4bpw (PAIR1 K=4.0 en expertos enrutados, SPEC1 K=6.0 en atención/densa, 8-bit group_size=64 en embeddings/LM head/router, BF16 en tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (múltiples shards: `model-trunk`, `trunk-stq`, `layer-0..39`, `mtp-0`, `ngram-00000..00010`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. Es un MoE con expertos enrutados (shards `layer-0..39.safetensors`), expertos compartidos, proyecciones PLE y un módulo DeltaNet, y cuenta con una torre de visión para entrada image-text-to-text y un drafter MTP para decodificación especulativa.

El proceso de cuantización de Xylolabs aplica Full-Hessian LDLQ exacto por experto (ventana `pair1` de 16), refit ponderado por Hessiana (`svh`) y alineación de escala KL de extremo a extremo. Los expertos enrutados usan PAIR1 uniforme K=4.0 con n=64; las capas densas de atención, DeltaNet, expertos compartidos y proyecciones PLE usan SPEC1 K=6.0; embeddings, LM head, router y proyecciones pequeñas se mantienen en 8 bits con group_size=64 (Block-OBS con Hessiana completa); las normas, `conv1d` y la torre de visión permanecen en BF16/FP32. La tabla n-gram por capa se conserva sin pérdida en BF16.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Capacidades de agente de largo horizonte: el modelo base está optimizado para tareas sostenidas y flujos de trabajo de knowledge work.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación.
- Modo de razonamiento con niveles de esfuerzo (thinking) más concisos según el modelo base.
- Soporte de tool calling y function calling según las capacidades del modelo base Qwen4 (no detallado en la información de esta ficha).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: con 18,7 GiB de pesos residentes, un Mac Studio o MacBook Pro con 32 GB o más de memoria unificada puede ejecutar generación de código y refactorización sin conexión, usando el drafter MTP para reducir latencia.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la torre de visión permiten procesar manuales, informes o expedientes completos con figuras intercaladas en una sola pasada.
- Agentes autónomos de larga duración: el modelo base está entrenado para tareas de horizonte largo, por lo que encaja en pipelines que requieren múltiples pasos de razonamiento y uso de herramientas a lo largo de sesiones extensas.
- Desarrollo frontend y prototipado visual: la combinación de visión y generación de código permite iterar sobre maquetas e implementar componentes a partir de capturas o wireframes.
- Procesamiento por lotes en estación de trabajo Apple: el formato STQ con shards de expertos enrutados permite transmitir los 16,263 GB de expertos desde disco, habilitando trabajos batch en equipos con memoria limitada.
- Investigación en cuantización: el pack incluye métricas KL por conjunto (WikiText-2, chat, held-out coreano/código) y precisión por clase de tensor, lo que lo convierte en un artefacto útil para estudiar el impacto de STQ frente a BF16.
- Asistencia conversacional multilingüe: aunque los idiomas no están listados, la evaluación held-out incluye coreano, lo que sugiere cobertura multilingüe del modelo base aprovechable en atención al cliente.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización publicados por Xylolabs frente a PyTorch BF16 exacto:

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |

KL del prompt estándar-4: 0,026611 (93,76 % top-1).

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado ni para el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: 32 GB o más en Apple Silicon (18,671 GiB de pesos GPU residentes y 40,6 GiB de tabla n-gram transmitida en streaming).
- Almacenamiento: 56,82 GiB para el repositorio completo (61,0 GB de tamaño de repo en Hugging Face).
- GPU recomendadas: Apple Silicon de la familia M-series con 32 GB o más de memoria unificada; no está soportado en GPU NVIDIA ni AMD según la información disponible.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 32 GB o superior; no aplica a RTX 4090 u otras GPU discretas por el runtime requerido.
- Opciones de despliegue: exclusivamente `sushi serve` (beamivalice/sushi) sobre macOS en Apple Silicon. No compatible con vLLM, llama.cpp, Ollama ni TGI para este formato STQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw (este) | 30.937.951.635 | 1.000.000 | Apache 2.0 | STQ safetensors, solo `sushi` en Apple Silicon | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B-A3B | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed | Hugging Face, API Qwen Cloud |
| Otras cuantizaciones del mismo base | no disponible | 1.000.000 | Apache 2.0 | GGUF/otros según autor | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks de tareas) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo ejecutable con el runtime `sushi` en macOS sobre Apple Silicon; no es portable a ecosistemas estándar como Transformers o vLLM sin reconversión.
- La cuantización a 4bpw introduce degradación medible: KL media de 0,044292 y top-1 del 88,80 % en held-out, inferior al BF16 exacto.
- El pack está etiquetado como "below 4.5 bits per weight: for memory-limited use", lo que indica que está pensado para escenarios con restricciones de memoria y no como sustituto de precisión completa.
- La tabla n-gram de 40,6 GiB se transmite en streaming, lo que puede añadir latencia dependiente del almacenamiento.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe debe validarse empíricamente.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de sesgo o seguridad para este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime `sushi`.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes independientes de calidad.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas) para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
