# nokkela-ai/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba. Esta variante concreta ha sido publicada por el usuario nokkela-ai como un fork independiente del repositorio oficial, manteniendo la licencia Apache 2.0. El modelo emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinada con un Mixture of Experts de 256 expertos, del cual se activan 8 enrutados más 1 compartido por token.

El modelo declara 35B de parámetros con 3B activados, a los que se suman 20B de embeddings n-gram y 2B de módulos MTP (multi-token prediction), lo que eleva el total real de pesos en safetensors a 56.823.261.843 parámetros. Su contexto nativo alcanza 1.048.576 tokens, orientado a tareas agénticas de largo horizonte y flujos de trabajo profesionales sostenidos.

La relevancia de esta ficha radica en que la cuantización FP8 reduce el peso del repositorio a 60,2 GB, lo que facilita el despliegue en infraestructura con GPUs de memoria alta y permite servir el modelo con vLLM, SGLang o TokenSpeed manteniendo las capacidades multimodales y el contexto extendido del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y Qwen Sparse Attention, más MoE y embeddings n-gram |
| Parámetros totales | 56.823.261.843 (según safetensors); 35B LM + 3B activados + 20B n-gram + 2B MTP según model card |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de MoE y una subcapa de Qwen Sparse Attention seguida de MoE. La dimensión oculta es 2048, con 32 cabezas de atención lineal para V y 16 para QK (dimensión 128), mientras que la atención dispersa usa 16 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El indexador de la atención dispersa es MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido.

El vocabulario y la salida LM están dimensionados a 248.320 tokens (con padding). Los embeddings n-gram son de 10.000.000 de bigramas y trigramas insertados en la capa 2, una innovación que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. Se incluye además un módulo MTP de una capa entrenado con múltiples pasos, orientado a decodificación especulativa. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens ni la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual integrado.
- Capacidades de codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento profesional.
- Soporte de agentes y razonamiento multi-paso, con énfasis en tareas sostenidas de productividad.
- Tool calling y function calling, con herramientas oficiales integradas en el servicio Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento profesional de largo horizonte: el modelo puede mantener flujos de trabajo sostenidos durante múltiples interacciones gracias a su ventana de 1.048.576 tokens, adecuado para tareas que requieren recordar contexto extenso de documentos y conversaciones previas.
- Desarrollo frontend y creativo: con soporte para herramientas profesionales y capacidades de codificación, puede integrarse en pipelines que generan componentes de interfaz, modelado 3D o lógica de videojuegos.
- Automatización de agentes multi-paso: su módulo MTP y su arquitectura de atención eficiente permiten decodificación especulativa y razonamiento encadenado en tareas de automatización de flujos empresariales.
- Análisis de documentos extensos con imagen: al combinar codificador visual y contexto de un millón de tokens, puede procesar informes, gráficos y capturas junto con texto largo en una sola pasada.
- Atención al cliente automatizada: la ventana de contexto larga permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta.
- Generación de código en producción: soporta tool calling e integración en pipelines de CI/CD para revisión, generación y corrección de código con contexto de repositorio amplio.
- Despliegue autoalojado con FP8: la cuantización reduce el peso a 60,2 GB, lo que permite servir el modelo en infraestructura propia con vLLM o SGLang para cargas de trabajo con requisitos de privacidad.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más overhead de KV cache y activaciones.
- GPU recomendadas: H100 80 GB, A100 80 GB, o GPUs con 80 GB o más para servir el modelo completo en FP8.
- Cabe en consumer GPU: no en una sola GPU de consumo; sería necesario repartir entre varias GPUs o aplicar cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; también compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (nokkela-ai) | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (fork) |
| Qwen4-35B-A3B (oficial) | 35B LM / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B LM / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un fork independiente de nokkela-ai, no una publicación oficial de Qwen; conviene verificar la integridad de los pesos frente al repositorio oficial.
- La model card no detalla los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible.
- El contexto de 1.048.576 tokens requiere memoria de KV cache considerable pese a la atención lineal; el coste real de servir secuencias largas debe validarse en producción.
- La licencia Apache 2.0 permite uso comercial, pero al ser un fork conviene revisar los términos del modelo base oficial.
- No se han publicado resultados numéricos de benchmarks en texto, solo una imagen, lo que limita la verificación independiente del rendimiento.
- El repositorio tiene 50 descargas y 0 likes, por lo que su adopción comunitaria es aún muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
