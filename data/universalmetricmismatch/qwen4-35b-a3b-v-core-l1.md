# UniversalMetricMismatch/Qwen4-35B-A3B-V-CORE-L1

## Resumen

Qwen4-35B-A3B-V-CORE-L1 es una variante multimodal del modelo Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de visión y arquitectura MoE (Mixture of Experts) de tipo disperso, publicado en Hugging Face bajo el identificador UniversalMetricMismatch/Qwen4-35B-A3B-V-CORE-L1. El modelo pertenece a la familia Qwen4 de Alibaba y está diseñado para inferencia eficiente en despliegues locales y autoalojados, con un pipeline de image-text-to-text que le permite procesar entradas de imagen y texto.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y un bloque MoE de 256 expertos con 8 expertos enrutados más 1 compartido activados por token. El modelo tiene 35B parámetros totales con 3B activos, más 20B de embeddings n-gram y 2B de MTP (Multi-Token Prediction), lo que permite una ventana de contexto nativa de 1.048.576 tokens. El repositorio ocupa 17,4 GB en formato safetensors y está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parámetros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout híbrido de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. El bloque MoE tiene 256 expertos, con 8 enrutados más 1 compartido activados por token y dimensión intermedia de experto 512. La dimensión oculta es 2048, el embedding de tokens es 248.320 (padded), el embedding n-gram es de 10.000.000 (bigramas/trigramas en la capa 2), y el modelo incluye un bloque de Gated Residual con 4 ramas y rango de cuello de botella 256. La salida LM es de 248.320 (padded). El MTP es de 1 capa, entrenado con múltiples pasos.

El modelo ha pasado por fases de pre-entrenamiento y post-entrenamiento. La model card destaca mejoras en eficiencia de tokens (menos rondas de interacción y pensamiento más conciso), capacidades agénticas de largo horizonte y rendimiento en programación visual y creativa (frontend, modelado 3D, desarrollo de juegos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) mediante codificador de visión.
- Procesamiento de contexto largo nativo de hasta 1.048.576 tokens gracias a la combinación de atención lineal y atención dispersa.
- Capacidades agénticas de largo horizonte, con soporte para tareas sostenidas y multi-paso.
- Programación y desarrollo de entregables visuales y creativos (frontend, 3D, videojuegos).
- Eficiencia de tokens mejorada: menos rondas de interacción y modos de pensamiento más concisos con niveles de esfuerzo diferenciados.
- Compatibilidad con frameworks de despliegue como Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) gracias a su ventana nativa, manteniendo el hilo de conversaciones extensas sin truncamiento.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un mismo pipeline.
- Desarrollo de frontend y entregables visuales: la model card destaca mejoras en programación para frontend, 3D y videojuegos, lo que lo hace adecuado para asistentes de código que generan y revisan artefactos visuales.
- Agentes de largo horizonte: tareas que requieren múltiples pasos y sesiones prolongadas (automatización de flujos de trabajo, investigación iterativa) se benefician de la eficiencia de tokens y del contexto extendido.
- Despliegue local y autoalojado: con 3B parámetros activos y formatos compatibles con vLLM, SGLang y TokenSpeed, es viable en infraestructura propia para equipos que no pueden usar APIs externas.
- Evaluación de imágenes y texto en pipelines de CI/CD: puede integrarse en flujos de revisión automática de capturas o documentación visual generada por otros sistemas.
- Asistencia en conocimiento profesional: la model card menciona Work360 como benchmark interno para flujos industriales y profesionales, lo que sugiere uso en tareas de conocimiento especializado.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y menciona los siguientes benchmarks: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 17,4 GB en safetensors, lo que da una referencia del tamaño de pesos en precisión de almacenamiento, pero no se especifica la VRAM necesaria por cuantización.
- GPU recomendadas: no disponible. La model card recomienda motores de serving dedicados (SGLang, vLLM, TokenSpeed) para cargas de producción o alto throughput.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed. La model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como el modelo insignia de la serie Qwen4, de arquitectura ultra-dispersa y orientado a aplicaciones agénticas de largo horizonte, pero no ofrece una comparativa directa de parámetros, contexto ni rendimiento con Qwen4-35B-A3B.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-V-CORE-L1 | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo de lenguaje, existe riesgo inherente de alucinación, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto es de 1.048.576 tokens nativos, pero no se especifican los idiomas soportados ni posibles degradaciones en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: la model card advierte que la eficiencia y el throughput varían significativamente entre frameworks y recomienda versiones recientes de SGLang, vLLM o TokenSpeed para cargas de producción. El modelo se distribuye como artefactos de pesos y configuración para Transformers; no se detallan cuantizaciones oficiales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es UniversalMetricMismatch, no el equipo oficial de Qwen; la model card referencia la familia Qwen4 y Qwen Cloud, pero no se confirma en la información disponible la relación oficial del repositorio con Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen4-35B-A3B-V-CORE-L1
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang cookbook: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM recipe: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
