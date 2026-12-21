# rohits87/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (image-text-to-text) de la serie Qwen4, publicado en el Hub bajo la cuenta `rohits87` con licencia Apache 2.0. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales con 3.000 millones activos, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction), lo que da un total de pesos en el Hub de 56.823.261.843 parámetros. El repositorio ocupa 113,7 GB e incluye un codificador de visión.

Su relevancia radica en la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché muy reducida. Está orientado a cargas agénticas de largo horizonte, generación de código para entregables visuales y creativos, y despliegue autoalojado eficiente. La model card indica compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal con codificador de visión: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), 40 capas |
| Parametros totales | 35B (MoE) + 20B n-gram embedding + 2B MTP; 56.823.261.843 parámetros en pesos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers) |

Datos adicionales de arquitectura: dimensión oculta 2048; token embedding 248320 (padded); n-gram embedding de 10.000.000 (bigramas/trigramas en la capa 2); Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Qwen Sparse Attention con 16 cabezas Q y 2 KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), presupuesto de 512 bloques o 2048 tokens; MoE con 256 expertos, 8 enrutados + 1 compartido, dimensión intermedia de experto 512; Gated Residual con 4 ramas y rango de cuello de botella 256; MTP de 1 capa entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal) con bloques de Qwen Sparse Attention (atención dispersa con indexador MQA), intercalados con capas MoE. El patrón de repetición es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), lo que da 40 capas en total. Esta combinación reduce drásticamente la huella de la caché KV y acelera la inferencia en secuencias largas, permitiendo el contexto nativo de 1.048.576 tokens. Los embeddings n-gram (bigramas y trigramas en la capa 2) mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa para acelerar la generación.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para mejorar la velocidad de generación, manteniendo sin cambios los pesos del modelo principal. El modelo incluye un codificador de visión para entrada image-text-to-text.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1.048.576 tokens nativos).
- Entrada multimodal image-text-to-text mediante codificador de visión.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas, flujos de trabajo de conocimiento profesional y automatización multi-paso.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con separación clara entre niveles.
- Decodificación especulativa mediante módulo MTP (1 capa, entrenado con múltiples pasos).
- Compatibilidad con motores de servicio de producción: Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de herramientas integradas en la oferta gestionada Qwen Cloud (modelo `qwen4-35b-a3b`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones extensas gracias a su contexto de 1.048.576 tokens y a la reducción de la caché KV de la arquitectura híbrida, lo que lo hace adecuado para flujos de trabajo profesionales sostenidos.
- Desarrollo frontend y generación de código para entregables visuales: con capacidades de visión y generación de código, puede interpretar capturas o diseños y producir código de interfaz, además de integrarse en pipelines con herramientas profesionales.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo está entrenado para trabajar con software y herramientas profesionales en estos dominios, usando razonamiento multi-paso y tool calling.
- Automatización de flujos de trabajo de conocimiento: la model card cita benchmarks propios de flujos industriales y profesionales (Work360, AutomationBench-AA), lo que indica orientación a tareas de oficina y procesos empresariales automatizados.
- Procesamiento de documentos e imágenes de gran extensión: la ventana de 1M tokens permite ingerir documentos completos junto con imágenes en una sola pasada, útil para análisis de informes, contratos o expedientes.
- Despliegue autoalojado de bajo coste: con 3B parámetros activos y soporte en vLLM, SGLang y TokenSpeed, es viable servir el modelo en infraestructura propia para cargas de alta concurrencia con menor coste por token.
- Evaluación de agentes en entornos de terminal y automatización: los benchmarks citados (Terminal Bench 4.1, APEX-Agents v1.1) sugieren uso en entornos de ejecución de comandos y agentes autónomos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numéricos en texto. Los benchmarks citados en las notas al pie son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis); APEX-Agents v1.1 (fuente: leaderboard de Mercor); Work360 (benchmark interno de Qwen para flujos industriales y profesionales); y ChartoGraphy (con min_pixels configurado a 4096×32×32).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el repositorio de pesos ocupa 113,7 GB en safetensors, pero al ser un MoE con 3B parámetros activos el consumo real depende de la cuantización y del framework.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto rendimiento). La model card menciona el cookbook de SGLang para Qwen4-35B-A3B.
- Latencia y throughput estimados: no disponible en la información proporcionada. La model card indica que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | apache-2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie, ultra-disperso y orientado a aplicaciones agénticas de largo horizonte, y Qwen3.8-Flash-Next como la referencia previa de la que la comunidad adoptó la arquitectura Qwen4. No se proporcionan datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la información disponible; como todo modelo de lenguaje generativo, requiere validación en producción.
- Limitaciones de contexto o idioma: la longitud de contexto nativa es de 1.048.576 tokens, pero no se especifican límites por idioma ni cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; conviene revisar los términos completos antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado bajo la cuenta `rohits87` y no bajo una cuenta oficial de Qwen; verificar la procedencia y la integridad de los pesos antes de usarlo en producción.
- La model card no detalla datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo y seguridad.
- El módulo MTP se actualizó el 7 de diciembre de 2026; los pesos principales no cambiaron, pero los resultados de velocidad pueden diferir entre versiones del framework.
- La cuantización disponible no está documentada; el despliegue en hardware limitado requerirá validar cuantizaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohits87/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
