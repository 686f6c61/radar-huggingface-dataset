# ZBYLLL/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, lo que lo hace especialmente adecuado para inferencia eficiente en despliegues locales y autoalojados. Esta ficha corresponde a la cuantización GGUF publicada por el usuario ZBYLLL, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs), que permite ejecutar el modelo con llama.cpp o la aplicación Unsloth Desktop.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido de 40 capas, lo que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Además, incorpora 20.000 millones de parámetros en embeddings n-gram (bigramas y trigramas en la capa 2) y 2.000 millones en un módulo MTP (Multi-Token Prediction) para decodificación especulativa, lo que mejora la calidad sin incrementar el coste computacional por token.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de productividad sostenidos. Su licencia Apache 2.0 y su diseño eficiente lo posicionan como una opción relevante para quien busque un modelo multimodal de gran contexto ejecutable en hardware de consumo con cuantizaciones agresivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; 56.376.690.560 parámetros según metadatos del Hub) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1; se menciona ejecución en 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, con embedding de tokens de 248.320 (con padding) y salida LM del mismo tamaño.

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) aportan calidad adicional sin coste de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, habilita decodificación especulativa opcional. El modelo se entrena en dos etapas (pre-entrenamiento y post-entrenamiento); no se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text, con codificador de visión).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de productividad y flujos de trabajo prolongados.
- Modo de razonamiento con niveles de esfuerzo ("thinking mode") y etiquetas think, con separación clara entre niveles.
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Soporte de contexto extremadamente largo (1M tokens) gracias a la arquitectura híbrida de atención.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue en infraestructura estándar.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de productividad sostenidas durante muchas rondas gracias a su ventana de 1M tokens y a su entrenamiento orientado a agentes, reduciendo el número de interacciones necesarias para completar un flujo de trabajo.
- Desarrollo frontend y prototipado visual: con su codificador de visión y su capacidad de generar código para entregables creativos, puede recibir capturas o maquetas y producir componentes de interfaz, integrándose en pipelines de desarrollo.
- Análisis de documentos extensos: la ventana nativa de 1.048.576 tokens permite procesar libros completos, expedientes o bases de código sin fragmentación, con una caché reducida gracias a la atención lineal.
- Modelado 3D y desarrollo de videojuegos: el modelo está entrenado para usar herramientas profesionales en estos dominios, por lo que puede asistir en la generación de scripts, assets y lógica de juego dentro de entornos especializados.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF de Unsloth permiten ejecutar una versión en 3 bits con 18 GB de RAM, lo que habilita su uso en estaciones de trabajo sin GPU de datacenter mediante llama.cpp o Unsloth Desktop.
- Atención al cliente automatizada: la combinación de contexto largo, multimodalidad y razonamiento multi-turno permite gestionar conversaciones complejas con historial extenso e imágenes adjuntas (capturas, documentos) en un solo contexto.
- Investigación y evaluación de modelos abiertos: al ser Apache 2.0 y estar disponible en GGUF, sirve como base para experimentación, fine-tuning y comparación de arquitecturas híbridas de atención en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B "se están finalizando" y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la model card menciona que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo (35B totales, 3B activos), se puede inferir que cuantizaciones bajas caben en GPU de consumo, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, según la referencia a ejecución en 3 bits con 18 GB de RAM; se desconoce qué GPU concretas se han validado.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag endpoints_compatible sugiere compatibilidad con endpoints estándar. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card destaca inferencia más rápida y caché reducida en secuencias largas, y MTP para decodificación especulativa, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF | Hugging Face (repo de ZBYLLL) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Referenciado en blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados; no se puede verificar el rendimiento real frente a modelos comparables.
- No se especifican los idiomas soportados, lo que impide confirmar la calidad en castellano u otras lenguas distintas del inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La cuantización GGUF introduce pérdida de precisión respecto a los pesos originales; la model card afirma que las GGUFs Dynamic v3.1 logran "mayor precisión" para inferencia local, pero no aporta métricas.
- El repositorio tiene un tamaño de 744,4 GB, lo que exige planificación de almacenamiento y ancho de banda considerables para su descarga.
- El modelo es una cuantización de terceros (ZBYLLL) sobre el modelo base Qwen/Qwen4-35B-A3B; la licencia Apache 2.0 del modelo base se mantiene, pero la calidad de la cuantización no está avalada por el equipo Qwen.
- El uso del offload de Engram a SSD requiere la aplicación Unsloth Desktop y hardware con almacenamiento rápido; no se detallan los requisitos mínimos de SSD.
- No se confirma explícitamente el soporte de tool calling ni de function calling, pese a la orientación agéntica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZBYLLL/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
