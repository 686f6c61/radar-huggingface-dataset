# Richardbosch25/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el autor Richardbosch25 en Hugging Face, construido sobre la arquitectura Qwen4 y distribuido con licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) muy disperso: declara 35B de parámetros con solo 3B activados por token, a los que se suman 20B de embeddings n-gram y 2B de un módulo de predicción multi-token (MTP), lo que explica que el recuento real de pesos en safetensors ascienda a 56.823.261.843 parámetros. Su ventana de contexto nativa es de 1.048.576 tokens.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte y a tareas de productividad profesional, con especial énfasis en generación de código para entregables visuales (desarrollo frontend, modelado 3D, desarrollo de videojuegos). La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para reducir el coste computacional y el tamaño de la caché KV en secuencias largas, e incorpora embeddings n-gram para mejorar la calidad sin incrementar el cómputo.

La relevancia de esta ficha es doble: por un lado documenta una arquitectura híbrida poco habitual (atención lineal + atención dispersa + MoE + embeddings n-gram), y por otro advierte de que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto sin validación comunitaria. El tamaño del repositorio es de 113,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y módulo MTP |
| Parametros totales | 35B declarados (3B activados) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 pesos reales en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas organizadas en 10 bloques con el patrón 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet aporta atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 compartida con dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. La capa MoE cuenta con 256 expertos, 8 enrutados más 1 compartido, y dimensión intermedia de experto 512. El residual con compuerta usa 4 ramas con rango de cuello de botella 256.

El entrenamiento declarado abarca fases de preentrenamiento y postentrenamiento, e incluye un módulo MTP de una capa entrenado con múltiples pasos para acelerar la generación. La model card indica que el módulo MTP se ha actualizado para mejorar la velocidad de generación sin alterar los pesos principales, por lo que la calidad de salida no debería verse afectada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La arquitectura incorpora además un encoder de visión, lo que habilita la modalidad image-text-to-text.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con ventana de 1.048.576 tokens que permite mantener estado sobre documentos y trayectorias agénticas extensas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión dedicado.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de múltiples pasos y uso sostenido de herramientas a lo largo de tareas prolongadas.
- Módulo MTP para decodificación especulativa interna y mayor velocidad de generación.
- Eficiencia de tokens mejorada según el autor: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, aunque la orientación agéntica y la integración con SGLang, vLLM y TokenSpeed lo hacen esperable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en producción: el modelo puede generar y revisar código en pipelines de CI/CD, con un contexto de 1M tokens que permite cargar repositorios completos o grandes conjuntos de archivos en una sola sesión.
- Desarrollo frontend y de videojuegos: el autor destaca competencia en entregables visuales y creativos, por lo que encaja en flujos que combinan generación de código con capturas o mockups como entrada de imagen.
- Agentes autónomos de largo horizonte: tareas que requieren decenas de pasos de planificación, ejecución y verificación se benefician de la ventana de 1M tokens y de la reducción del consumo de caché KV propia de la atención híbrida.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, planos o diagramas junto con texto largo en una única pasada.
- Atención al cliente automatizada: conversaciones multi-turno con historial muy largo y adjuntos gráficos, donde el coste por token activo (3B) mantiene bajo el coste de inferencia.
- Extracción y resumen de información en bases documentales: la ventana nativa de 1M tokens evita técnicas de recuperación en escenarios donde el corpus cabe completo en contexto.
- Modelado 3D asistido: generación de scripts y descripciones de escenas a partir de referencias visuales, aprovechando la entrada multimodal.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible; no se reproducen cifras para evitar invenciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en safetensors, por lo que en precisión completa se necesitan al menos 114 GB de VRAM solo para pesos, más caché KV y activaciones. Con cuantización a 8 bits el peso se reduciría aproximadamente a la mitad y a 4 bits a una cuarta parte, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: para precisión completa, múltiples A100 80 GB o H100 80 GB. Para cuantizaciones agresivas, una sola GPU de 80 GB podría ser suficiente; no se confirma.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa ni en cuantizaciones moderadas dado el tamaño de pesos; se requeriría cuantización muy agresiva y offloading, con latencia degradada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se menciona el servicio gestionado Qwen Cloud con el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. El autor afirma mejoras de velocidad por la actualización del módulo MTP y por la reducción de la caché KV, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-Max | no disponible | no disponible | no disponible | Referenciado en el blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado como predecesor de la arquitectura |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia. No se han identificado alternativas externas con datos verificables en esta ficha.

## Limitaciones y advertencias

- El repositorio presenta 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-07), sin validación comunitaria ni histórico de uso.
- El autor del repositorio es Richardbosch25, no el equipo de Qwen; la model card referencia infraestructura y servicios de Qwen, pero la procedencia de los pesos no está verificada de forma independiente.
- No se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas distintas del inglés.
- No se detallan los datos de entrenamiento ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y alineación.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin benchmarks numéricos publicados no es posible acotarlo.
- El contexto de 1M tokens es nativo según el autor, pero no se aportan mediciones de degradación de calidad en el extremo de la ventana.
- Aunque la licencia es Apache 2.0, que permite uso comercial, la ausencia de documentación sobre procedencia de datos y entrenamiento traslada al integrador la responsabilidad sobre posibles reclamaciones.
- El tamaño de 113,7 GB y los 56.823 millones de parámetros reales implican requisitos de hardware elevados, incompatibles con GPU de consumo.
- La model card menciona etiquetas think y niveles de esfuerzo de razonamiento, pero no documenta su comportamiento exacto ni los formatos de prompt recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/Richardbosch25/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
