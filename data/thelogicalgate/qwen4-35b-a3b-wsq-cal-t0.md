# thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T0

## Resumen

Qwen4-35B-A3B-WSQ-Cal-T0 es una cuantización calibrada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thelogicalgate. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos optimizado para su ejecución en Macs con Apple Silicon mediante MLX-Serve. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión, y esta variante aplica la técnica WSQ-Cal (weight optimization con calibración de activaciones) para reducir el tamaño de los bancos de expertos enrutados manteniendo la precisión en las capas sensibles.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la cuantización agresiva de modelos MoE grandes para hacerlos viables en hardware de consumo. En este caso, el trunk efectivo queda en 3,13 bits por peso, con los 120 bancos de expertos MoE comprimidos a 2,15 bits, mientras que atención densa, GDN, expertos compartidos, `lm_head` y la cabeza MTP se mantienen en 8 bits. El resultado son 27,4 GB en disco y 15,5 GiB de RAM activa a 64K de contexto.

El modelo incluye un codificador de visión BF16 completo (Qwen3-VL ViT) y una cabeza de decodificación especulativa MTP nativa. Su licencia es Apache-2.0, heredada del modelo base, aunque la dependencia de un plugin binario cerrado (`wsq.dylib`) introduce consideraciones prácticas importantes para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder (Qwen3-VL ViT) y cabeza MTP |
| Parametros totales | no disponible (el conteo no esta verificado; no inferir del tamaño de pesos) |
| Parametros activos | no disponible (modelo MoE con 120 bancos de expertos enrutados) |
| Longitud de contexto | 64K (segun RAM activa medida a 64K de contexto) |
| Tipos de cuantizacion | WSQ-Cal T0: MoE 2,15 bits; trunk denso 8 bits g64; vision BF16; n-gram table 4 bits g32; MTP 8 bits g64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx; requiere plugin wsq.dylib para decodificar los bancos MoE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 120 bancos de expertos enrutados, atención densa, capas GDN (gated delta network), expertos compartidos y una cabeza de decodificación especulativa MTP (multi-token prediction). Incluye además un codificador de visión Qwen3-VL ViT en BF16. Esta variante no ha sido reentrenada: es una cuantización del modelo base, por lo que las características de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) corresponden al modelo original y no se detallan en la información disponible.

La innovación técnica de este empaquetado es WSQ-Cal, una variante de la cuantización WSQ que incorpora calibración de activaciones para optimizar los pesos. Según la model card, esto reduce la divergencia KL en held-out de 40 capas entre un 13% y un 23% respecto a WSQ sin datos de calibración, manteniendo compatibilidad total con el mismo plugin `wsq.dylib` (sin sobrecarga en tiempo de ejecución). Las capas sensibles (atención densa, GDN, expertos compartidos, `lm_head`, MTP) se preservan en 8 bits g64, mientras que los expertos enrutados se comprimen a 2,15 bits en el tier T0.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 64K.
- Procesamiento multimodal image-text-to-text mediante el codificador de visión Qwen3-VL ViT en BF16.
- Decodificación especulativa nativa gracias a la cabeza MTP incluida en 8 bits g64.
- Soporte de tool calling / function calling (la model card reporta 100% ToolCall en las pruebas de calidad).
- Generación de código (la model card reporta 98,3% HumanEval en la comparación con oQ2h-mtp).
- Capacidades de agente y razonamiento multi-paso (inferidas del soporte de tool calling y contexto largo).
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código con 64K de contexto y tool calling, ejecutándose en Apple Silicon sin GPU dedicada, lo que permite integrarlo en flujos de trabajo de edición y revisión sin enviar código a servicios externos.
- Análisis de documentos e imágenes en escritorio: gracias al codificador de visión BF16, se puede usar para extraer información de capturas, diagramas o PDFs escaneados en aplicaciones locales de Mac, manteniendo los datos en el dispositivo.
- Agente de automatización de tareas multi-paso: el soporte de tool calling y la cabeza MTP para decodificación rápida lo hacen adecuado para orquestar llamadas a herramientas en pipelines locales, con latencia de decodificación de 188 t/s en M5 Max.
- Chat de atención al cliente con contexto largo: la ventana de 64K permite gestionar conversaciones multi-turno con historial extenso, y los 15,5 GiB de RAM activa lo hacen viable en Macs de gama alta.
- Prototipado de aplicaciones multimodales: investigadores pueden experimentar con un modelo MoE con visión en hardware de consumo, usando MLX-Serve como servidor local, sin necesidad de infraestructura cloud.
- Evaluación de técnicas de cuantización: este empaquetado sirve como referencia práctica para estudiar el impacto de WSQ-Cal frente a cuantizaciones data-free, con métricas de KL y calidad retenida publicadas por el autor.

## Benchmarks y rendimiento

| Metrica | WSQ-Cal-T0 | WSQ-Cal-T1 | WSQ-Cal-T2 | Referencia |
|---|---|---|---|---|
| Precision MoE | 2,15 bits | 2,65 bits | 3,15 bits | — |
| bpw efectivo del trunk | 3,13 | 3,59 | 4,05 | — |
| Tamano en disco | 27,4 GB | 29,4 GB | 31,5 GB | — |
| RAM activa @ 64K | 15,5 GiB | 16,9 GiB | 19,5 GiB | — |
| KL medio (40 capas held-out) | 0,197 | 0,119 | 0,071 | MLX 8-bit |
| Calidad retenida (376 items) | 100,5% | 101,4% | 102,8% | MLX 8-bit |
| Prefill 16K (M5 Max 40-GPU) | 2.732 t/s | 2.831 t/s | 2.896 t/s | v1.0.3 |
| Decode 16K (MTP) | 188 t/s | no disponible | no disponible | v1.0.3 |
| HumanEval | 98,3% | no disponible | no disponible | comparación con oQ2h-mtp |
| ToolCall | 100% | no disponible | no disponible | comparación con oQ2h-mtp |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. Los datos anteriores son los reportados por el autor en la model card.

## Requisitos de hardware

- RAM activa para inferencia: 15,5 GiB a 64K de contexto (sin visión); añadir 0,83 GiB si se carga el codificador de visión BF16.
- La tabla n-gram de 12,8 GB (11,9 GiB) se mapea en CPU bajo demanda por defecto, sin consumir VRAM de GPU salvo que se active `--ple-gpu`.
- GPU: diseñado para Apple Silicon (M1 a M5). La model card cita un M5 Max de 40 núcleos GPU como referencia de rendimiento.
- No está pensado para GPUs NVIDIA (A100, H100, RTX 4090); el formato es MLX y requiere el plugin `wsq.dylib` en macOS arm64.
- Cabe en Macs de gama alta con suficiente memoria unificada; en Macs de 16 GB se recomienda `--no-vision` para recuperar 0,83 GiB.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin `wsq.dylib v1.0.3` (o v1.0.0/v1.0.3 según versión). Sin el plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- Throughput medido: 2.732 t/s en prefill de 16K y 188 t/s en decode de 16K con MTP en M5 Max 40-GPU.
- El plugin `wsq.dylib` es un binario nativo precompilado y de código cerrado; la model card incluye hashes SHA-256 para verificación.

## Comparativa con modelos similares

| Modelo | Precision MoE | bpw trunk | Disco | RAM @ 64K | KL medio | Calidad retenida | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-Cal-T0 | 2,15 bits | 3,13 | 27,4 GB | 15,5 GiB | 0,197 | 100,5% | Apache-2.0 |
| Qwen4-35B-A3B-WSQ-Cal-T1 | 2,65 bits | 3,59 | 29,4 GB | 16,9 GiB | 0,119 | 101,4% | Apache-2.0 |
| Qwen4-35B-A3B-WSQ-Cal-T2 | 3,15 bits | 4,05 | 31,5 GB | 19,5 GiB | 0,071 | 102,8% | Apache-2.0 |
| Qwen4-35B-A3B-WSQ-T0 (data-free) | 2,15 bits | no disponible | no disponible | no disponible | mayor que Cal-T0 | no disponible | Apache-2.0 |

La comparación con modelos de otros autores (por ejemplo, cuantizaciones oQ2h-mtp citadas en la model card) no está detallada con suficientes datos en la información disponible. La model card menciona que T0 es 1,5 GiB más pequeño que oQ2h-mtp, con 98,3% HumanEval, 100% ToolCall y +53% de velocidad de decode, pero no se aportan las especificaciones completas de ese modelo para una comparativa rigurosa.

## Limitaciones y advertencias

- Dependencia de un plugin binario cerrado: `wsq.dylib` no se compila desde código fuente y se ejecuta en proceso con `mlx-serve` bajo los permisos del usuario. La model card advierte explícitamente de instalarlo bajo responsabilidad propia y recomienda verificar el hash SHA-256 y las librerías enlazadas.
- La cuantización a 2,15 bits en los expertos MoE introduce pérdida de calidad medible: KL medio de 0,197 frente a MLX 8-bit, aunque la calidad retenida reportada sea del 100,5%.
- El conteo de parámetros no está verificado; no se deben inferir tamaños ni requisitos de VRAM a partir de él.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe concreto sin datos del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado específicamente en esta cuantización.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la dependencia del binario cerrado `wsq.dylib` puede condicionar la viabilidad en producción y la auditabilidad del stack.
- Solo funciona en macOS arm64 con Apple Silicon; no es portable a otros entornos sin el plugin correspondiente.
- El tamaño del repo (27,4 GB) y la tabla n-gram de 12,8 GB requieren espacio en disco considerable y gestión de memoria en Macs con poca RAM unificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante WSQ-Cal-T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T1
- Variante WSQ-Cal-T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T2
- Variante WSQ data-free T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Variante Swift WSQ T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- VirusTotal del binario v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
