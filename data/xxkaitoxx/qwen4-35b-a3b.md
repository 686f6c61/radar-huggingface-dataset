# XxKaitoxX/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador XxKaitoxX/Qwen4-35B-A3B en Hugging Face, con licencia Apache 2.0. Según la model card, se trata de un modelo de la familia Qwen4 de Alibaba (Qwen), con arquitectura híbrida de atención lineal y atención dispersa, y una ventana de contexto nativa de 1.048.576 tokens. El nombre indica 35.000 millones de parámetros totales con 3.000 millones activos por token, más 20.000 millones de embeddings n-gram y 2.000 millones del módulo MTP, lo que arroja los 56.823.261.843 parámetros reales que reporta el fichero de safetensors.

El modelo está diseñado para inferencia eficiente en despliegues autoalojados y para aplicaciones agénticas de horizonte largo. Combina 256 expertos con 8 enrutados más 1 compartido por token, atención Gated DeltaNet y un mecanismo de atención dispersa propietario (Qwen Sparse Attention) con un presupuesto de 2048 tokens, además de un codificador de visión que lo habilita para tareas image-text-to-text.

Es relevante ahora porque, según la model card, representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, con mejoras en eficiencia de tokens, capacidades agénticas sostenidas y generación de código visual (frontend, modelado 3D, desarrollo de videojuegos). El repositorio tiene 113,7 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). El bloque de lenguaje tiene 40 capas con una disposición de 10 repeticiones de 3 bloques (Gated DeltaNet → MoE) seguidos de 1 bloque (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con embedding de tokens de 248.320 (con padding) y un embedding n-gram de 10.000.000 bigramas/trigramas en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, con ventana nativa de más de un millón de tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Capacidades agénticas sostenidas: la model card menciona mejoras en tareas de "horizonte largo" y flujos de trabajo profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con tool calling y function calling a través de la API oficial de Qwen Cloud (herramientas integradas), aunque la model card no detalla el soporte nativo en pesos.
- Despliegue compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Modo de razonamiento con etiquetas think (mencionado en la model card como niveles de esfuerzo).

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo entero y responder preguntas sobre dependencias, arquitectura o deuda técnica sin trocear el código.
- Desarrollo frontend asistido: genera componentes, maquetación y estilos a partir de capturas de pantalla o bocetos, aprovechando el codificador de visión y la ventana de contexto larga para mantener la coherencia entre ficheros.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, extracción de datos, generación de informes) se benefician del contexto de un millón de tokens y de la reducción de rondas de interacción declarada.
- Atención al cliente multi-turno: el contexto nativo permite arrastrar todo el historial de una conversación y documentación de producto sin resumir, reduciendo pérdida de información.
- Procesamiento de documentos extensos con imágenes: contratos, informes anuales o manuales técnicos con gráficos se pueden analizar en una sola pasada gracias al pipeline image-text-to-text.
- Generación de código en producción: integrable en pipelines de CI/CD mediante vLLM o SGLang para revisión automática de pull requests, generación de tests y documentación.
- Modelado 3D y prototipado de videojuegos: la model card destaca capacidades para software profesional y herramientas de creación visual.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado y no se reproducen aquí para no inventar datos.

No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, con 56.823 millones de parámetros totales, en FP16 se necesitarían aproximadamente 113 GB solo para pesos, lo que exige múltiples GPU. En cuantizaciones de 4 bits podría reducirse a unos 28-30 GB, aunque el fabricante no publica cifras oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en FP16 requiere nodos multi-GPU (A100 80GB, H100 80GB). La arquitectura de 3B parámetros activos y atención lineal sugiere que versiones cuantizadas podrían caber en GPUs de consumo de gama alta (RTX 4090 24GB o superiores), pero es una estimación, no un dato confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se ofrece la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. La model card afirma mejoras de velocidad por la actualización del módulo MTP y por la reducción de la huella de caché de la atención lineal, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max (modelo insignia de la misma familia, ultra-disperso) y Qwen3.8-Flash-Next como predecesor arquitectónico, pero sin especificaciones numéricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio pertenece a un usuario comunitario (XxKaitoxX), no a la organización oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La model card no detalla sesgos conocidos, composición del dataset ni evaluación de alucinación.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Aunque la licencia es Apache 2.0, que permite uso comercial, el origen comunitario del repositorio obliga a auditar los pesos y la configuración antes de desplegarlos.
- El tamaño del repositorio (113,7 GB) y los 56.823 millones de parámetros totales implican requisitos de hardware elevados pese a los 3B parámetros activos.
- La ventana de un millón de tokens no garantiza rendimiento uniforme en todo el rango; no se publican evaluaciones de degradación por posición.
- Las capacidades agénticas y de tool calling se describen de forma cualitativa; no hay especificación técnica del protocolo en los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/XxKaitoxX/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, ficha del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
