# taoli96428/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por taoli96428 en Hugging Face, construido sobre la arquitectura Qwen4 de Alibaba. Se trata de un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embedding n-gram y 2.000 millones del modulo de prediccion multi-token (MTP). Su rasgo mas distintivo es una ventana de contexto nativa de 1.048.576 tokens, disenada para cargas de trabajo agenticas de largo horizonte.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema hibrido de 40 capas, lo que reduce drasticamente la huella de cache KV en secuencias largas. Incorpora ademas embeddings n-gram de hasta 10 millones de bigramas y trigramas en la capa 2, una tecnica que mejora la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador.

Es relevante ahora porque representa la apertura de la serie Qwen4 tras el lanzamiento de Qwen4-Max, y porque combina capacidades multimodales (image-text-to-text), agenticas y de codigo en un modelo con licencia Apache 2.0 y pesos en formato Transformers. No obstante, el repositorio no incluye resultados de benchmarks en formato textual ni informacion sobre idiomas soportados, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision, embeddings n-gram y MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B embedding n-gram + 2B MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos de configuracion: dimension oculta 2048, 40 capas, embedding de tokens 248320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en capa 2), 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128, 16 cabezas de atencion dispersa para Q y 2 para KV con dimension 256, presupuesto del indexador de 512 bloques o 2048 tokens, 256 expertos con dimension intermedia 512, residual con compuerta de 4 ramas y rango de cuello de botella 256, y 1 capa MTP entrenada con multiples pasos.

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido poco habitual: de las 40 capas, el patron se repite en bloques de 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Gated DeltaNet aporta atencion lineal con 32 cabezas para V y 16 para QK, mientras que Qwen Sparse Attention implementa un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida que selecciona un presupuesto de 512 bloques (2048 tokens) por paso. Esta combinacion busca mantener calidad en contextos de un millon de tokens con un coste de cache muy inferior al de la atencion completa.

La capa MoE cuenta con 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido, lo que explica los 3B parametros activos sobre 35B en el LM. Los embeddings n-gram (10 millones de bigramas y trigramas inyectados en la capa 2) mejoran la modelizacion del lenguaje sin coste adicional de computo. El modulo MTP de una capa, entrenado con multiples pasos, habilita decodificacion especulativa para acelerar la generacion; segun la model card, se actualizo el 7 de diciembre de 2026 para mejorar la velocidad sin alterar los pesos principales ni la calidad de salida.

El modelo ha pasado por preentrenamiento y postentrenamiento. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO; la model card menciona niveles de esfuerzo de razonamiento ("effort levels") claramente separados, lo que sugiere un postentrenamiento orientado a controlar la verbosidad del razonamiento, pero sin especificar la metodologia.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables y pensamiento mas conciso por nivel.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante codificador de vision integrado.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multi-paso y entrega de trabajo prolongado.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades multimodales de documento y graficos (el benchmark ChartoGraphy evalua interpretacion de graficos).
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas breve por ronda.
- Contexto extremo de hasta 1.048.576 tokens para conversaciones y documentos muy largos.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes autonomos de larga duracion: el modelo puede mantener un plan de trabajo durante horas o dias gracias a su contexto nativo de 1M de tokens y a su entrenamiento orientado a tareas sostenidas, adecuado para automatizacion de flujos de oficina y knowledge work.
- Desarrollo frontend asistido: con soporte de codigo y vision, puede interpretar capturas de diseno y generar componentes de interfaz, integrándose en pipelines de CI/CD mediante tool calling.
- Analisis de repositorios completos: la ventana de 1M tokens permite cargar un proyecto entero (codigo, issues y documentacion) y responder preguntas transversales sin troceado agresivo.
- Procesamiento de documentos extensos con imagenes: contratos, informes financieros o manuales tecnicos con tablas y graficos, aprovechando el codificador de vision y el contexto largo.
- Atencion al cliente automatizada multi-turno: el contexto extendido permite conservar el historial completo de la conversacion y el perfil del cliente, con function calling para consultar sistemas internos.
- Generacion de codigo en produccion: integrable con vLLM, SGLang o TokenSpeed para servir peticiones concurrentes; el modulo MTP acelera la decodificacion en cargas de alta demanda.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras en entregables creativos con software profesional, util para generar scripts de herramientas DCC y logica de juego.
- Despliegue autoalojado con requisitos de privacidad: al publicarse con licencia Apache 2.0 y pesos Transformers, puede ejecutarse en infraestructura propia sin dependencia de API externa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Qwen4-35B-A3B Benchmark Results) pero no presenta los valores en formato textual, por lo que no es posible reproducirlos aqui. Los benchmarks mencionados en las notas de la imagen son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de Qwen para flujos industriales y profesionales) y ChartoGraphy (evaluacion de graficos, con min_pixels de 4096x32x32).

No se han publicado resultados de benchmarks en formato numerico en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 113,7 GB en safetensors, lo que corresponde aproximadamente a los 56.800 millones de parametros en precision de 16 bits. En BF16 se necesitan del orden de 110-120 GB de VRAM solo para pesos, mas cache KV.
- Cuantizacion: no se documentan tipos de cuantizacion oficiales; al ser un modelo MoE con 3B activos, una cuantizacion a 4 bits (si se genera con herramientas de la comunidad) reduciria los pesos a unos 28-30 GB, pero este dato no esta confirmado por el autor.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 8 x H100 80 GB o 8 x A100 80 GB; en una sola GPU de 80 GB no cabe en BF16 sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16. Solo seria viable en consumer GPU mediante cuantizacion agresiva no documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card; se recomienda usar las versiones mas recientes de cada framework. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La arquitectura esta disenada para reducir la cache KV en secuencias largas y el modulo MTP acelera la generacion, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Pesos en HF, API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie Qwen4 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Citado como predecesor de la arquitectura |

La informacion disponible solo permite comparar con Qwen4-Max (modelo insignia de la misma familia, descrito como ultra-disperso para aplicaciones agenticas de largo horizonte) y con Qwen3.8-Flash-Next (mencionado como punto de partida de la adopcion comunitaria de la arquitectura Qwen4). No se proporcionan especificaciones numericas de ninguno de los dos, ni de alternativas de otros fabricantes, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al no especificarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de dominio o idioma.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, mantiene riesgo inherente, especialmente en tareas de codigo y datos factuales.
- Idiomas: no se declara la lista de idiomas soportados, lo que impide garantizar calidad fuera del ingles y el chino sin evaluacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni clausulas de responsabilidad especificas; conviene revisar los terminos del servicio Qwen Cloud si se usa la API oficial.
- Estado del repositorio: cero descargas y cero interacciones en el momento de la ficha; el modelo no cuenta con validacion comunitaria publica.
- Benchmarks: los resultados solo estan disponibles como imagen, sin valores textuales verificables, y varios provienen de leaderboards externos (Artificial Analysis, Mercor) con metodologias propias.
- Hardware: el tamano en BF16 (113,7 GB) exige infraestructura multi-GPU; no hay guias oficiales de cuantizacion para consumer GPU.
- Contexto largo: aunque la ventana nativa es de 1M tokens, no se documenta el rendimiento real (precision y latencia) a esa longitud maxima.
- Etiquetas think: la model card menciona niveles de esfuerzo de razonamiento, pero no detalla como se controlan en la practica ni su impacto en coste.

## Enlaces

- Hugging Face: https://huggingface.co/taoli96428/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
