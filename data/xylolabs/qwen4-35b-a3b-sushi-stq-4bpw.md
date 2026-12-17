# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs. El modelo base es un MoE (Mixture of Experts) de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, diseñado por el equipo de Qwen para inferencia eficiente en entornos locales y autoalojados. Esta versión cuantizada reduce el peso residente en GPU a 18,671 GiB, lo que permite ejecutarlo en equipos Apple Silicon con 32 GB o más de memoria unificada.

La cuantización utiliza el formato STQ (Sushi Tensor Quantization) desarrollado por Xylolabs, compatible con el runtime `sushi` (beamivalice/sushi) en macOS sobre Apple Silicon. El paquete incluye el backbone completo del lenguaje, la torre de visión, un drafter MTP para decodificación especulativa y una tabla de n-gramas en BF16 por capas. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en proyectos de código abierto.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo MoE de última generación con capacidades multimodales (image-text-to-text) en hardware de consumo, manteniendo una fidelidad respecto al modelo BF16 original medida en términos de divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal + atención dispersa) con torre de visión y drafter MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del modelo base) |
| Tipos de cuantizacion | STQ 4bpw (también disponibles 3bpw y 2.25bpw del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards: backbone, vision tower, MTP drafter, n-gram table) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce drásticamente la huella de la caché KV y acelera la inferencia en secuencias largas, permitiendo una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings de n-gramas que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria en acelerador. Al ser un MoE con 35B parámetros totales y 3B activos, solo una fracción de los expertos se activa por token, lo que equilibra capacidad y eficiencia.

La cuantización STQ de Xylolabs convierte los pesos del modelo base a 4 bits por peso, manteniendo precisión BF16 en la tabla de n-gramas por capas. El paquete incluye el backbone del lenguaje, la torre de visión (`model-trunk.safetensors`), el drafter MTP (`mtp-0.safetensors`) para decodificación especulativa y los shards de n-gramas (`ngram-00000..00010.safetensors`), de los cuales los diez primeros provienen del repositorio upstream y deben descargarse y renombrarse según las instrucciones del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Capacidades multimodales de imagen a texto (`image-text-to-text`), gracias a la torre de visión incluida.
- Razonamiento y tareas de conocimiento general (el modelo base está orientado a aplicaciones agénticas de largo horizonte).
- Generación de código, incluyendo desarrollo frontend y entregables creativos visuales, según la model card del modelo base.
- Soporte de tool calling y function calling (heredado del modelo base, orientado a agentes).
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo puede generar y revisar código en un Mac con 32 GB de memoria unificada, aprovechando el formato STQ y el runtime `sushi` para mantener latencias razonables sin depender de la nube.
- Atención al cliente automatizada: la ventana de 1.000.000 de tokens permite gestionar conversaciones multi-turno con historiales extensos y documentación de producto adjunta, manteniendo coherencia en interacciones largas.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extraer información estructurada.
- Agentes autónomos de largo horizonte: el modelo base está optimizado para tareas agénticas sostenidas, por lo que esta cuantización sirve para prototipar agentes que ejecutan flujos multi-paso con tool calling en entornos de desarrollo locales.
- Generación de frontend y entregables visuales: según la model card del modelo base, Qwen4 mejora el rendimiento en coding para entregables visuales y creativos, útil para generar componentes de interfaz a partir de descripciones.
- Investigación y evaluación de cuantizaciones: el paquete incluye métricas de KL y acuerdo top-1 frente a BF16, lo que lo convierte en un caso de estudio práctico para investigadores que comparan técnicas de cuantización en modelos MoE.
- Despliegue en entornos con memoria limitada: el autor ofrece variantes de 3bpw y 2.25bpw para equipos con menos de 32 GB, permitiendo ajustar el compromiso entre calidad y huella de memoria.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo BF16 en WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Pack | GPU weights | Routed shards | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18.671 GiB | 16.263 GB | 0.044292 | 0.053673 / 90.27% | 0.025427 / 92.50% | 0.053775 / 88.80% |
| Xylolabs 3bpw | 14.919 GiB | 12.235 GB | 0.072025 | 0.089854 / 87.72% | 0.042563 / 90.48% | 0.083656 / 86.00% |
| Xylolabs 2.25bpw | 12.106 GiB | 9.215 GB | 0.130726 | 0.161252 / 83.91% | 0.084552 / 87.54% | 0.146374 / 80.66% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,671 GiB de pesos residentes en GPU más 16,263 GB de shards de expertos enrutados; descarga total del repositorio y shards upstream: 56,82 GiB.
- Hardware objetivo: Apple Silicon con 32 GB o más de memoria unificada (18,7 GiB de pesos GPU y 40,6 GiB de tabla de n-gramas en streaming).
- GPU recomendadas: no disponible para CUDA; el runtime `sushi` está orientado a Apple Silicon macOS.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB o más; no se indica compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) en macOS Apple Silicon; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización STQ requiere el runtime `sushi`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Mean KL 0.044292 vs BF16 | apache-2.0 | Hugging Face, runtime `sushi` (Apple Silicon) |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Mean KL 0.072025 vs BF16 | apache-2.0 | Hugging Face, runtime `sushi` |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Mean KL 0.130726 vs BF16 | apache-2.0 | Hugging Face, runtime `sushi` |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Referencia BF16 | apache-2.0 (según este repo) | Hugging Face, Transformers, vLLM, SGLang |

## Limitaciones y advertencias

- La cuantización a 4bpw introduce pérdida de fidelidad respecto a BF16 (Mean KL 0.044292, acuerdo top-1 del 88,80% en held-out), lo que puede afectar a tareas sensibles a la precisión.
- El runtime requerido (`sushi`, beamivalice/sushi) está orientado a Apple Silicon macOS; no se indica soporte para CUDA ni para otros backends, lo que limita su despliegue en infraestructura tradicional.
- Los shards de n-gramas `ngram-00000..00009` no están incluidos en el repositorio y deben descargarse del modelo upstream, renombrarse y verificarse con SHA-256; un error en este paso impide la ejecución.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los shards upstream deben cumplir también con sus respectivas licencias.
- El tamaño total de descarga (56,82 GiB) y la tabla de n-gramas en streaming (40,6 GiB) exigen planificación de almacenamiento y memoria.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización; las métricas disponibles son solo de fidelidad frente a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime `sushi`: beamivalice/sushi (referenciado en la model card)
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
