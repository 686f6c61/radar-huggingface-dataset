# oscar58785548/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el usuario oscar58785548 en Hugging Face bajo licencia Apache 2.0. Según la model card, se trata de un modelo de la familia Qwen4 con arquitectura híbrida de atención lineal y atención dispersa, diseñado para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.048.576 tokens. Combina una arquitectura MoE (Mixture of Experts) con 35B de parámetros totales y 3B activos, a los que se suman 20B de embeddings n-gram y 2B de un módulo MTP (Multi-Token Prediction).

El modelo resuelve el problema de ejecutar tareas agénticas de largo horizonte con coste reducido: la atención lineal Gated DeltaNet y la atención dispersa Qwen Sparse Attention reducen la huella de caché KV y aceleran la inferencia en contextos extensos. La incorporación de embeddings n-gram mejora la calidad sin incrementar el cómputo ni la memoria del acelerador. Está pensado para despliegue autoalojado y también se ofrece vía API gestionada (Qwen Cloud).

Es relevante ahora porque la model card lo presenta como parte de la serie abierta Qwen4, que traslada avances de la variante insignia Qwen4-Max a un modelo de tamaño medio con licencia permisiva. No obstante, el repositorio tiene cero descargas y cero likes, y los datos de parámetros reales de safetensors (56.823.261.843) no coinciden con los 35B declarados en la model card, lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B declarados en model card; 56.823.261.843 según safetensors (incluye 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión. El layout oculto se organiza en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE), con 40 capas en total. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048 y el embedding de tokens es 248.320 (con padding).

El componente MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Se añaden embeddings n-gram de 10 millones de bigramas y trigramas en la capa 2, un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos. La model card indica que el modelo pasa por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa más allá del MTP.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, orientado a tareas agénticas sostenidas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, según la orientación a agentes y la mención de herramientas integradas en la API oficial.
- Razonamiento multi-paso y ejecución de tareas con múltiples rondas de interacción, con niveles de esfuerzo de pensamiento separados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking) con niveles de esfuerzo, según la model card; no se detalla el etiquetado concreto.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto puede mantener conversaciones multi-turno muy largas y recuperar historial completo sin truncar, reduciendo la pérdida de información en hilos extensos.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para generar parches, ejecutar pruebas y corregir errores en varias rondas con menor coste por tarea.
- Agentes autónomos de larga duración: su diseño para tareas de largo horizonte y su contexto nativo lo hacen adecuado para flujos que encadenan decenas de pasos con estado persistente.
- Desarrollo frontend y creativo: el codificador de visión y la orientación a entregables visuales permiten generar y revisar interfaces a partir de bocetos o capturas.
- Modelado 3D y videojuegos: puede asistir en la generación de scripts y assets para herramientas profesionales, aprovechando el contexto largo para mantener coherencia entre archivos.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, planos o capturas junto con texto largo en una sola ventana.
- Despliegue autoalojado eficiente: con solo 3B de parámetros activos y atención lineal, es viable en infraestructura propia para equipos que no quieren depender de API externa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823.261.843 parámetros en safetensors, los pesos en precisión completa superan los 100 GB, por lo que la cuantización es necesaria para hardware de consumo.
- GPU recomendadas: no especificadas en la model card; por tamaño, se orienta a GPU de centro de datos (A100, H100) para pesos sin cuantizar.
- Cabe en GPU de consumo: no disponible; requeriría cuantización agresiva y no hay datos publicados al respecto.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles; la model card afirma mejoras de eficiencia por la atención lineal y el MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen |

No se dispone de datos de rendimiento comparativo numérico entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes, y el autor (oscar58785548) no coincide con el organismo oficial de Qwen, por lo que la procedencia de los pesos debe verificarse antes de usarlos en producción.
- Existe una discrepancia entre los 35B declarados en la model card y los 56.823.261.843 parámetros de safetensors; parte de la diferencia se explica por los 20B de embeddings n-gram y 2B de MTP, pero conviene confirmarlo.
- La model card incluye un banner publicitario de un servicio de terceros (ablitmodels.com), lo que sugiere posible contenido promocional ajeno al modelo.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero al no haber verificación oficial de los pesos, la responsabilidad legal recae en el usuario.
- El contexto de 1M tokens puede implicar costes de memoria y latencia no cuantificados en la información disponible.
- No hay datos de benchmarks numéricos ni de cuantizaciones soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/oscar58785548/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Banner de terceros: https://ablitmodels.com
