# per2124/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) dispersa, publicado en el repositorio de Hugging Face `per2124/Qwen4-35B-A3B` bajo licencia Apache 2.0. Segun la model card, pertenece a la serie abierta Qwen4 y combina un modulo de lenguaje de 35.000 millones de parametros con 3.000 millones activados por token, mas 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio ocupa 113,7 GB y los metadatos del Hub declaran 56.823.261.843 parametros totales de pesos.

El modelo resuelve el problema de la inferencia eficiente en secuencias muy largas y flujos de trabajo agenticos de largo horizonte: emplea una arquitectura hibrida que alterna atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), lo que reduce la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. La model card destaca mejoras en eficiencia de tokens, capacidad de agentes multi-paso y tareas de desarrollo visual (frontend, modelado 3D, desarrollo de videojuegos).

Es relevante ahora porque la model card lo presenta como parte de la serie abierta Qwen4 derivada de la arquitectura y tecnicas de entrenamiento del modelo insignia Qwen4-Max, orientada a despliegue local y autoalojado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y pertenece al usuario `per2124`, no a la organizacion oficial de Qwen, por lo que la procedencia de los pesos debe verificarse antes de usarlos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con capas MoE |
| Parametros totales | 35B en el modelo de lenguaje (3B activos), mas 20B de embeddings de n-gramas y 2B de MTP; 56.823.261.843 en los metadatos de pesos del Hub |
| Parametros activos | 3B en el modelo de lenguaje |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos estructurales adicionales de la model card: dimension oculta 2048; token embedding de 248.320 (con padding); 40 capas con distribucion 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)); MoE con 256 expertos, 8 enrutados + 1 compartido activados, dimension intermedia de experto 512; Gated Residual con 4 ramas y rango de cuello de botella 256; embedding de n-gramas con 10.000.000 entradas (bigramas y trigramas en la capa 2).

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal multimodal con vision encoder, entrenado en dos etapas (preentrenamiento y postentrenamiento). El bloque de atencion hibrida combina Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de dimension 64, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). El MoE activa 8 expertos enrutados y 1 compartido de un total de 256.

La model card menciona dos mecanismos adicionales: n-gram embeddings (10.000.000 de bigramas/trigramas inyectados en la capa 2) que mejoran la calidad del modelo sin incrementar el coste de computo ni la memoria del acelerador, y un modulo Multi-Token Prediction (MTP) de 1 capa entrenado con multiples pasos que se actualizo el 2026/12/07 para acelerar la generacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearono RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas de conocimiento profesional y flujos industriales, segun el benchmark interno Work360 mencionado en la model card.
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento agentico de largo horizonte, con soporte de tareas de varios pasos y menos rondas de interaccion segun la model card.
- Programacion y desarrollo visual: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens con niveles de esfuerzo de razonamiento diferenciados (la model card los describe como "effort levels").
- Compatibilidad con tool calling y function calling mediante integracion con vLLM, SGLang, TokenSpeed y el servicio gestionado Qwen Cloud, que ofrece herramientas integradas; la model card no desglosa las capacidades de tool calling del checkpoint abierto.
- Servido como endpoint compatible (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana nativa de 1.048.576 tokens permite mantener el historial completo de conversaciones y documentacion adjunta sin truncado agresivo, reduciendo la perdida de contexto en soportes multi-turno.
- Agentes autonomicos para tareas de larga duracion: con 3B parametros activos por token y MTP para acelerar la decodificacion, es adecuado para bucles agenticos con muchas llamadas a herramientas donde el coste por token es determinante.
- Desarrollo de frontend asistido: la model card lo orienta a entregables visuales y creativos; puede integrarse en editores para generar y refactorizar componentes con contexto del repositorio completo.
- Analisis de documentos extensos y multimodal: al aceptar imagen y texto con 1M de tokens, puede procesar informes con tablas, capturas y anexos en una sola pasada.
- Clasificacion y extraccion sobre imagenes de producto o documentos escaneados, aprovechando el vision encoder y la ventana larga para lotes de imagenes.
- Asistente de investigacion sobre repositorios de codigo: el presupuesto de atencion dispersa de 2048 tokens y la cache reducida facilitan consultas repetidas sobre bases de codigo muy grandes.
- Despliegue local en infraestructura propia: el peso de 3B activos permite servir el modelo en GPU de una sola maquina con frameworks como SGLang o vLLM, evitando costes de API en entornos con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados ("Qwen4-35B-A3B Benchmark Results") e indica que las puntuaciones de Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA se citan de Artificial Analysis, las de APEX-Agents v1.1 del tablero de Mercor, y que Work360 es un benchmark interno. ChartoGraphy se evaluo con min_pixels de 4096x32x32. Los valores numericos no estan disponibles en formato texto en la informacion proporcionada.

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible |
| AutomationBench-AA | Artificial Analysis | no disponible |
| APEX-Agents v1.1 | Mercor | no disponible |
| Work360 | Benchmark interno | no disponible |
| ChartoGraphy | Benchmark propio (min_pixels 4096x32x32) | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion en texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial. El repositorio de pesos safetensors ocupa 113,7 GB, lo que marca el orden de magnitud para cargar el checkpoint completo en bf16/fp16; con solo 3B parametros activos por token, el coste de computo por paso es mucho menor que el de un modelo denso de 35B.
- La cache KV se reduce respecto a modelos densos gracias a la atencion lineal y dispersa: presupuesto de atencion de 512 bloques o 2048 tokens, con 2 cabezas KV en Qwen Sparse Attention.
- GPU recomendadas: no disponibles en la informacion proporcionada. Los frameworks citados oficialmente para servir el modelo son SGLang, vLLM y TokenSpeed.
- Compatibilidad con GPU de consumo: la model card no certifica configuraciones; la memoria del checkpoint completo (113,7 GB) excede la VRAM de una unica GPU de consumo de 24 GB, por lo que en ese escenario seria necesario cuantizar o repartir por capas, sin cifras oficiales publicadas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed; tambien existe el servicio gestionado Qwen Cloud con el nombre `qwen4-35b-a3b`. Se incluye una guia de SGLang (Qwen4-35B-A3B Cookbook) enlazada desde la model card.
- Latencia y throughput estimados: no disponibles. La model card afirma que actualizo el modulo MTP el 2026/12/07 para mejorar la velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hub `per2124/Qwen4-35B-A3B`; servicio Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen (modelo insignia ultra-disperso) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos numericos comparados en la informacion proporcionada que permitan contrastar rendimiento con modelos densos o MoE equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. La model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no disponible como evaluacion; el uso en tareas factuales requiere verificacion externa.
- Codigo de evaluacion no textual: las puntuaciones solo aparecen como imagen, lo que impide auditar los numeros sin abrir el recurso.
- Despliegue: la model card advierte de que la eficiencia y el throughput varian significativamente entre frameworks y recomienda versiones recientes.
- Carga de GPU: los 20B parametros de n-gram embeddings y los 2B de MTP incrementan el tamano total del checkpoint (56.823.261.843 parametros, 113,7 GB) por encima de los 35B nominales; el presupuesto de memoria debe calcularse sobre el checkpoint completo, no solo sobre el LM.
- Procedencia del repositorio: el espacio pertenece al usuario `per2124`, no a la organizacion oficial de Qwen, con 0 descargas y 0 likes; debe validarse la coincidencia de pesos y configuracion con el repositorio oficial antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales (aviso de licencia y atribucion); no se detallan condiciones adicionales.
- Idiomas: no disponible; no se garantiza la cobertura multilingual.
- Capacidades de tool calling y agentes: la model card hace referencia a las herramientas integradas del servicio Qwen Cloud, no garantiza que el checkpoint abierto incluya herramientas nativas.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/per2124/Qwen4-35B-A3B
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card; no disponible la URL completa)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
