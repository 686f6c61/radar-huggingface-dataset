# SkyWorlds01/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por SkyWorlds01 en Hugging Face bajo licencia Apache 2.0, y se presenta como parte de la familia abierta Qwen4. El modelo emplea una arquitectura Mixture of Experts (MoE) con 35B parametros en el modelo de lenguaje de los cuales solo 3B estan activos por token, mas 20B de embeddings n-gram y 2B de un modulo de prediccion multi-token (MTP), lo que da un total real de 56.823.261.843 parametros segun los pesos en safetensors. Su diseno combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache notablemente reducida.

El modelo esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas multimodales (pipeline image-text-to-text), e incluye un modo de razonamiento con niveles de esfuerzo configurables y etiquetas think. Su relevancia actual radica en que traslada a la comunidad abierta las tecnicas de la arquitectura Qwen4 empleadas en el modelo insignia Qwen4-Max, manteniendo un coste de inferencia bajo gracias a la esparsidad del MoE y a las mejoras de eficiencia de tokens.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face y en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE |
| Parametros totales | 56.823.261.843 (35B en el LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas con MoE. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 cabeza de key compartida) con presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2. El MoE cuenta con 256 expertos, 8 enrutados mas 1 compartido, con dimension intermedia 512. Incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un modulo MTP de 1 capa entrenado con multiples pasos.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Las innovaciones tecnicas destacadas son la atencion hibrida lineal/dispersa, que reduce drasticamente la huella de cache en secuencias largas, los embeddings n-gram que mejoran la calidad sin coste adicional de computo o memoria, y el modulo MTP actualizado el 2026/12/07 para acelerar la generacion (los pesos principales no cambian, por lo que la calidad de salida no se ve afectada).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento y niveles de esfuerzo claramente separados (etiquetas think).
- Generacion y comprension de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Capacidades multimodales: pipeline image-text-to-text con codificador de vision, incluyendo tareas como ChartoGraphy (evaluacion con min_pixels de 4096x32x32).
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas en multiples pasos y flujos de trabajo profesionales.
- Soporte de tool calling / function calling, reforzado con herramientas integradas en el servicio oficial Qwen Cloud.
- Eficiencia de tokens: menos rondas de interaccion y pensamiento mas conciso por ronda en todos los niveles de esfuerzo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de productividad de largo horizonte: el modelo puede mantener tareas sostenidas durante muchas iteraciones gracias a su contexto nativo de 1.048.576 tokens y a su bajo coste de cache, lo que lo hace adecuado para asistentes que gestionan flujos de trabajo completos.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento en desarrollo frontend y de videojuegos permiten integrarlo en pipelines de CI/CD y en entornos de desarrollo asistido.
- Analisis de documentos extensos y multimodal: al combinar vision y contexto de un millon de tokens, puede procesar informes, graficos y tablas (evaluado en ChartoGraphy) en una sola pasada.
- Automatizacion de tareas profesionales (Work360): la model card lo situa como asistente de trabajo para flujos industriales y profesionales, por lo que encaja en automatizacion de procesos internos.
- Despliegue local y autoalojado: con 3B parametros activos y soporte para vLLM, SGLang y TokenSpeed, es viable en infraestructura propia para equipos que requieren privacidad.
- Razonamiento multi-paso con control de esfuerzo: los niveles de esfuerzo permiten ajustar la profundidad de razonamiento segun el caso, reduciendo coste en tareas simples y aumentandolo en tareas complejas.
- Evaluacion en entornos de agentes reales: los benchmarks citados (Terminal Bench 4.1, APEX-Agents v1.1, AutomationBench-AA) sugieren su uso en pruebas de agentes sobre terminales y automatizacion.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y cita fuentes como Artificial Analysis, el leaderboard de Mercor (APEX-Agents v1.1), el benchmark interno Work360 y ChartoGraphy. Sin embargo, los valores numericos no estan disponibles en el texto proporcionado, por lo que no se presentan cifras.

No se han publicado resultados de benchmarks en formato numerico en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precision completa requiere un nodo multi-GPU con al menos ~114 GB de memoria, mientras que cuantizaciones reducidas (no documentadas) podrian reducir el requisito.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se orienta a GPU de datacenter (A100, H100, H200) o nodos multi-GPU.
- Cabe en GPU de consumo: no confirmado; con 3B parametros activos y cuantizacion agresiva podria ser viable en GPU de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed y API gestionada via Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponible; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (56,8B con n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen (insignia) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no proporciona especificaciones comparables. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento mas alla de esa ventana ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- Caveat de produccion: la eficiencia depende fuertemente del framework de inferencia; la model card recomienda SGLang, vLLM y TokenSpeed para cargas de alta concurrencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-08), por lo que no hay validacion de la comunidad.
- La model card no detalla el dataset de entrenamiento ni los procesos de alineacion, lo que dificulta evaluar sesgos y robustez.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorlds01/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
