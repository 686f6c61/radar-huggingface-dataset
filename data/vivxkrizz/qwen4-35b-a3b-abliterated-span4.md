# vivxkrizz/Qwen4-35B-A3B-abliterated-span4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP). La variante aquí descrita, `vivxkrizz/Qwen4-35B-A3B-abliterated-span4`, es una modificación comunitaria del modelo oficial publicada por el usuario vivxkrizz, que aplica una técnica de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y una modificación denominada "span4".

El modelo oficial Qwen4-35B-A3B destaca por su ventana de contexto nativa de 1.048.576 tokens, conseguida mediante una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention). Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada.

La relevancia de esta ficha radica en que documenta una variante no oficial: los pesos derivan del modelo Qwen4-35B-A3B, pero las modificaciones de abliteration y span4 no están avaladas por el equipo original. El repositorio tiene 113,7 GB y fue creado el 9 de diciembre de 2026. No consta información sobre el proceso de modificación ni validación de calidad por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (según safetensors); 35B LM + 20B embeddings n-gram + 2B MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2. El MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos.

El modelo fue preentrenado y postentrenado por el equipo Qwen; la model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni especifica si se aplicó RLHF o DPO. La innovación principal es la ventana de contexto nativa de un millón de tokens con una huella de caché drásticamente reducida gracias a la atención lineal, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo o memoria. La variante `abliterated-span4` aplica sobre estos pesos una modificación de abliteration (supresión de direcciones de rechazo) y un ajuste denominado span4 cuyo alcance técnico no está documentado en la información disponible.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas sostenidas de productividad profesional.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados y thinking más conciso según la model card.
- Eficiencia de tokens mejorada: menos rondas de interacción por tarea.
- Compatibilidad con tool calling y function calling a través de frameworks de servicio (vLLM, SGLang, TokenSpeed).
- Capacidades multilingües: no disponible en detalle.
- La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que altera el comportamiento de seguridad.

## Casos de uso

- Análisis de repositorios completos: con un millón de tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas de arquitectura o refactorización sin trocear el código.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de capturas o mockups, aprovechando la entrada de imagen y la ventana larga para mantener coherencia entre ficheros.
- Agentes autónomos de productividad: ejecución de flujos de trabajo multi-paso con tool calling, donde la eficiencia de tokens reduce el coste por tarea completada.
- Atención al cliente con historial extenso: conversaciones multi-turno con contexto de cientos de miles de tokens que preservan el historial completo del cliente.
- Procesamiento de documentación técnica extensa: resumen y extracción de datos de manuales, normativas o contratos de gran volumen en una sola pasada.
- Modelado 3D y desarrollo de juegos: asistencia en la generación de scripts y activos para herramientas profesionales, según las capacidades declaradas por el autor original.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, útil en entornos controlados de evaluación.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) citados de Artificial Analysis y del leaderboard de Mercor, pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible para la variante abliterated-span4.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original: los pesos safetensors suman 113,7 GB, por lo que se requiere al menos ~114 GB de VRAM solo para pesos, más caché KV y overhead.
- Cuantización: no se ofrecen ficheros GGUF en el repositorio; para desplegar en hardware menor habría que cuantizar los safetensors a 8 o 4 bits, reduciendo el requisito a aproximadamente 57 GB o 28 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: para precisión original, múltiples A100 80 GB o H100 80 GB; con cuantización 4 bits podría intentarse en una RTX 4090 de 24 GB, aunque el contexto de un millón de tokens eleva mucho la memoria de caché.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card del modelo original.
- Latencia y throughput: no disponible; la arquitectura híbrida de atención lineal y dispersa está diseñada para reducir la huella de caché y acelerar la inferencia en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B / 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-abliterated-span4 (este) | 56,8B en safetensors / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (comunidad) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que puede producir respuestas ante solicitudes que el modelo oficial rechazaría; no es apta para entornos de producción sin filtros externos.
- El proceso de abliteration y el ajuste span4 no están documentados; se desconoce el impacto sobre la calidad, la coherencia y la estabilidad del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado para esta variante.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está verificado.
- El repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece al equipo Qwen y las modificaciones comunitarias no cuentan con su aval.
- El tamaño real de los safetensors (56,8B parámetros) incluye los embeddings n-gram y el módulo MTP, lo que puede confundir respecto a los 35B declarados en la model card.
- No se ofrecen cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en hardware de consumo.
- La fecha de creación (diciembre de 2026) y la ausencia de documentación adicional impiden verificar la procedencia exacta de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/vivxkrizz/Qwen4-35B-A3B-abliterated-span4
- Qwen Cloud (modelo oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
