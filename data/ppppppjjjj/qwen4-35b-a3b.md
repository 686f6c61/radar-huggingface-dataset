# Ppppppjjjj/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura MoE dispersa de la familia Qwen4, publicado en el repositorio de Hugging Face `Ppppppjjjj/Qwen4-35B-A3B`. Combina un codificador de visión con un backbone híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens con menor huella de caché KV. El modelo tiene 35.000 millones de parámetros totales con 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP).

El problema que aborda es el de cargas de trabajo agénticas de largo horizonte: tareas de varios pasos que requieren contexto muy extenso, uso de herramientas y generación de entregables de código y diseño. La arquitectura busca reducir el coste por tarea mediante menos rondas de interacción y razonamiento más conciso, manteniendo la calidad. Se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.

El repositorio tiene un tamaño de 113,7 GB, coherente con el total de parámetros incluidos los embeddings n-gram. A la fecha de creación (26 de diciembre de 2026) el repositorio registra 0 descargas y 0 likes, y la model card no declara idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y codificador de visión |
| Parámetros totales | 35B en el modelo de lenguaje, más 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 parámetros según metadatos del Hub |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens nativa |
| Tipos de cuantización | No disponible (solo se indica safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Detalles adicionales de arquitectura: dimensión oculta 2048, 40 capas con disposición 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 entradas (bigramas y trigramas en la capa 2), dimensión intermedia de experto 512, presupuesto de atención dispersa de 512 bloques o 2048 tokens, residual con compuerta de 4 ramas y rango de cuello de botella 256, y 1 capa MTP entrenada en varios pasos.

## Arquitectura y entrenamiento

El diseño del backbone alterna Gated DeltaNet, un mecanismo de atención lineal con 32 cabezas para V y 16 para QK de dimensión 128, con Qwen Sparse Attention, que usa 16 cabezas de consulta y 2 de clave/valor de dimensión 256 con RoPE de dimensión 64. La atención dispersa incorpora un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimensión 128, que selecciona un presupuesto de 512 bloques (2048 tokens) por consulta. Cada bloque de atención va seguido de una capa MoE con 256 expertos, de los que se activan 8 enrutados más 1 compartido. La suma de atención lineal y dispersa es la que permite sostener el contexto de 1.048.576 tokens con un coste de caché reducido frente a atención completa.

El entrenamiento se reparte en dos fases declaradas: preentrenamiento y postentrenamiento. La model card menciona que la familia Qwen4 ha sido entrenada con las mismas técnicas que Qwen4-Max, el modelo insignia de la serie. Se destaca el uso de embeddings n-gram para mejorar la calidad sin coste adicional de cómputo ni de memoria del acelerador, y un módulo MTP de una capa con entrenamiento multi-paso orientado a acelerar la generación. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación, aunque se mencionan diferencias claras entre niveles de esfuerzo de razonamiento.

## Capacidades

- Generación de texto y razonamiento en modo directo y con modo de razonamiento por niveles de esfuerzo («thinking»).
- Comprensión de imágenes y texto combinados (`image-text-to-text`, pipeline declarado en el Hub).
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas de software profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de varios pasos con uso de herramientas.
- Soporte de tool calling y function calling de forma nativa en la arquitectura de interacción (la model card remarca herramientas integradas oficiales en el servicio Qwen Cloud).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos, repositorios de código y sesiones agénticas prolongadas.
- Generación acelerada mediante módulo MTP (predicción multi-token).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de desarrollo frontend: a partir de una referencia visual o una descripción, el modelo genera componentes y maquetación; el codificador de visión permite partir de capturas o diseños y el contexto de 1M tokens permite incluir el repositorio completo como contexto.
- Agente de automatización de tareas de conocimiento: ejecución de flujos de trabajo multipaso con llamadas a herramientas, donde la combinación de tool calling y contexto largo evita perder estado entre pasos.
- Análisis de repositorios y documentación extensa: revisión de código, generación de parches y explicación de arquitecturas sobre bases de cientos de miles de tokens sin troceado agresivo.
- Atención al cliente de nivel empresarial: conversaciones multiturno con historial extenso y acceso a herramientas de consulta de pedidos o bases de conocimiento, apoyándose en la ventana nativa de 1.048.576 tokens.
- Modelado 3D y desarrollo de videojuegos asistido: generación y depuración de scripts y contenido visual en entornos con herramientas profesionales, con iteración rápida entre rondas.
- Procesamiento de documentos mixtos: extracción de información de informes con figuras, gráficos y tablas, aprovechando el pipeline image-text-to-text junto con el contexto largo para analizar documentos completos.
- Despliegue local o autoalojado en servidores propios: al tener solo 3B parámetros activos, es viable servirlo con SGLang, vLLM o TokenSpeed en infraestructura propia, sin depender de la API gestionada.
- Automatización de CI/CD con revisión de código: integración como servicio de inferencia en pipelines mediante endpoints compatibles declarados en el Hub.

## Benchmarks y rendimiento

La model card publica una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos están dentro de la imagen y no se han proporcionado como texto, por lo que no es posible reproducirlos en tabla sin inventar cifras.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | No disponible (solo imagen) | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible (solo imagen) | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible (solo imagen) | Artificial Analysis |
| AutomationBench-AA | No disponible (solo imagen) | Artificial Analysis |
| APEX-Agents v1.1 | No disponible (solo imagen) | Leaderboard de Mercor |
| Work360 | No disponible (solo imagen) | Benchmark propio de Qwen |
| ChartoGraphy | No disponible (solo imagen) | Evaluación propia, min_pixels 4096×32×32 |

No se han publicado resultados numéricos de benchmarks en la información textual disponible.

## Requisitos de hardware

- El modelo de lenguaje tiene 35B parámetros totales y 3B activos, pero el repositorio pesa 113,7 GB porque incluye 20B de parámetros en embeddings n-gram y 2B de MTP; en memoria hay que presupuestar el peso completo de los parámetros y los embeddings, no solo los 3B activos.
- VRAM estimada para inferencia en precisión nativa (probablemente BF16 por el tamaño del repo): no disponible de forma explícita; 113,7 GB de pesos implican del orden de 114 GB o más de memoria, lo que excede cualquier GPU de consumo individual.
- Para cuantización: la model card no publica checkpoints GGUF ni cuantizados, por lo que no hay cifras verificadas de VRAM por nivel de cuantización.
- GPU recomendadas: no se indican en la información proporcionada; por tamaño, el despliegue en precisión completa exige configuraciones multi-GPU de centro de datos, y para una GPU de consumo única no hay datos que confirmen que quepa.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; también se recomienda la API gestionada de Qwen Cloud (servida como `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo afirma que la eficiencia y el throughput varían mucho entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 tokens | Apache 2.0 | Pesos en Hugging Face + API Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Referenciado como modelo insignia de la serie Qwen4 |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado como referencia en la model card |

No hay datos de rendimiento comparativos numéricos en la información proporcionada, ni se detallan especificaciones de los modelos alternativos más allá de ser de la misma familia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, evaluación de seguridad ni idiomas soportados; el soporte multilingüe debe validarse caso por caso.
- Riesgo de alucinación: no disponible en la información proporcionada; en tareas agénticas de varios pasos, cualquier error de razonamiento sigue siendo posible y requiere verificación externa.
- Los benchmarks publicados están en una imagen sin valores textuales, lo que impide contrastar cifras concretas; las fuentes son en parte externas (Artificial Analysis, leaderboard de Mercor) y de benchmark propio (Work360), sin metodología detallada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar si las herramientas o datasets externos asociados (por ejemplo, herramientas oficiales del servicio Qwen Cloud) tienen términos propios.
- El tamaño completo del repo (113,7 GB) y los embeddings n-gram de 20B condicionan fuertemente los requisitos de memoria; no encaja en una GPU de consumo individual en precisión nativa.
- La model card indica que la eficiencia depende del framework de inferencia y recomienda versiones recientes; no se aportan medidas de latencia ni de throughput.
- El repositorio está publicado por un usuario identificado como `Ppppppjjjj`, sin verificación visible en los datos proporcionados; aunque la model card se presenta como oficial de Qwen y referencia qwen.ai y Qwen Cloud, conviene contrastar la procedencia del checkpoint antes de usarlo en producción.
- Fecha de actualización de la model card respecto al MTP (2026/12/07) y fecha de creación del repo (2026/12/26): la información del MTP es anterior a la creación del repo, lo que puede indicar una copia posterior; conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ppppppjjjj/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
