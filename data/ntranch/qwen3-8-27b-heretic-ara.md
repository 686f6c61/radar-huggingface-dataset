# NTRanch/Qwen3.8-27B-heretic-ara

## Resumen

Qwen3.8-27B-heretic-ara es una variante "abliterada" (decensurada) del modelo Qwen3.8-27B, publicado por el colectivo heretic-org y replicado en el repositorio NTRanch bajo la regla de espejo público del estate. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo denso de 27.356.728.560 parámetros (27B) con arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention), e incluye un codificador de visión nativo. La modificación heretic elimina los comportamientos de rechazo mediante la técnica Arbitrary-Rank Ablation (ARA) aplicada con la herramienta Heretic v1.2.0 (fork personalizado de timrohrbaugh).

El interés de esta ficha radica en dos frentes. Por un lado, documenta un modelo de la familia Qwen3.8 con contexto nativo de 262.144 tokens extensible hasta 1.000.000, capacidades de visión-lenguaje (imágenes y vídeos de hasta una hora), control flexible del modo de razonamiento y soporte de Multi-Token Prediction (MTP). Por otro, describe una intervención de ablación quirúrgica que reduce los rechazos de 99/100 a 0/100 con una divergencia KL de 0.0535 respecto al modelo original, un equilibrio relevante para quien evalúe el coste de la decensura en tareas de producción.

La relevancia práctica está en que combina un modelo base compacto y desplegable (dense, 27B, compatible con Transformers, vLLM, SGLang y TokenSpeed) con una modificación que altera su comportamiento de seguridad. Esto lo hace útil para investigación sobre alineación y para aplicaciones donde los rechazos del modelo base resultan un obstáculo, pero exige una evaluación cuidadosa de riesgos antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet (atención lineal) + Gated Attention; 64 capas en layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 27.356.728.560 (27B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.000.000 |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, presumiblemente BF16 por el tamaño del repo de 55,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (salidas del modelo); la herramienta Heretic es AGPL-3.0 y esa licencia afecta solo a la herramienta, no a los pesos |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas con dimensión oculta de 5120 y embedding de 248.320 tokens (con padding). El layout alterna bloques de Gated DeltaNet —atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128— con capas de Gated Attention clásica (24 cabezas Q, 4 KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La FFN tiene dimensión intermedia de 17.408. Se entrenó con Multi-Token Prediction (MTP) en varios pasos, lo que permite decodificación especulativa nativa. El modelo es nativo visión-lenguaje e incorpora un codificador de visión para imágenes y vídeo.

El proceso de ablación heretic aplica ARA (Arbitrary-Rank Ablation) sobre las capas 26 a 56 (start_layer_index 26, end_layer_index 56) con los pesos preserve_good_behavior_weight 0.9432, steer_bad_behavior_weight 0.0009, overcorrect_relative_weight 0.5038 y neighbor_count 10. El resultado declarado es una reducción de rechazos de 99/100 a 0/100 con KL divergence de 0.0535 frente al original. No se detalla la composición del dataset de preentrenamiento ni si hubo RLHF/DPO en el modelo base más allá de indicar que pasó por pre-training y post-training; el modo de razonamiento se controla mediante `reasoning_effort`, `preserve_thinking` y desactivación por petición.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y controlable por petición.
- Razonamiento de profundidad ajustable mediante el parámetro `reasoning_effort`.
- Retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Comprensión de imágenes y vídeo nativa (visión-lenguaje), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Codificación y tareas de trabajo profesional y de investigación, con mejoras declaradas frente a Qwen3.5/3.6.
- Ejecución de agentes autónomos y tareas de horizonte largo, con mejor manejo del feedback del entorno.
- Soporte de tool calling / function calling y compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no disponible el detalle de idiomas en la información proporcionada.
- Decodificación especulativa nativa gracias al entrenamiento con MTP.
- Comportamiento decensurado: ausencia de rechazos en las pruebas del autor (0/100).

## Casos de uso

- Investigación sobre alineación y decensura: el modelo sirve para estudiar el efecto de la ablación ARA comparando respuestas con el Qwen3.8-27B original, usando la KL divergence de 0.0535 como métrica de deriva.
- Atención al cliente automatizada: la ventana de 262.144 tokens nativos permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar contexto.
- Análisis de documentos y vídeo: el codificador de visión nativo permite procesar diagramas STEM, documentos escaneados y vídeos de hasta una hora en un único pipeline.
- Generación de código en producción: el soporte de tool calling y la compatibilidad con vLLM, SGLang y TokenSpeed facilitan su integración en pipelines de CI/CD y asistentes de código.
- Agentes autónomos de horizonte largo: la planificación autónoma y el manejo de feedback del entorno lo hacen adecuado para tareas multi-paso que requieren completarse de extremo a extremo.
- Procesamiento por lotes de contenido sin restricciones de rechazo: en escenarios de moderación, red teaming o generación creativa donde los rechazos del modelo base interrumpen el flujo, la variante heretic evita las negativas.
- Despliegue en infraestructura propia: al ser denso de 27B y compatible con Transformers, vLLM y SGLang, puede servirse en una sola GPU de 80 GB o en configuraciones multi-GPU consumer con cuantización.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de texto del modelo base Qwen3.8-27B, pero en la información proporcionada solo se ha conservado el encabezado de la tabla y no los valores numéricos. Los únicos datos cuantitativos disponibles son los de la ablación:

| Métrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| KL divergence | 0.0535 | 0 (por definición) |
| Rechazos | 0/100 | 99/100 |

No se han publicado en la información disponible los resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB; en 4 bits: en torno a 15-18 GB (estimación a partir del número de parámetros, no confirmada en la información proporcionada).
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 con contexto completo; RTX 4090 (24 GB) solo con cuantización agresiva y contexto reducido.
- Cabe en GPU consumer (RTX 4090, RTX 3090) únicamente con cuantización de 4-8 bits y ventanas de contexto moderadas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed (según la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-ara | 27B denso | 262.144 (ext. 1M) | Sí | Apache-2.0 | Decensurado, 0/100 rechazos, KL 0.0535 |
| Qwen3.8-27B (original) | 27B denso | 262.144 (ext. 1M) | Sí | Apache-2.0 | Base sin ablación, 99/100 rechazos |
| Qwen3.5 / Qwen3.6 (series previas) | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | Generaciones anteriores; el modelo declara mejoras frente a ellas |

No se dispone en la información proporcionada de datos de benchmarks numéricos para comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- La ablación elimina los rechazos de forma deliberada; el modelo puede generar contenido dañino, sesgado o inapropiado sin filtros, lo que exige moderación externa en producción.
- La KL divergence de 0.0535 indica una deriva medible respecto al modelo original; puede haber degradación sutil en tareas de razonamiento o fidelidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- La licencia Apache-2.0 cubre los pesos y salidas, pero la herramienta Heretic es AGPL-3.0; si se redistribuye o modifica la herramienta, aplican obligaciones de copyleft sobre la herramienta, no sobre los pesos.
- Repositorio espejo con 0 descargas y 0 likes: no hay evidencia de validación comunitaria ni de reproducibilidad independiente de las métricas declaradas.
- El modelo base Qwen3.8-27B tiene fecha de creación 2026-12-11 en el repositorio; verificar la vigencia y procedencia antes de usarlo en entornos regulados.
- El uso comercial está permitido por la licencia, pero la ausencia de rechazos puede incumplir políticas de plataformas o requisitos legales sectoriales; evaluar caso por caso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen3.8-27B-heretic-ara
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Método ARA (PR): https://github.com/p-e-w/heretic/pull/211
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
