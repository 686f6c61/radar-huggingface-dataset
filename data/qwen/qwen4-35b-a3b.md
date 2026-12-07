# Qwen/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Forma parte de la serie abierta Qwen4, que hereda la arquitectura y las técnicas de entrenamiento del modelo insignia Qwen4-Max, un modelo ultra-disperso orientado a aplicaciones agénticas de largo horizonte. El modelo combina una arquitectura híbrida de atención lineal y atención dispersa, lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de inferencia reducido.

El modelo es de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros en el modelo de lenguaje, de los cuales solo unos 3.000 millones se activan por token, a los que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). El total real de parámetros en safetensors asciende a 56.823.261.843. Su diseño prioriza la eficiencia en secuencias largas y las capacidades agénticas sostenidas, con mejoras explícitas en eficiencia de tokens y en tareas de codificación para entregables visuales y creativos.

La relevancia actual del modelo radica en su combinación de contexto de un millón de tokens, activación dispersa de bajo coste y licencia Apache 2.0, lo que lo sitúa como una opción atractiva para despliegue autoalojado en entornos de producción que requieren razonamiento multi-paso, uso de herramientas y procesamiento de imágenes y texto de forma conjunta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con embeddings n-gram y MTP |
| Parámetros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimensión 256, embedding rotatorio de 64 dimensiones y una estructura indexadora MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora además un mecanismo de residual con puerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos. Los embeddings n-gram (bigramas y trigramas en la capa 2) suman 10 millones de entradas y mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento y niveles de esfuerzo diferenciados.
- Codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas prolongadas y flujos de trabajo profesionales.
- Uso de herramientas y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Razonamiento sobre documentos y contextos extensos gracias a la ventana de 1.048.576 tokens.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de trabajo prolongadas con múltiples pasos y uso de herramientas, gracias a su contexto de un millón de tokens y a su entrenamiento orientado a flujos de trabajo profesionales.
- Análisis de documentos extensos: procesamiento de informes, contratos o bases de código completas en una sola ventana de contexto sin necesidad de fragmentación, lo que reduce pérdidas de información entre segmentos.
- Desarrollo frontend y creativo: generación de código para interfaces, modelado 3D y prototipos de videojuegos con herramientas profesionales, aprovechando su especialización en entregables visuales.
- Automatización de atención al cliente: conversaciones multi-turno con historial extenso y capacidad de invocar herramientas internas mediante function calling para consultas de estado o gestión de incidencias.
- Procesamiento de imágenes y texto combinados: extracción de información de capturas, gráficos o documentos escaneados junto con instrucciones textuales, adecuado para pipelines de digitalización y verificación.
- Integración en pipelines de CI/CD: revisión automatizada de código, generación de parches y ejecución de tareas de mantenimiento con contexto de repositorio completo gracias a la ventana extendida.
- Investigación y prototipado: experimentación con arquitecturas híbridas de atención y MoE en entornos autoalojados, con licencia Apache 2.0 que facilita la modificación y el despliegue comercial.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precisión completa requiere varios aceleradores de alta memoria.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, se requieren GPUs de centro de datos con memoria agregada suficiente (A100, H100 u equivalentes) para pesos completos.
- Viabilidad en GPU de consumo: no confirmada; la activación de solo 3B parámetros por token reduce el cómputo, pero el peso total de los expertos y los embeddings n-gram condicionan la memoria necesaria.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card; también es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog y API Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo, existe riesgo inherente en tareas de razonamiento abierto.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1.048.576 tokens, pero no se documenta el rendimiento en tareas que exijan recuperación precisa en posiciones extremas de la ventana.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: los embeddings n-gram (10 millones de entradas) y el módulo MTP incrementan el tamaño del repositorio hasta 113,7 GB, lo que complica el despliegue en entornos con memoria limitada; la eficiencia real depende en gran medida del framework de inferencia utilizado.
- Los resultados de benchmarks publicados en la model card están en formato imagen y no se han podido verificar numéricamente en esta ficha.

## Enlaces

- [Hugging Face: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Blog Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [SGLang Cookbook: Qwen4-35B-A3B](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)
- [vLLM](https://vllm.ai/)
- [Qwen Chat](https://chat.qwen.ai/)
- [Qwen](https://qwen.ai/home)
- [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Mercor APEX-Agents Leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/)
