# shinebboy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador shinebboy/Qwen4-35B-A3B en Hugging Face, con licencia Apache 2.0 y pipeline image-text-to-text. Según la model card, se trata de un modelo de la familia Qwen4 de arquitectura híbrida: combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y mezcla de expertos (MoE), lo que le permite un contexto nativo de 1.048.576 tokens con una huella de caché reducida. El modelo declara 35B parámetros con 3B activados, más 20B de embeddings n-gram y 2B de MTP (Multi-Token Prediction).

El modelo está pensado para cargas de trabajo agénticas de largo horizonte: tareas sostenidas de varios pasos, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales. La model card destaca una mejora de eficiencia de tokens (menos rondas de interacción y razonamiento más conciso) y una actualización del módulo MTP orientada a velocidad de generación.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y el recuento real de parámetros en safetensors (56.823.261.843) difiere de la cifra nominal de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B nominales (3B activos) + 20B n-gram embedding + 2B MTP; 56.823.261.843 según safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con dimensión oculta 2048 y un layout de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de query y 2 de KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora gated residual con 4 ramas y rango de cuello de botella 256, además de embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) y un módulo MTP de 1 capa entrenado con múltiples pasos.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación técnica principal es la combinación de atención lineal con atención dispersa, que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP se actualizó el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales.

## Capacidades

- Generación de texto y razonamiento multistep en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y flujos de trabajo profesionales.
- Modo de razonamiento con niveles de esfuerzo (effort levels) diferenciados y thinking más conciso.
- Eficiencia de tokens mejorada: menos rondas de interacción por tarea.
- Compatibilidad con tool calling y function calling a través de frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API de Qwen Cloud con herramientas integradas.
- Decodificación multi-token (MTP) para acelerar la generación.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Agentes de largo horizonte: el modelo puede mantener una tarea de varios pasos durante sesiones extensas gracias al contexto nativo de 1.048.576 tokens y a su entrenamiento orientado a flujos de trabajo profesionales.
- Desarrollo de frontend asistido: generación de componentes y código de interfaz con soporte de herramientas, integrándose en pipelines de CI/CD mediante vLLM o SGLang.
- Modelado 3D y desarrollo de videojuegos: la model card destaca competencia en entregables creativos con software profesional, útil para generar scripts y assets en herramientas de autor.
- Análisis de documentos e imágenes largas: el codificador de visión y la ventana de contexto permiten procesar capturas, diagramas y documentos extensos en una sola pasada.
- Automatización de flujos de conocimiento: tareas de oficina e industriales evaluadas por el benchmark interno Work360, como resúmenes, extracción y redacción técnica.
- Asistente de investigación: lectura y síntesis de corpus largos con razonamiento multistep y niveles de esfuerzo ajustables según el coste.
- Despliegue autoalojado: al ser un MoE con solo 3B parámetros activos, resulta adecuado para servir en infraestructura propia con motores de alto rendimiento.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (Qwen4-35B-A3B Benchmark Results) sin cifras textuales. Las fuentes citadas son Artificial Analysis (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA), el leaderboard de Mercor (APEX-Agents v1.1) y benchmarks internos (Work360, ChartoGraphy). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 113,7 GB en safetensors, por lo que la inferencia en precisión original requiere aproximadamente 114 GB o más; no se dispone de datos de cuantización para estimar configuraciones reducidas.
- GPU recomendadas: para pesos completos, múltiples A100 80GB o H100 80GB; el tamaño excede una única GPU consumer.
- GPU consumer: no cabe en una sola RTX 4090 (24 GB) en precisión completa; se requeriría cuantización, cuyos formatos no están disponibles en la información.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; también disponible vía API en Qwen Cloud con el nombre qwen4-35b-a3b.
- Latencia y throughput: no disponibles; la arquitectura con 3B activos, atención lineal y MTP está diseñada para reducir coste de inferencia en secuencias largas, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, y el autor es un usuario individual (shinebboy), no la organización oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El recuento real de parámetros en safetensors (56,8B) difiere de los 35B nominales de la model card, lo que puede afectar a los requisitos de memoria reales.
- No se detallan sesgos conocidos, composición del dataset ni idiomas soportados, lo que dificulta evaluar riesgos de alucinación y cobertura lingüística.
- No hay resultados numéricos de benchmarks verificables en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y verificar que los pesos distribuidos cumplen las condiciones.
- El contexto de 1M tokens puede degradar la calidad en el extremo de la ventana; no se aportan datos de rendimiento por longitud.
- La model card menciona etiquetas think para el modo de razonamiento; su comportamiento exacto no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinebboy/Qwen4-35B-A3B
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
