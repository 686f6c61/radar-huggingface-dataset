# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T1

## Resumen

Swift-Qwen4-35B-A3B-WSQ-Cal-T1 es una cuantización calibrada del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidades de visión, derivado de la familia Qwen4, que ha sido comprimido mediante la técnica WSQ-Cal (Weight-Sparsity Quantization con calibración de activaciones) para su ejecución en Apple Silicon a través de MLX-Serve. El objetivo es hacer viable un modelo de 35B parámetros totales con 3B activos en equipos Mac con memoria unificada, manteniendo una calidad cercana a la referencia de 8 bits.

La innovación principal reside en la compresión agresiva de los bancos de expertos MoE enrutados (120 bancos) a 2,65 bits, mientras las capas sensibles (atención densa, GDN, expertos compartidos, lm_head y la cabeza MTP de decodificación especulativa) se mantienen en 8 bits con grupo de 64. El resultado es un tronco efectivo de 3,59 bits por peso, con un tamaño en disco de 29,5 GB y un consumo de RAM activa de aproximadamente 17,4-18,7 GiB a 64K de contexto.

El modelo es relevante porque demuestra que es posible ejecutar un modelo multimodal MoE de gran tamaño en hardware de consumo Apple con latencias razonables (227 tok/s en generación de código Python según verificación del autor), incluyendo visión BF16 completa y decodificación especulativa nativa. La licencia Apache-2.0 facilita su uso comercial, aunque requiere un plugin binario cerrado (wsq.dylib) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (Qwen4 MoE) |
| Parametros totales | 35B (según nombre; no verificado) |
| Parametros activos | 3B (según nombre; no verificado) |
| Longitud de contexto | 64K (referenciado en consumo de RAM) |
| Tipos de cuantizacion | WSQ-Cal-T1: MoE enrutado 2,65 bits, tronco denso 8 bits g64, visión BF16, MTP 8 bits g64, n-gram table 4 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con "pensamiento más corto y rápido" según la model card. La arquitectura es un transformer MoE con 120 bancos de expertos enrutados, capas de atención densa, módulos GDN (probablemente Gated Delta Net o similar), expertos compartidos y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa. Incluye un codificador visual Qwen3-VL ViT en BF16.

Esta ficha concreta no entrena el modelo, sino que aplica una cuantización calibrada WSQ-Cal con nivel T1. La calibración se realizó sobre el modelo base con 9.216 tokens de validación (prosa, código y STEM), logrando un KL medio de 0,10954 frente a la referencia de 8 bits en 40 capas retenidas. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento corto (variante "Swift" del modelo base).
- Generación de código, verificado en Python con 227,1 tok/s en MLX-Serve.
- Capacidades matemáticas y STEM (evaluado con perplejidad en STEM de 3,342).
- Visión multimodal: codificador Qwen3-VL ViT BF16 completo, pipeline image-text-to-text, OCR de imágenes verificado sin errores.
- Decodificación especulativa nativa mediante cabeza MTP de 8 bits.
- Salida JSON estricta verificada.
- Recuperación en contexto largo (needle retrieval) verificada.
- Soporte multilingüe: no disponible en la información.

## Casos de uso

- Generación de código en local para desarrolladores con Mac: el modelo alcanza 227 tok/s en Python gracias a la decodificación especulativa MTP y la cuantización agresiva, adecuado para asistentes de código en IDE sin conexión.
- OCR y extracción de datos de imágenes: el codificador de visión BF16 permite procesar documentos escaneados y extraer texto estructurado, con salida JSON verificada.
- Asistentes conversacionales de contexto largo: los 64K tokens de ventana permiten gestionar conversaciones multi-turno o analizar documentos extensos en una sola pasada.
- Análisis de código y refactorización: la baja perplejidad en código (2,148) indica buena fidelidad en tareas de programación, útil para revisión automatizada de repositorios.
- Procesamiento de documentación técnica con imágenes: combinación de visión y contexto largo para extraer información de manuales, diagramas y tablas.
- Prototipado de agentes multimodales en Apple Silicon: la compatibilidad con MLX-Serve y la licencia Apache-2.0 permiten desplegar agentes que combinan texto e imagen en entornos de desarrollo locales.
- Investigación en cuantización extrema: el modelo sirve como referencia para estudiar el impacto de la compresión a 2,65 bits en bancos MoE sobre la calidad (KL medido por dominio).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio 40 capas (vs 8-bit) | 0,10954 |
| Perplejidad prosa | 8,862 (KL 0,2057) |
| Perplejidad código | 2,148 (KL 0,0249) |
| Perplejidad STEM | 3,342 (KL 0,0980) |
| Throughput generación código | 227,1 tok/s (MLX-Serve v26.12.4, hardware no especificado) |
| Tokens de calibración | 9.216 (prosa/código/STEM) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM activa estimada: ~17,4-18,7 GiB a 64K de contexto (LM + KV), más 0,83 GiB si se activa visión.
- La tabla n-gram de 11,9 GiB se mapea desde CPU bajo demanda (0 VRAM GPU por defecto); con --ple-gpu se carga en GPU.
- Hardware objetivo: Apple Silicon M1-M5 (el plugin wsq.dylib soporta MSL 3.0+).
- No cabe en GPUs consumer NVIDIA (formato MLX específico de Apple Silicon).
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con plugin wsq.dylib v1.0.3 (binario cerrado precompilado).
- Opción --no-vision para Macs con poca memoria.
- Throughput verificado: 227,1 tok/s en generación de código Python.

## Comparativa con modelos similares

| Modelo | MoE precision | Tronco efectivo | Disco | RAM activa @64K | KL |
|---|---|---|---|---|---|
| WSQ-Cal-T2 | 3,15 bits | 4,05 bpw | 31,5 GB | ~19,5 GiB | 0,067 |
| WSQ-Cal-T1 (este) | 2,65 bits | 3,59 bpw | 29,5 GB | ~17,4-18,7 GiB | 0,110 |
| WSQ-Cal-T0 | 2,15 bits | 3,13 bpw | 27,4 GB | ~15,4-15,5 GiB | 0,179 |
| WSQ-T1 (sin calibrar) | 2,65 bits | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere un plugin binario cerrado (wsq.dylib) que corre en proceso con mlx-serve bajo los permisos del usuario; el autor advierte "instalar y ejecutar bajo su propio riesgo".
- Sin el plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- Solo funciona en Apple Silicon con MLX-Serve; no es portable a otras plataformas.
- La cuantización a 2,65 bits en MoE degrada la prosa (perplejidad 8,862) más que el código (2,148); puede afectar a tareas de escritura creativa o razonamiento abierto.
- Riesgo de alucinación inherente al modelo base; no hay datos específicos de mitigación.
- Idiomas soportados no documentados.
- La tabla n-gram de 11,9 GiB añade consumo de disco y puede cargarse en CPU o GPU según configuración.
- El recuento de parámetros (35B/3B) no está verificado y no debe usarse para inferir VRAM.
- El modelo base es una variante "Swift" con pensamiento acortado, lo que puede reducir profundidad de razonamiento frente al Qwen4 original.

## Enlaces

- Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T1
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T0
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante sin calibrar: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 (MLX-Serve 26.12.4): https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 (MLX-Serve 26.12.2): https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- VirusTotal (v1.0.0): https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
