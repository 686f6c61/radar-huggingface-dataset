# Rynnesy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio de Hugging Face `Rynnesy/Qwen4-35B-A3B` bajo licencia Apache 2.0. Emplea la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido de 40 capas, y un bloque de mezcla de expertos (MoE) con 256 expertos, de los que se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de n-gram embedding y 2.000 millones del módulo de predicción multi-token (MTP).

La propuesta de valor es la eficiencia en secuencias largas: la combinación de atención lineal y dispersa reduce la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas agénticas de largo horizonte y a tareas de conocimiento profesional, con mejoras declaradas en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso).

El repositorio ocupa 113,7 GB y los metadatos del Hub informan de 56.823.261.843 parámetros totales en los pesos. No consta información de idiomas soportados en los metadatos ni descargas o likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE; 40 capas con layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parámetros totales | 35B en el LM (3B activos) + 20B de n-gram embedding + 2B de MTP; 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

Otras especificaciones declaradas: dimensión oculta 2048; embedding de tokens 248.320 (con padding); embedding de n-gramas de 10.000.000 (bigramas/trigramas en la capa 2); Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Qwen Sparse Attention con 16 cabezas de Q y 2 de KV, dimensión de cabeza 256, dimensión RoPE 64, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimensión 128, presupuesto de 512 bloques o 2048 tokens; MoE con dimensión intermedia de experto 512; Gated Residual con 4 ramas y rango de cuello de botella 256; MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión, entrenado en dos fases: preentrenamiento y postentrenamiento. La arquitectura Qwen4 sustituye la atención completa por un híbrido de atención lineal y atención dispersa. Cada bloque de 4 capas contiene tres pares Gated DeltaNet → MoE seguidos de un par Qwen Sparse Attention → MoE. La atención dispersa usa un indexador con MQA (4 cabezas de consulta, 1 de clave compartida) que selecciona un presupuesto de 512 bloques o 2048 tokens, lo que acota el coste de atención en secuencias de hasta 1.048.576 tokens.

El bloque MoE tiene 256 expertos con dimensión intermedia 512 y activa 8 expertos enrutados más 1 compartido. Se añaden n-gram embeddings (10 millones de bigramas y trigramas en la capa 2) para mejorar la calidad sin incrementar el coste de cómputo ni la memoria del acelerador, y un módulo MTP de una capa entrenado con múltiples pasos para acelerar la generación. El Gated Residual con 4 ramas y rango 256 actúa como mecanismo de mezcla adicional. La model card indica que el módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación, sin cambios en los pesos principales. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con niveles de esfuerzo de razonamiento diferenciados y más concisos que en generaciones anteriores.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y uso de herramientas.
- Eficiencia de tokens: menos rondas de interacción por tarea y razonamiento más breve por ronda.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y trazas de agente extensas.
- Compatibilidad con motores de servicio de producción (SGLang, vLLM, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante muchas iteraciones gracias a su contexto de 1.048.576 tokens y a su entrenamiento orientado a flujos de trabajo profesionales, reduciendo el número de rondas necesarias para completar una tarea.
- Atención al cliente automatizada: con una ventana de contexto de más de un millón de tokens, puede gestionar conversaciones multi-turno con historial extenso, documentación de producto y políticas internas sin truncar el contexto.
- Generación de código en producción: su soporte declarado de tool calling y su compatibilidad con vLLM y SGLang permiten integrarlo en pipelines de CI/CD para revisión de código, generación de pruebas y corrección automática de errores.
- Desarrollo frontend y de videojuegos asistido: la model card destaca mejoras en entregables visuales y creativos, por lo que encaja en flujos de generación de interfaces, escenas 3D y lógica de juego con herramientas profesionales.
- Análisis de documentos extensos con imagen: al combinar codificador de visión y contexto de 1M de tokens, puede procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Automatización de flujos de conocimiento profesional: la evaluación Work360 de la model card apunta a tareas industriales y de conocimiento; el modelo puede usarse como asistente de trabajo para extracción, resumen y generación de entregables.
- Despliegue local autoalojado: con 3B parámetros activos por token, es viable en infraestructura propia para equipos que necesitan privacidad de datos, siempre que se disponga de memoria suficiente para los pesos completos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio de Qwen) y ChartoGraphy (con `min_pixels` fijado a 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 113,7 GB en el repositorio (incluyendo n-gram embeddings y MTP). En precisión de 16 bits, los pesos del LM de 35B rondarían 70 GB, a los que se suman los 20B de n-gram embedding y los 2B de MTP; no se dispone de cifras oficiales de VRAM por cuantización.
- GPU recomendadas: no disponibles en la información proporcionada. Por volumen de pesos, el despliegue en precisión completa requiere GPUs de centro de datos con memoria agregada muy superior a 80 GB (por ejemplo, múltiples A100/H100), aunque no hay una recomendación oficial en la model card.
- GPU de consumo: no disponible. El tamaño total de pesos hace inviable un despliegue en una única GPU de consumo sin cuantización, y no se documentan recetas de cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; también la API gestionada Qwen Cloud. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de producción y alto throughput.
- Latencia y throughput: no disponibles. La model card señala que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Los modelos de referencia que menciona la propia model card son Qwen3.8-Flash-Next (generación anterior de la arquitectura Qwen4) y Qwen4-Max (modelo insignia de la serie, ultra-disperso y orientado a aplicaciones agénticas de largo horizonte), pero no se ofrecen parámetros, contexto ni resultados de benchmarks de esos modelos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; como en cualquier LM, existe riesgo en tareas factuales y debe validarse en producción.
- Idiomas soportados: no disponibles en los metadatos ni en la model card, por lo que no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se indican restricciones adicionales.
- El repositorio pertenece al usuario `Rynnesy`, no a la organización oficial de Qwen, aunque la model card referencia recursos oficiales de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El módulo MTP se actualizó el 7 de diciembre de 2026; la model card afirma que los pesos principales no cambiaron, pero no se aporta verificación independiente.
- No se documentan recetas de cuantización, lo que dificulta el despliegue en hardware limitado.
- El tamaño del repositorio (113,7 GB) y la inclusión de 20B parámetros de n-gram embedding implican requisitos de memoria y almacenamiento elevados.
- Los resultados de benchmarks solo están disponibles como imagen, sin valores numéricos verificables en texto.

## Enlaces

- Hugging Face: https://huggingface.co/Rynnesy/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
