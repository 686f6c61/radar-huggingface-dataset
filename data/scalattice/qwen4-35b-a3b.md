# Scalattice/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por Scalattice bajo la arquitectura Qwen4, una evolución de la familia Qwen que combina atención lineal y atención dispersa para lograr eficiencia en secuencias largas. El modelo emplea una arquitectura Mixture of Experts (MoE) con 35B de parámetros totales y 3B activos por token, a los que se suman 20B de embeddings n-gram y 2B de módulos MTP (Multi-Token Prediction). El repositorio de Hugging Face contiene los pesos en formato Transformers y suma 56.823.261.843 parámetros reales según los safetensors.

La propuesta principal del modelo es un contexto nativo de 1.048.576 tokens (1M) con una huella de caché reducida gracias al diseño híbrido de atención, orientado a aplicaciones agénticas de largo horizonte y flujos de trabajo profesionales sostenidos. Incluye un codificador de visión, lo que lo habilita para tareas image-text-to-text, y está pensado para despliegue tanto en infraestructura propia (vLLM, SGLang, TokenSpeed) como mediante la API de Qwen Cloud.

La relevancia del modelo radica en su relación entre capacidad y coste de inferencia: al activar solo 3B de parámetros por token dentro de un MoE de 35B, el coste computacional por paso se mantiene bajo mientras se preserva una capacidad de representación amplia, algo especialmente útil para agentes que encadenan muchas interacciones y necesitan contexto extenso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de visión |
| Parámetros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128, mientras que la Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 clave compartida) con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es 248320 (con padding). El MoE cuenta con 256 expertos, 8 enrutados activos más 1 compartido, y dimensión intermedia de experto 512. Incorpora además un residual con puerta de 4 ramas y rango de cuello de botella 256, y un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, con una capa MTP entrenada con múltiples pasos para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento diferenciados.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas sostenidas: ejecución de tareas de múltiples pasos y flujos de trabajo profesionales prolongados.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed) y con Transformers.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de largo horizonte: el contexto nativo de 1M tokens y el bajo coste por token (3B activos) permiten mantener estado de tarea y trazas de herramientas durante sesiones prolongadas sin recompresión agresiva.
- Desarrollo frontend asistido: el modelo puede generar y revisar componentes de interfaz a partir de descripciones textuales o capturas de pantalla, aprovechando su codificador de visión y su especialización declarada en entregables visuales.
- Modelado 3D y prototipado de videojuegos: adecuado para pipelines donde el modelo interpreta especificaciones e imágenes de referencia y produce código de escena o scripts de herramienta.
- Análisis de documentos extensos con imágenes: informes, planos o capturas que requieren correlacionar texto e imagen dentro de una ventana de 1M tokens.
- Asistente de conocimiento profesional: tareas de investigación y síntesis con múltiples rondas de consulta, donde la eficiencia de tokens reduce el coste total de finalización.
- Automatización de flujos con herramientas: integrable en orquestadores que requieran razonamiento multi-paso y llamadas a APIs, con despliegue en vLLM o SGLang para alto throughput.
- Despliegue autoalojado en infraestructura propia: al ser Apache 2.0 y estar disponible en safetensors, puede servirse en clústeres con GPU de datacenter sin dependencia de la API.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y referencias a evaluaciones externas (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no se proporcionan los valores numéricos en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de orden de magnitud, los pesos en safetensors ocupan 113,7 GB en el repositorio, por lo que la inferencia en precisión completa requiere varios aceleradores; la cuantización a 8 o 4 bits reduciría sustancialmente ese requisito, pero no se documentan formatos soportados.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, se orienta a GPU de datacenter (A100, H100 o equivalentes) para servicio en producción.
- ¿Cabe en GPU de consumo? No disponible. Con 56,8B parámetros totales y 113,7 GB de pesos, no es viable en una GPU de consumo en precisión completa.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face + Qwen Cloud |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran escala, es esperable en tareas de conocimiento factual, pero no hay evaluación publicada en la documentación.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe fuera de los idiomas no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del servicio Qwen Cloud si se usa la API gestionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card no detalla cuantizaciones soportadas ni requisitos de hardware, lo que complica la planificación de producción.
- La fecha de creación del repositorio (2026-12-04) y la referencia a versiones de benchmarks como Terminal Bench 4.1 deben tratarse con cautela hasta confirmar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/Scalattice/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
