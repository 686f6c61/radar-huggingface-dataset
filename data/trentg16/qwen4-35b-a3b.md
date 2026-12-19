# trentg16/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de la serie Qwen4, distribuido en el Hub bajo el repositorio `trentg16/Qwen4-35B-A3B` y publicado con licencia Apache 2.0. Segun la model card, el modelo combina un backbone de 35.000 millones de parametros con 3.000 millones activos por token (MoE), a los que se suman un modulo de embeddings de n-gramas de 20.000 millones de parametros y un modulo de Multi-Token Prediction (MTP) de 2.000 millones. Los pesos completos en el Hub suman 56.823.261.843 parametros y el repositorio ocupa 113,7 GB en formato safetensors para `transformers`.

Su relevancia tecnica reside en la arquitectura: un hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con presupuesto de 2048 tokens, que reduce la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esta orientado a cargas agenticas de largo horizonte, generacion de codigo para entregables visuales y creativos, y despliegue autoalojado con motores de inferencia como vLLM, SGLang o TokenSpeed.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no declara idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con encoder de vision: 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), 40 capas |
| Parametros totales | 35B en el LM (56.823.261.843 pesos completos en el Hub), mas 20B de embeddings de n-gramas y 2B de MTP |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Hugging Face Transformers, vLLM, SGLang, TokenSpeed) |

Otros datos de configuracion recogidos en la model card: dimension oculta 2048, embedding de tokens 248320 (padded), 10.000.000 de embeddings de n-gramas (bigramas/trigramas en la capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimension 256, RoPE 64), indexer MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), presupuesto de 512 bloques o 2048 tokens, expertos con dimension intermedia 512, gated residual de 4 ramas con rango de cuello de botella 256 y MTP de 1 capa entrenado con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). El bloque principal alterna capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y capas de Qwen Sparse Attention con un indexer MQA que limita el coste a 512 bloques (2048 tokens) por paso. Cada bloque de atencion va seguido de una capa MoE de 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia 512. La combinacion de atencion lineal y dispersa reduce el tamano de la cache KV y acelera la inferencia en secuencias largas, lo que hace viable el contexto nativo de un millon de tokens.

El modelo incorpora dos modulos adicionales: un banco de embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2) que mejora la calidad sin incrementar el computo ni la memoria del acelerador, y un modulo MTP de una capa entrenado con multiples pasos para decodificacion especulativa. La model card indica que el 2026/12/07 se actualizo el modulo MTP para acelerar la generacion sin cambiar los pesos del modelo principal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO; la model card solo menciona "pre-training & post-training" y hace referencia a niveles de esfuerzo de razonamiento y etiquetas think con distintos grados de concision.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de razonamiento ajustables y etiquetas think mas concisas que en versiones anteriores.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision integrado.
- Generacion de codigo, con enfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: la model card destaca mejoras en tareas que exigen entrega sostenida y menor numero de rondas de interaccion.
- Soporte de tool calling y function calling a traves de la API oficial de Qwen Cloud, que incluye herramientas integradas; en despliegue local depende del framework de servido.
- Multi-step reasoning y ejecucion de tareas en multiples pasos, con eficiencia de tokens mejorada.
- Capacidades multilingues: no se especifican idiomas en la informacion disponible.
- Decodificacion especulativa mediante el modulo MTP.

## Casos de uso

- Agentes de codigo de largo horizonte: el contexto nativo de 1.048.576 tokens permite mantener en memoria un repositorio completo, el historial de herramientas y los resultados de ejecucion sin truncar, y la atencion hibrida reduce el coste de cache KV en cada iteracion.
- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes con conocimiento del diseno visual, combinando la entrada de imagen con la generacion de codigo en un mismo flujo.
- Automatizacion de flujos de trabajo profesionales: con 3B parametros activos por token y tool calling, resulta adecuado para pipelines donde el coste por tarea y el numero de rondas de interaccion son la restriccion principal.
- Analisis de documentos extensos con imagenes: informes, planos o capturas de pantalla de mas de 100.000 tokens pueden procesarse en una sola pasada gracias a la ventana de un millon de tokens y al encoder de vision.
- Servidores de inferencia autoalojados de alta concurrencia: la combinacion de MoE disperso (3B activos) y atencion lineal permite servir el modelo con vLLM, SGLang o TokenSpeed en escenarios de produccion con muchas peticiones concurrentes.
- Generacion de activos 3D y de videojuegos: la model card cita explicitamente el modelado 3D y el desarrollo de juegos con software profesional como areas de mejora, lo que lo hace util como asistente en herramientas de autoria.
- Investigacion sobre arquitecturas hibridas de atencion: el modelo sirve como referencia reproducible (licencia Apache 2.0, pesos abiertos) para estudiar Gated DeltaNet, atencion dispersa con indexer y embeddings de n-gramas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) pero no publica los valores numericos en texto. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de Qwen) y ChartoGraphy (evaluado con `min_pixels` fijado a 4096x32x32).

No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se incluye tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el repositorio de pesos ocupa 113,7 GB en safetensors (BF16/FP16), lo que implica del orden de 114 GB solo para los pesos sin cuantizar; la cuantizacion a 8 bits o 4 bits reducirlos proporcionalmente, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card no especifica GPU concretas; cita vLLM, SGLang y TokenSpeed como motores recomendados para produccion.
- Encaje en GPU de consumo: no disponible. Con 56,8B parametros totales y 113,7 GB de pesos, el despliegue completo no cabe en una GPU de consumo de 24 GB sin cuantizacion agresiva, y no hay datos publicados que confirmen el resultado.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang (con cookbook propio), TokenSpeed y la API gestionada Qwen Cloud bajo el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de velocidad por el modulo MTP actualizado y por la reduccion de la cache KV, pero sin cifras.

## Comparativa con modelos similares

La informacion disponible no incluye datos de modelos comparables (ni parametros, ni contexto, ni rendimiento de alternativas). La model card menciona dentro de la propia familia Qwen4 a Qwen3.8-Flash-Next (predecesor comunitario de la arquitectura) y a Qwen4-Max (modelo insignia ultra-disperso de la serie), pero sin especificaciones detalladas de ninguno de los dos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos en el Hub |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al no declararse idiomas soportados, se desconoce el comportamiento fuera de los idiomas de entrenamiento.
- Riesgo de alucinacion: no se cuantifica; como en cualquier modelo generativo, las tareas agenticas de largo horizonte amplifican el impacto de errores encadenados.
- Limitaciones de contexto e idioma: el contexto nativo es de 1.048.576 tokens, pero el coste computacional en secuencias cercanas a ese limite no esta cuantificado. Los idiomas soportados no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las condiciones del servicio Qwen Cloud si se usa la API gestionada en lugar de los pesos.
- Caveat de produccion: el repositorio tiene 0 descargas y 1 like, y esta alojado en una cuenta de terceros (`trentg16`) con fecha de creacion 2026-12-19; la autoria real corresponde a Qwen segun la model card. Antes de usarlo en produccion conviene verificar la integridad de los pesos frente al repositorio oficial.
- Los resultados de benchmarks solo estan disponibles como imagen y no como valores textuales, lo que dificulta su verificacion y comparacion automatizada.
- El modulo MTP fue actualizado el 2026/12/07; la model card afirma que los pesos principales no cambiaron, pero la compatibilidad con versiones antiguas de los motores de inferencia no esta garantizada.
- La eficiencia depende fuertemente del framework de servido: la propia model card advierte que el rendimiento varia significativamente entre frameworks y recomienda versiones recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trentg16/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API gestionada): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de varios benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents v1.1 de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
