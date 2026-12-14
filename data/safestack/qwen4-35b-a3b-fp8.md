# safestack/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba. Esta variante concreta ha sido publicada por el usuario safestack en Hugging Face y mantiene la licencia Apache 2.0 del modelo base. El modelo emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token.

La relevancia de este modelo radica en su eficiencia: aunque el total de parámetros del modelo de lenguaje es de 35B, solo se activan 3B por token, a lo que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP). El contexto nativo alcanza 1.048.576 tokens, lo que lo posiciona para aplicaciones agénticas de largo horizonte y procesamiento de documentos extensos. La cuantización FP8 reduce el peso en disco y memoria respecto a los pesos originales, manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

El pipeline declarado es image-text-to-text, lo que confirma capacidades de visión además de generación de texto. La model card destaca mejoras en eficiencia de tokens, capacidades agénticas sostenidas y generación de código para entregables visuales como frontend, modelado 3D y desarrollo de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 35B en el modelo de lenguaje + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 pesos completos según metadatos del Hub) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo se construye sobre un transformer causal con encoder de visión. El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de key compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (padded) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2. El bloque MoE contiene 256 expertos con dimensión intermedia 512, y el residual con compuerta tiene 4 ramas con rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales.

El entrenamiento incluye fases de preentrenamiento y postentrenamiento. La model card no detalla el número exacto de tokens, la composición del dataset ni si se aplicaron RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovación técnica principal es la combinación de atención lineal y dispersa, que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El MTP permite decodificación especulativa interna para aumentar el throughput.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el vision encoder integrado.
- Generación de código, incluido código para entregables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles claramente diferenciados.
- Soporte de tool calling y function calling a través de los frameworks de servicio compatibles (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud, que incluye herramientas integradas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables (mencionado en la model card como "thinking" y "effort levels").

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens, manteniendo coherencia en sesiones largas sin truncar contexto.
- Generación de código en producción: su soporte de tool calling y su capacidad para frontend y desarrollo de videojuegos lo hacen adecuado para pipelines de CI/CD que generan y validan código, con integración en vLLM o SGLang para alto throughput.
- Agentes autónomos de largo horizonte: tareas que requieren decenas de pasos, como investigación documental, automatización de flujos de trabajo o gestión de incidencias, se benefician de la eficiencia de tokens y del contexto nativo de un millón de tokens.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos con figuras y tablas pueden procesarse en una sola pasada gracias a la combinación de contexto largo y visión.
- Asistencia en desarrollo de videojuegos y 3D: generación de scripts, shaders y lógica de juego con herramientas profesionales, aprovechando la mejora declarada en entregables creativos.
- Despliegue autoalojado en infraestructura propia: la cuantización FP8 y la activación de solo 3B parámetros por token permiten servir el modelo en GPUs de gama alta con menor huella de memoria que los pesos originales, usando SGLang, vLLM o TokenSpeed.
- Procesamiento de imágenes y texto en pipelines de accesibilidad: descripción de imágenes, extracción de información de capturas y generación de texto alternativo en flujos automatizados.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y menciona evaluaciones en Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se presentan cifras.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con cuantizaciones adicionales no disponibles en esta ficha, la huella podría reducirse.
- GPU recomendadas: H100, H200 o A100 de 80 GB para servir el modelo completo en FP8 con margen para caché KV; GPUs de 48 GB (L40S, RTX 6000 Ada) podrían ser viables con paralelización o cuantización adicional.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 completo; sería necesario recurrir a cuantizaciones más agresivas no documentadas en esta ficha.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también disponible vía API gestionada en Qwen Cloud con el nombre de modelo qwen4-35b-a3b.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B (base) | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base y con las referencias Qwen4-Max y Qwen3.8-Flash-Next, de las que no se detallan parámetros ni contexto. No se dispone de datos de benchmarks numéricos para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; como modelo entrenado con datos web, es probable que herede sesgos, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; debe evaluarse en el dominio de despliegue.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat de cuantización: esta variante FP8 puede presentar diferencias de calidad frente al modelo base; la model card no cuantifica la degradación.
- Caveat de producción: la eficiencia y el throughput dependen del framework; se recomienda usar versiones recientes de SGLang, vLLM o TokenSpeed y validar el comportamiento del módulo MTP actualizado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validación comunitaria de esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/safestack/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
