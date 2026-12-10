# nickcharkov/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `nickcharkov/Qwen4-35B-A3B`. Pertenece a la familia Qwen4, sucesora de la arquitectura Qwen3.8-Flash-Next, y esta disenado para inferencia eficiente en escenarios de contexto muy largo y tareas agenticas de horizonte prolongado. Combina una arquitectura MoE con atencion hibrida (linear attention y sparse attention) y una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35.000 millones de parametros con 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de n-gram embeddings y 2.000 millones adicionales del modulo MTP (Multi-Token Prediction). Los pesos reales del repositorio suman 56.823.261.843 parametros en formato safetensors, con un tamano total de 113,7 GB. La inclusion de n-gram embeddings (bigramas y trigramas en la capa 2) busca mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador.

Su relevancia actual radica en la combinacion de esparsidad extrema (8 expertos enrutados de 256, mas 1 compartido), atencion lineal Gated DeltaNet intercalada con Qwen Sparse Attention, y un modo de razonamiento con niveles de esfuerzo diferenciados. El modelo esta pensado para cargas de trabajo de agentes, generacion de codigo, desarrollo frontend, modelado 3D y flujos profesionales de conocimiento, y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; MoE con atencion hibrida (Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 35B (mas 20B de n-gram embedding y 2B de MTP); 56.823.261.843 en safetensors |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con encoder de vision y mezcla de expertos. El layout oculto se organiza en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`, con 40 capas en total y dimension oculta de 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atencion es de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 expertos enrutados activos mas 1 compartido, y dimension intermedia de experto de 512. Incorpora ademas un gated residual de 4 ramas con rango de cuello de botella 256, un vocabulario de 248.320 tokens (con padding) y un modulo MTP de 1 capa entrenado con multiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales. Los n-gram embeddings (10.000.000 de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de computo o memoria. El modelo ha pasado por pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento claramente separados y mas concisos que en versiones anteriores.
- Comprension de imagenes y texto (pipeline `image-text-to-text`), con encoder de vision integrado.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: ejecucion sostenida de tareas multipaso y menor numero de rondas de interaccion por tarea.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Ventana de contexto de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificacion especulativa mediante modulo MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en detalle.

## Casos de uso

- Agentes autonomos de larga duracion: el modelo puede mantener el estado de una tarea durante cientos de miles de tokens y completar flujos multipaso con menos rondas de interaccion, adecuado para automatizacion de procesos profesionales.
- Analisis de repositorios completos: con 1.048.576 tokens de contexto puede ingerir bases de codigo extensas y responder preguntas de arquitectura o refactorizacion sin trocear el codigo.
- Desarrollo frontend asistido: genera componentes y logica de interfaz apoyandose en su capacidad de codigo y en la comprension de capturas o mockups gracias al encoder de vision.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historial muy largo y tool calling para consultar sistemas internos, manteniendo coherencia en sesiones prolongadas.
- Procesamiento de documentacion tecnica y legal: resume y compara contratos o manuales de cientos de paginas en una sola pasada de contexto.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM o SGLang, con tool calling para invocar linters, tests o APIs internas.
- Modelado 3D y desarrollo de videojuegos: asistencia en la generacion de scripts y assets para herramientas profesionales, segun declara la model card.
- Despliegue autoalojado en local: su esparsidad de 3B parametros activos y su cache reducida permiten servir el modelo en infraestructura propia con menor huella de memoria que un modelo denso de 35B.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numericos en texto. Las evaluaciones citadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823.261.843 parametros en safetensors (113,7 GB), la inferencia en precision completa requiere agregados multi-GPU. La cuantizacion a 8 bits o 4 bits reduciria sustancialmente el requisito, pero no se publican cifras.
- GPU recomendadas: no disponible en la model card. Por tamano, se orienta a GPUs de centro de datos (A100, H100) en configuracion multi-GPU.
- Cabe en GPU consumer: no confirmado; con 3B parametros activos y cache de atencion reducida podria ser viable en GPUs de gama alta con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card unicamente menciona Qwen4-Max como modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor arquitectonico. No se dispone de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, es susceptible de producir contenido incorrecto, especialmente en tareas de conocimiento especializado.
- Idiomas soportados: no especificados; no hay garantia documentada de cobertura multilingue.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, el rendimiento efectivo en el extremo superior no esta validado con datos publicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del servicio oficial Qwen Cloud si se usa la API.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.
- El autor del repositorio es `nickcharkov`, no el organizacion oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- No se publican datos de cuantizacion ni de rendimiento medido en hardware concreto, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/nickcharkov/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook SGLang: https://docs.sglang.io/cookb
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
