# yxg1/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Forma parte de la serie abierta Qwen4, que hereda la arquitectura presentada con Qwen3.8-Flash-Next y las técnicas de entrenamiento del modelo insignia Qwen4-Max. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un Mixture of Experts de 256 expertos, lo que le permite activar solo 3B de parámetros por token pese a contar con 35B en el modelo de lenguaje.

La propuesta central del modelo es la eficiencia en secuencias largas y en tareas agénticas de horizonte prolongado. Gracias a la atención lineal y a la atención dispersa con un presupuesto de 2048 tokens, el modelo ofrece una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida. Además incorpora embeddings de n-gram (bigramas y trigramas en la capa 2) y un módulo de predicción multi-token (MTP) que acelera la generación.

El modelo está orientado a cargas de trabajo profesionales: flujos de trabajo de conocimiento, desarrollo frontend, modelado 3D, desarrollo de videojuegos y automatización con herramientas. Se distribuye en formato Transformers y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. El repositorio ocupa 113,7 GB y el recuento real de parámetros en safetensors es de 56.823.261.843, cifra que incluye los 35B del modelo de lenguaje, los 20B de embeddings de n-gram y los 2B del módulo MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings de n-gram |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es de 2048. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incorpora además un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y una tabla de embeddings de n-gram de 10.000.000 de entradas (bigramas y trigramas) aplicada en la capa 2, que mejora la calidad sin coste adicional de cómputo ni de memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El vocabulario de entrada y salida es de 248.320 entradas (con padding). El entrenamiento comprende fases de preentrenamiento y postentrenamiento; no se detallan en la información disponible el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión (pipeline image-text-to-text).
- Procesamiento de imágenes y texto combinados, incluyendo tareas de gráficos y documentos visuales (el benchmark ChartoGraphy se evalúa con min_pixels de 4096×32×32).
- Capacidades agénticas de horizonte largo: el modelo está diseñado para tareas sostenidas de entrega prolongada, con menor número de rondas de interacción.
- Uso de herramientas y razonamiento multi-paso, con modos de esfuerzo de razonamiento claramente separados y pensamiento más conciso.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Contexto extremadamente largo (1M tokens) con caché reducida gracias a la atención lineal.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes de trabajo del conocimiento con documentos extensos: la ventana nativa de 1.048.576 tokens permite cargar contratos, informes o bases de código completas sin fragmentación, y la atención lineal mantiene baja la memoria de caché durante sesiones largas.
- Desarrollo frontend asistido: el modelo puede generar y refactorizar interfaces a partir de descripciones y capturas de pantalla, apoyándose en el codificador de visión y en su capacidad de seguir instrucciones multi-paso.
- Automatización de flujos agénticos: con soporte de tool calling y razonamiento multi-paso, encaja en pipelines que encadenan llamadas a APIs, lectura de resultados y corrección de errores en varias rondas.
- Análisis de documentos visuales: extracción y razonamiento sobre gráficos, tablas e infografías en tareas de auditoría o generación de informes, aprovechando el pipeline image-text-to-text.
- Modelado 3D y desarrollo de videojuegos: generación de scripts y assets descritos en lenguaje natural dentro de herramientas profesionales, un escenario que el modelo declara cubrir explícitamente.
- Despliegue autoalojado de bajo coste: al activar solo 3B de parámetros por token, puede servirse con vLLM, SGLang o TokenSpeed en infraestructura moderada para cargas internas de la organización.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso e imágenes adjuntas (capturas, facturas) gracias a la ventana de 1M tokens y a la entrada multimodal.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) citados de Artificial Analysis y del leaderboard de Mercor, pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56,8B parámetros totales en safetensors ocupan 113,7 GB en precisión de entrenamiento; en cuantizaciones de 8 bits o 4 bits el peso se reduciría aproximadamente a la mitad y a un cuarto, pero no se confirman formatos cuantizados publicados.
- GPU recomendadas: no disponible en la información proporcionada. El modelo declara compatibilidad con vLLM, SGLang, TokenSpeed y Transformers, lo que sugiere despliegue en GPU de centro de datos, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. El tamaño total del repositorio (113,7 GB) y la ausencia de cuantizaciones publicadas hacen improbable un despliegue en GPU de consumo sin cuantización adicional.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; también existe servicio gestionado vía Qwen Cloud con el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max (modelo insignia de la misma serie, ultra-disperso y orientado a aplicaciones agénticas de horizonte largo) y Qwen3.8-Flash-Next (predecesor arquitectónico), pero no ofrece especificaciones comparables de parámetros, contexto ni rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | No disponible como pesos abiertos según la información |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como modelo entrenado con datos web, es previsible que herede sesgos de esos datos, pero no hay confirmación oficial.
- Riesgo de alucinación: no se cuantifica en la model card; debe asumirse el riesgo habitual de los modelos generativos, especialmente en tareas de horizonte largo donde los errores pueden acumularse entre rondas.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingüe sin evaluación previa.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, el rendimiento efectivo en el extremo superior no está cuantificado en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes de terceros y del servicio Qwen Cloud si se usa la API gestionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- El recuento real de parámetros (56,8B) difiere del nombre comercial (35B) porque incluye embeddings de n-gram y MTP; los requisitos de memoria deben calcularse sobre el total, no sobre los 35B.
- La actualización del módulo MTP del 7 de diciembre de 2026 cambia el comportamiento de generación; conviene fijar la versión de los pesos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yxg1/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información original)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
