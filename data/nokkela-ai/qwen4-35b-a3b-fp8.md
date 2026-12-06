# nokkela-ai/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada en FP8 del modelo Qwen4-35B-A3B, publicado por el usuario nokkela-ai a partir de los pesos originales de Qwen. Se trata de un modelo de lenguaje causal con codificador de visión, orientado a tareas de imagen-texto-a-texto, que emplea una arquitectura híbrida de atención lineal y atención dispersa combinada con mezcla de expertos (MoE). Su diseño prioriza la eficiencia en secuencias largas y el despliegue en infraestructura propia, con una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35B parámetros con 3B activados, a los que se suman 20B de embeddings n-gram y 2B de MTP (multi-token prediction). El repositorio de safetensors reporta 56.823.261.843 parámetros totales, coherente con la suma de esos componentes. La cuantización FP8 reduce el peso del repositorio a 60,2 GB, lo que facilita su servicio en vLLM, SGLang o TokenSpeed manteniendo compatibilidad con Transformers.

La relevancia de esta ficha radica en que es una de las primeras distribuciones cuantizadas de la familia Qwen4 abierta, con licencia Apache 2.0 y etiqueta de región EU, pensada para despliegues autoalojados que necesitan contexto muy largo y capacidades agénticas sostenidas sin depender de una API gestionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | FP8 (esta versión); los pesos originales del modelo base se distribuyen sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue el diseño Qwen4: 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión 128; la atención dispersa emplea 16 cabezas Q y 2 KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens tiene 248.320 entradas y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. El MoE cuenta con 256 expertos de dimensión intermedia 512, y el bloque incorpora un residual con puerta de 4 ramas y rango de cuello de botella 256. Se añade una capa MTP entrenada con múltiples pasos.

El entrenamiento comprende fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación principal es la combinación de atención lineal y dispersa, que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de cómputo o memoria. Esta versión FP8 conserva la configuración del modelo base y solo modifica la precisión de los pesos.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text) mediante codificador de visión.
- Razonamiento agéntico de horizonte largo: la model card destaca mejoras en tareas que requieren entrega sostenida de trabajo.
- Generación de código, incluidos desarrollos de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Soporte de tool calling y function calling a través de los frameworks de servicio compatibles (vLLM, SGLang, TokenSpeed).
- Capacidades multilingües: no disponible en detalle.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo diferenciados, según la model card.
- Predicción multi-token (MTP) para decodificación especulativa interna.

## Casos de uso

- Análisis de documentación técnica extensa: el modelo puede ingerir manuales, especificaciones o bases de código de cientos de miles de tokens en una sola pasada gracias al contexto nativo de 1.048.576 tokens, sin necesidad de fragmentación ni recuperación externa.
- Agentes de automatización de flujos de trabajo: con soporte de tool calling y razonamiento multi-paso, encaja en pipelines que encadenan llamadas a APIs, consultas a bases de datos y acciones sobre sistemas internos durante sesiones prolongadas.
- Desarrollo de frontend asistido: la model card menciona mejoras específicas en código para entregables visuales y creativos, por lo que puede integrarse en editores o CI/CD para generar y revisar componentes de interfaz.
- Atención al cliente automatizada: la ventana de contexto larga permite mantener el historial completo de una conversación multi-turno y consultar políticas o catálogos extensos sin truncar información.
- Procesamiento de imágenes con texto asociado: al ser un modelo image-text-to-text, sirve para extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue autoalojado con requisitos de soberanía: la etiqueta region:eu y la licencia Apache 2.0 facilitan su uso en infraestructura europea propia con vLLM o SGLang, sin dependencia de servicios externos.
- Investigación sobre eficiencia de inferencia: la combinación de atención lineal, atención dispersa y embeddings n-gram lo convierte en un banco de pruebas para estudiar latencia y huella de caché en secuencias muy largas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 60,2 GB, por lo que se necesita al menos un acelerador con 80 GB para cargar los pesos completos sin offloading.
- GPU recomendadas: H100 80 GB, A100 80 GB o GPUs con 96 GB o más para servicio en producción; para el modelo base sin cuantizar se requeriría más memoria.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin técnicas de offloading a CPU o disco, que degradarían la latencia.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed y Transformers; la model card recomienda los motores de servicio dedicados para cargas de producción y alto throughput.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida y la cuantización FP8 están diseñadas para reducir la huella de caché y acelerar la inferencia en secuencias largas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 35B LM + 20B n-gram + 2B MTP, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, pesos FP8 |
| Qwen4-35B-A3B (base) | 35B LM + 20B n-gram + 2B MTP, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| Qwen4-Max | no disponible | no disponible | no disponible | API y blog de Qwen |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingüe ni la calidad por idioma.
- La cuantización FP8 puede introducir degradación de calidad respecto al modelo base; no se han publicado comparativas de precisión entre ambas versiones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-06; es una distribución reciente sin validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de un uso comercial a gran escala.
- El tamaño de 60,2 GB en FP8 limita el despliegue a hardware de gama alta; no es apto para GPU de consumo sin offloading.
- La model card menciona un servicio API gestionado (Qwen Cloud) con herramientas integradas; el uso autoalojado no incluye esas herramientas de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
