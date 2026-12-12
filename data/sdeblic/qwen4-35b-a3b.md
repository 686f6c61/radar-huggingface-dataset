# sdeblic/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `sdeblic/Qwen4-35B-A3B`. Segun la model card, forma parte de la serie abierta Qwen4 y comparte arquitectura y tecnicas de entrenamiento con el modelo insignia Qwen4-Max. Se trata de un modelo Mixture of Experts (MoE) disperso con 35.000 millones de parametros totales en el modulo de lenguaje y 3.000 millones activados por token, a los que se suman 20.000 millones de parametros de embeddings n-gram y 2.000 millones del modulo MTP (Multi-Token Prediction). El recuento real de safetensors del repositorio asciende a 56.823.261.843 parametros.

La innovacion principal reside en su arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), disenada para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida y una inferencia mas rapida en secuencias largas. El modelo esta orientado a tareas agenticas de horizonte largo, generacion de codigo y entregables visuales (desarrollo frontend, modelado 3D, desarrollo de videojuegos), y declara mejoras en eficiencia de tokens, con menos rondas de interaccion y razonamiento mas conciso.

Es relevante ahora porque representa la apertura de la generacion Qwen4 a la comunidad, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed, y porque combina vision, contexto de un millon de tokens y capacidades agenticas en un modelo disperso de coste de inferencia contenido (3B activos). No obstante, el repositorio no presenta descargas ni likes y la model card no detalla la composicion del dataset de entrenamiento ni resultados numericos de benchmarks en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con embeddings n-gram y MTP |
| Parametros totales | 35B en el modulo de lenguaje + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). El modulo Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, 8 enrutados mas 1 compartido activados por token, y dimension intermedia de experto de 512. Incorpora ademas un Gated Residual de 4 ramas con rango de cuello de botella 256, embeddings n-gram de bigramas y trigramas en la capa 2 (10.000.000 de entradas) y un modulo MTP de 1 capa entrenado con multiples pasos, actualizado el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales.

La model card indica que el modelo pasa por pre-entrenamiento y post-entrenamiento, pero no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Tampoco detalla la naturaleza del codificador de vision mas alla de su presencia. La innovacion tecnica destacable es la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de computo o memoria de acelerador.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo (thinking) claramente separados y razonamiento mas conciso por nivel.
- Generacion de codigo, con enfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision integrado.
- Capacidades agenticas de horizonte largo: ejecucion sostenida de tareas de conocimiento y flujos de trabajo profesionales.
- Eficiencia de tokens: menos rondas de interaccion por tarea y menor coste total de finalizacion.
- Contexto nativo de 1.048.576 tokens para documentos y trayectorias agenticas extensas.
- Compatibilidad con motores de servicio de produccion (Transformers, vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; la referencia a herramientas oficiales integradas aparece solo en el contexto de Qwen Cloud.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones e imagenes de referencia, apoyandose en su codificador de vision y en el contexto de un millon de tokens para mantener coherencia en repositorios grandes.
- Agentes de automatizacion de flujos de trabajo profesionales: con 3B parametros activos y contexto de 1M tokens, puede mantener trayectorias largas de tareas de conocimiento con menos rondas de interaccion, lo que reduce el coste por tarea completada.
- Analisis de documentos extensos con imagenes: informes, planos o capturas se pueden procesar junto con texto en una unica ventana de contexto, adecuado para auditoria documental y extraccion de datos.
- Generacion de codigo en produccion: su compatibilidad con vLLM y SGLang permite desplegarlo en pipelines de CI/CD para revision, generacion de tests y correccion automatizada, con cuantizacion y motores de alto rendimiento.
- Modelado 3D y desarrollo de videojuegos: la model card destaca el rendimiento en flujos con software profesional y herramientas, util para generar scripts, assets descriptivos y logica de juego.
- Asistente de investigacion y sintesis: la ventana de 1M tokens permite resumir y cruzar grandes corpus tecnicos o cientificos en una sola pasada, con menor presion sobre la cache de atencion.
- Despliegue autoalojado en local: al ser un MoE con 3B activos y licencia Apache 2.0, es candidato para entornos self-hosted con motores como TokenSpeed o llama.cpp, aunque el tamano total del repositorio (113,7 GB) exige recursos considerables.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y cita fuentes externas (Artificial Analysis, leaderboard de Mercor para APEX-Agents v1.1, el benchmark propio Work360 y ChartoGraphy), pero no proporciona los valores numericos en texto. Por tanto, no se pueden presentar cifras verificables en esta ficha.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos en safetensors ocupan unos 113,7 GB en el repositorio, lo que en precision completa exige multiples GPU; con cuantizacion de 8 bits o 4 bits el requisito se reduce de forma sustancial, pero el autor no publica tablas de cuantizacion.
- GPU recomendadas: no especificadas por el autor. Para servir el modelo en precision nativa se necesitarian configuraciones multi-GPU de clase A100/H100; para cuantizaciones agresivas podria plantearse hardware de gama alta de consumo, sin confirmacion oficial.
- Cabe en consumer GPU: no confirmado; el tamano total y la presencia de embeddings n-gram de 20B parametros hacen improbable un ajuste comodo en una sola GPU de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; la model card menciona un cookbook de SGLang para este modelo. No se confirma soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La model card afirma mejoras de velocidad por la actualizacion del modulo MTP y por la arquitectura de atencion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion no cuantificado: no hay resultados publicados en texto de benchmarks de veracidad o factualidad.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue fuera del ingles y el chino sin evaluacion propia.
- El contexto nativo de 1M tokens no implica que el modelo mantenga calidad uniforme en toda la ventana; la atencion dispersa con presupuesto de 2048 tokens puede degradar el recall en posiciones lejanas.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye terminos adicionales ni garantias; conviene revisar la model card completa antes de produccion.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo dia (2026-12-12), lo que sugiere una publicacion reciente sin validacion comunitaria.
- El recuento de parametros en safetensors (56,8B) supera ampliamente los 35B nominales del modulo de lenguaje debido a los embeddings n-gram y al MTP; los requisitos de memoria deben calcularse sobre el total, no sobre los parametros activos.
- No se confirma soporte explicito de tool calling ni de agentes multi-paso fuera del contexto de la API Qwen Cloud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sdeblic/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
