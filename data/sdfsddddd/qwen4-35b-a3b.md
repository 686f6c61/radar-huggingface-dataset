# sdfsddddd/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo causal de lenguaje multimodal (texto e imagen) con arquitectura MoE dispersa de la serie Qwen4, publicado en el Hub bajo el identificador sdfsddddd/Qwen4-35B-A3B. La model card lo presenta como un modelo post-entrenado en formato Transformers, compatible con vLLM, SGLang y TokenSpeed. Su diseno hibrido combina atencion lineal (Gated DeltaNet) y atencion dispersa con indexador, lo que reduce la huella de cache y permite una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35B parametros con 3B activos, mas 20B de embeddings n-gram y 2B de un modulo de prediccion multi-token (MTP), lo que eleva el total de pesos a 56.823.261.843 parametros segun los metadatos del Hub. El repositorio ocupa 113,7 GB. Incluye un codificador de vision, por lo que su pipeline es image-text-to-text: acepta imagenes y texto y genera texto.

Su relevancia ahora es que la serie Qwen4 se orienta a tareas agente de largo horizonte, con enfasis declarado en eficiencia de tokens, desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales. La model card menciona compatibilidad con motores de servicio de produccion y una version gestionada bajo el nombre qwen4-35b-a3b en Qwen Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion lineal (Gated DeltaNet) + atencion dispersa (Qwen Sparse Attention) + MoE + embeddings n-gram + MTP, con codificador de vision |
| Parametros totales | 56.823.261.843 (35B del LM + 20B de embeddings n-gram + 2B de MTP, segun la model card) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision completa o de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, compatible con vLLM, SGLang y TokenSpeed) |

Detalles adicionales de arquitectura recogidos en la model card:

| Componente | Valor |
|---|---|
| Dimension oculta | 2048 |
| Capas | 40 |
| Disposicion de capas | 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Embedding de tokens | 248.320 (con padding) |
| Embeddings n-gram | 10.000.000 (bigramas y trigramas en la capa 2) |
| Cabezas de Gated DeltaNet | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de Qwen Sparse Attention | 16 para Q, 2 para KV; dimension 256; RoPE 64 |
| Indexador | MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; dimension 128; presupuesto de 512 bloques o 2048 tokens |
| Expertos MoE | 256 expertos, 8 enrutados + 1 compartido activos; dimension intermedia 512 |
| Residual con compuerta | 4 ramas, rango de cuello de botella 256 |
| Salida LM | 248.320 (con padding) |
| MTP | 1 capa, entrenada con varios pasos |

## Arquitectura y entrenamiento
El modelo es un transformer causal multimodal con codificador de vision. La columna vertebral del lenguaje alterna bloques de Gated DeltaNet, un mecanismo de atencion lineal que sustituye a la atencion completa en la mayoria de capas, con bloques de Qwen Sparse Attention, una atencion dispersa con indexador MQA que limita el calculo a un presupuesto de 512 bloques o 2048 tokens. Cada bloque se cierra con una capa MoE de 256 expertos, de los cuales se activan 8 enrutados y 1 compartido, con dimension intermedia de 512. Estas piezas estan organizadas en 40 capas segun el patron 3:1 (tres bloques de Gated DeltaNet por cada uno de atencion dispersa).

Ademas de la atencion, la arquitectura incorpora dos mecanismos de calidad sin coste extra de computo declarado: una tabla de embeddings n-gram de 10 millones de entradas aplicada en la capa 2 (eficaz para recall de secuencias frecuentes) y un modulo MTP de una capa entrenado con varios pasos para decodificacion especulativa. La model card indica que en diciembre de 2026 se actualizo el modulo MTP para mejorar la velocidad de generacion, sin cambios en los pesos principales.

Sobre el entrenamiento, la model card solo indica que hubo dos fases, pre-entrenado y post-entrenado, y que el modelo se construyo con las mismas tecnicas que la serie Qwen4. No se detalla el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO; esa informacion consta como no disponible.

## Capacidades
- Generacion de texto multimodal: acepta imagenes y texto (pipeline image-text-to-text).
- Razonamiento y resolucion de tareas con modo de pensamiento configurable por niveles de esfuerzo; la model card indica peticiones mas concisas por ronda en todos los niveles.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos mediante herramientas profesionales.
- Capacidades agente de largo horizonte: tareas prolongadas con varias rondas de interaccion y ejecucion de herramientas.
- Modulo MTP de prediccion multi-token para acelerar la decodificacion.
- Ventana de contexto de 1.048.576 tokens nativa con cache reducida gracias a la atencion lineal.
- No se especifican desde la informacion disponible los idiomas cubiertos, la existencia de soporte nativo de function calling ni capacidades de audio.

## Casos de uso
- Asistencia de conocimiento de largo plazo: el modelo puede mantener un hilo de trabajo con cientos de miles de tokens de historial y documentos, gracias a la ventana nativa de 1.048.576 tokens y al cache reducido de la atencion lineal, cosa que permite documentar sesiones completas sin truncar.
- Desarrollo frontend asistido: el modelo genera y modifica codigo de interfaz a partir de capturas o maquetas, apoyandose en el codificador de vision y en el patron de llamadas a herramientas para ejecutar y validar cambios.
- Pipelines de modelado 3D y juegos: el modelo puede actuar como agente que escribe scripts de las herramientas de modelado y edita escenas de forma iterativa, dada su orientacion explicita a estos flujos en la model card.
- Atencion a usuarios con imagenes: soporta turnos conversacionales en los que el usuario envia capturas de pantalla o fotos y el modelo responde con diagnostico o instrucciones, gracias al pipeline image-text-to-text.
- Investigacion sobre documentos extensos: extraccion y sintesis de informacion de expedientes, informes legales o manuales tecnicos que superan ampliamente el contexto de modelos clasicos de 128.000 tokens.
- Automatizacion de flujos de trabajo de oficina: la model card declara un benchmark propio, Work360, orientado a flujos industriales y profesionales; el modelo puede encadenar pasos de un proceso administrativo con llamadas a herramientas.
- Servicio en produccion de alto rendimiento: desplegable con SGLang, vLLM o TokenSpeed, y con una oferta gestionada en Qwen Cloud bajo el nombre qwen4-35b-a3b para entornos que no quieran mantener infraestructura.

## Benchmarks y rendimiento
La model card incluye un grafico de resultados de benchmark enlazado externamente (image del dominio qianwen-res, archivo score.png), pero los valores numericos no aparecen en el texto proporcionado. Se citan las siguientes fuentes y benchmarks, sin cifras disponibles: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis); APEX-Agents v1.1 (leaderboard de Mercor); Work360 (benchmark propio de Qwen para flujos industriales y profesionales) y ChartoGraphy (evaluado con min_pixels de 4096 x 32 x 32).

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- Pesos: el repositorio ocupa 113,7 GB en safetensors, lo que refleja los 35B del LM, los 20B de embeddings n-gram y los 2B de MTP incluidos en el total de 56.823.261.843 parametros.
- VRAM para inferencia: no disponible de forma explicita en la model card. Por el tamano de pesos, la precision completa exige al menos 2 GPU de 80 GB; con cuantizacion a 8 bits el rango estimado se situa en torno a 60-70 GB y con cuantizacion a 4 bits en torno a 35-40 GB. Estas cifras son estimaciones del editor y no datos oficiales.
- GPU recomendadas: no especificadas; por sus requisitos de memoria, el modelo encaja con H100 80 GB, H200, A100 80 GB y B200 para precision completa. Con cuantizacion a 4 bits puede ejecutarse en una GPU consumer de 48 GB (RTX 6000 Ada / RTX 4090 x2). No cabe en una RTX 4090 de 24 GB ni en una RTX 4080 de 16 GB en precision completa.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed segun la model card; tambien existe servicio gestionado en Qwen Cloud. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varia mucho entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP (3B activos) | 1.048.576 tokens | Apache 2.0 | Hibrido Gated DeltaNet + atencion dispersa, multimodal, MTP |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado en la model card como predecesor de la serie Qwen4 |
| Qwen4-Max | No disponible | No disponible | No disponible | Flagship de la serie Qwen4, ultra-disperso, orientado a agentes de largo horizonte |

No se dispone de datos publicados de comparativas con otros modelos fuera de la serie Qwen. No disponibles.

## Limitaciones y advertencias
- Publicacion comunitaria: el identificador del repositorio es sdfsddddd/Qwen4-35B-A3B, con 0 descargas y 0 likes y fecha de creacion de diciembre de 2026. Conviene verificar la autoria frente a los repositorios oficiales de Qwen antes de usarlo en produccion.
- Idiomas soportados no documentados: la model card no detalla la cobertura linguistica, por lo que su calidad multilingue no puede garantizarse sin evaluacion propia.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de fidelidad ni de tasas de invencion; aplica el riesgo habitual de los modelos de lenguaje y de los pipelines con imagenes.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, no se aportan resultados de evaluacion en ventanas largas ni pruebas de degradacion del recall; las cifras de calidad en contextos muy extensos no estan disponibles.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar los archivos de licencia del repositorio al descargarlo.
- Sesgos: no se menciona documentacion sobre sesgos, seguridad ni filtros de contenido.
- Modo de pensamiento: la model card indica que el razonamiento es mas conciso en todos los niveles de esfuerzo; en aplicaciones sensibles puede ser necesario revisar los registros de razonamiento.
- Hardware: el repo de 113,7 GB y la carga en memoria de 56.823.261.843 parametros excluyen el despliegue en GPU de 24 GB sin cuantizacion.
- Evaluacion: los benchmarks citados provienen de terceros (Artificial Analysis, Mercor) y de un benchmark propio de Qwen (Work360); no se ofrecen resultados reproducibles en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/sdfsddddd/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Grafico de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
