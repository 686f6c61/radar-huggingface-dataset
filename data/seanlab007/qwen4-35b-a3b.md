# seanlab007/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado por el usuario `seanlab007` en Hugging Face, con pesos en formato Transformers y licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y combina un codificador de vision con un modelo de lenguaje de 35.000 millones de parametros totales y 3.000 millones activos por token, al que se anaden 20.000 millones de parametros de embeddings n-gram y 2.000 millones correspondientes a un modulo de prediccion multi-token (MTP). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parametros totales en los pesos.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, lograda mediante una arquitectura hibrida que alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention). Esta combinacion reduce el tamano de la cache KV y acelera la inferencia en secuencias largas, lo que resulta relevante para cargas de trabajo con contexto extenso, agentes de multiples pasos y generacion sobre documentos o imagenes en un mismo prompt.

La relevancia actual del modelo radica en su orientacion a tareas agenticas de largo horizonte y a la eficiencia de coste: la model card menciona mejoras en eficiencia de tokens, un modo de razonamiento mas conciso por nivel de esfuerzo y compatibilidad con motores de inferencia como Transformers, vLLM, SGLang y TokenSpeed. La ficha se redacta a partir de los metadatos del Hub y de la model card proporcionada; no se dispone de resultados numericos de benchmarks, del listado de idiomas ni de detalles de entrenamiento mas alla de los indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con bloques MoE, embeddings n-gram y modulo MTP |
| Parametros totales | 35B en el modelo de lenguaje (mas 20B de embeddings n-gram y 2B de MTP); 56.823.261.843 segun metadatos del Hub |
| Parametros activos | 3B (MoE: 8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |
| Dimension oculta | 2048 |
| Numero de capas | 40, con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Vocabulario | 248.320 tokens (padded) |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| Expertos | 256 expertos; dimension intermedia de experto 512 |
| Gated Residual | 4 ramas, rango de cuello de botella 256 |
| MTP | 1 capa, entrenada con multiples pasos |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con un codificador de vision acoplado. El bloque de lenguaje intercala tres subcapas Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, cada una acompanada de un bloque MoE, en un patron que se repite 10 veces a lo largo de 40 capas. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimension de cabeza 256, dimension de RoPE 64, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimension 128, y un presupuesto de 512 bloques o 2048 tokens. La mezcla de expertos cuenta con 256 expertos, de los que se activan 8 enrutados y 1 compartido, con dimension intermedia de 512.

El entrenamiento se describe en dos fases, pre-entrenamiento y post-entrenamiento, sin detallar el numero de tokens ni la composicion del dataset en la informacion disponible. Se menciona el uso de embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) para mejorar la calidad del modelo sin coste adicional de computo ni de memoria, y un modulo de prediccion multi-token (MTP) de una capa entrenado con multiples pasos que se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales. La model card no especifica si se emplearon RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional y de tarea.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`): la model card cita tareas de generacion visual y creativa, como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Codificacion y automatizacion de tareas de ingenieria, con enfasis declarado en flujos de trabajo agenticos.
- Razonamiento en multiples pasos y ejecucion de tareas de largo horizonte, con niveles de esfuerzo de razonamiento diferenciados.
- Generacion con contexto de hasta 1.048.576 tokens, adecuada para documentos extensos y conversaciones largas.
- Compatibilidad con motores de servicio de alto rendimiento (vLLM, SGLang, TokenSpeed) y con Transformers.
- Presencia de un modulo MTP para acelerar la decodificacion.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; la model card menciona herramientas integradas solo para la version servida en Qwen Cloud.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card alude a un razonamiento mas conciso por nivel de esfuerzo, pero no detalla etiquetas ni formato; no se confirma el uso de etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno muy largas gracias a su ventana nativa de 1.048.576 tokens, lo que permite conservar historial completo e informacion de cuenta sin recortes agresivos.
- Analisis de documentos extensos y contractos: la combinacion de contexto de un millon de tokens y atencion dispersa reduce el coste de cache y permite resumir, extraer clausulas o responder preguntas sobre expedientes completos.
- Agentes de automatizacion de oficina: tareas de largo horizonte como recopilar informacion, redactar informes o ejecutar flujos con multiples pasos y herramientas, aprovechando el modo de razonamiento por niveles de esfuerzo.
- Desarrollo frontend y generacion de codigo visual: al aceptar entrada de imagen y texto, puede transformar maquetas o capturas en componentes de interfaz y codigo asociado.
- Modelado 3D y prototipado de videojuegos: la model card cita explicitamente estos dominios como areas de mejora, utiles para generar scripts, descripciones de escenas o configuraciones de herramientas profesionales.
- Asistente de investigacion multimodal: analisis conjunto de figuras, tablas y texto de articulos tecnicos, con preguntas de seguimiento sobre el mismo documento.
- Servicio de inferencia de alto rendimiento: despliegue en vLLM, SGLang o TokenSpeed para cargas concurrentes, aprovechando los 3B de parametros activos para reducir el coste por token.
- Evaluacion comparativa interna: uso como modelo de referencia open source con licencia Apache 2.0 en pipelines de evaluacion de calidad de respuestas, sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y menciona los conjuntos Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. Sin embargo, los valores numericos no aparecen en la informacion proporcionada, por lo que no se pueden presentar en tabla.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa derivada del tamano del repositorio (113,7 GB, aproximadamente 56.800 millones de parametros totales), la inferencia en fp16/bf16 exigiria del orden de 110-120 GB de memoria, mientras que una cuantizacion a 8 bits rondaria los 55-60 GB y a 4 bits los 28-32 GB; estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponible. Por el tamano del modelo, cabria esperar despliegues en GPU de centro de datos (A100 80 GB, H100 80 GB, H200) y configuraciones multi-GPU para precision completa; la model card no confirma modelos concretos.
- GPU de consumo: no disponible. Con cuantizaciones agresivas a 4 bits el modelo podria aproximarse al rango de 32 GB, lo que encajaria en una RTX 5090 o en un Mac con memoria unificada amplia, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed son los motores mencionados en la model card. Los cookbooks enlazados para SGLang indican soporte oficial de despliegue. Ollama, llama.cpp y TGI no aparecen mencionados.
- Latencia y throughput: no disponible. La model card indica que la eficiencia y el throughput varian de forma significativa entre frameworks y recomienda usar versiones recientes, sin ofrecer cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos ni de especificaciones de modelos comparables que permitan una tabla rigurosa. La model card menciona otros modelos de la misma familia (Qwen4-Max y Qwen3.8-Flash-Next) y la existencia de una API gestionada en Qwen Cloud bajo el nombre `qwen4-35b-a3b`, pero sin detallar parametros, contexto o rendimiento de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos), mas 20B n-gram y 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos (HF) y API Qwen Cloud | Referencia base |
| Qwen4-Max | No disponible | No disponible | No disponible | Servicio/API mencionado en blog | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card ni en los metadatos. Al ser un modelo entrenado sobre datos web en su mayoria, cabe esperar sesgos socioculturales y linguisticos, pero no hay informacion especifica.
- Riesgo de alucinacion: no se cuantifica. El contexto de un millon de tokens incrementa la superficie para confusiones sobre informacion distante; conviene validar salidas en tareas criticas.
- Limitaciones de contexto e idioma: la lista de idiomas no esta disponible, por lo que no se puede garantizar el rendimiento multilingue ni el soporte del castellano. El contexto largo, ademas, no equivale a recall perfecto: la atencion dispersa con presupuesto de 512 bloques o 2048 tokens puede descartar informacion relevante en posiciones no seleccionadas por el indexador.
- Restricciones de licencia: la licencia es Apache 2.0, permisiva para uso comercial. No obstante, al tratarse de un repositorio publicado por un usuario individual (`seanlab007`) y no por el equipo oficial de Qwen, debe verificarse la procedencia real de los pesos y su conformidad con las condiciones de la licencia antes de un despliegue en produccion.
- Autenticidad del artefacto: el ID de usuario `seanlab007`, el recuento de descargas y likes (0) y la fecha de creacion (29 de diciembre de 2026) sugieren que el repositorio puede ser una replica o un artefacto recien publicado y no verificado. La model card contiene referencias a una API oficial de Qwen Cloud, pero no hay confirmacion de que este repositorio pertenezca al proyecto oficial.
- Consideraciones de produccion: la model card advierte de que el rendimiento varia de forma importante segun el framework de inferencia; es necesario fijar versiones y validar con SGLang, vLLM o TokenSpeed. El modulo MTP se actualizo el 7 de diciembre de 2026 sin cambiar los pesos principales, pero cualquier despliegue debe usar versiones de librerias compatibles.
- Requisitos de memoria: el tamano de 113,7 GB y las estimaciones de VRAM superiores a 100 GB en precision completa limitan el uso a infraestructura de centro de datos o cuantizaciones agresivas, con la perdida de calidad asociada.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/seanlab007/Qwen4-35B-A3B
- Qwen Cloud (servicio mencionado): https://www.qwencloud.com
- Qwen Cloud, modelo Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang, Qwen4-35B-A3B Cookbook: https://docs.sglang.io/cookbook (ruta aparecida truncada en la informacion proporcionada)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis (fuente de scores): https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
