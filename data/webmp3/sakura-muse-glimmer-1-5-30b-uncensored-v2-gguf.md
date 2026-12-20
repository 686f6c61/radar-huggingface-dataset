# webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF es una cuantizacion en formato GGUF del modelo Muse-Glimmer-1.5-30B, una variante con el comportamiento de rechazo reducido (abliterated) publicada por el usuario webmp3. El modelo original, desarrollado por meta-models, es un transformer denso de aproximadamente 27.850 millones de parametros, con capacidad de entrada de texto, imagen y video, y una ventana de contexto superior a 1 millon de tokens. Esta version GGUF esta pensada para su ejecucion en llama.cpp, con cuantizaciones desde Q4_K_M (16,9 GB) hasta Q8_0 (29,6 GB).

El modelo base sin modificar esta orientado a tareas de programacion y trabajo con agentes. La variante "heretic-v2" de meepen aplica una edicion pequena sobre parte de las matrices de pesos para reducir las negativas a responder, y esta release de webmp3 se limita a convertir y cuantizar esos pesos editados a GGUF. Es relevante ahora porque permite ejecutar en hardware de consumo un modelo de 30B con contexto muy largo y capacidades multimodales, aunque con las advertencias propias de un modelo modificado y sin benchmarks de calidad publicados para esta version concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura del modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens segun la model card del modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF); proyector de vision en BF16; drafter de decodificacion especulativa en INT4-Q4_K |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta sin modificar) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~27,85B de parametros con capacidad multimodal de entrada (texto, imagen y video) y una ventana de contexto declarada de mas de 1 millon de tokens. Incluye un proyector de vision (mmproj) en BF16 de 3,9 GB y un drafter de decodificacion especulativa (dflash) en INT4 de 1,9 GB, ambos de Meta y sin modificar en esta release. La model card menciona un modo de razonamiento configurable por peticion con niveles low, medium, high y xhigh (por defecto xhigh), con temperatura recomendada de 1.0, top_p 0.95 y top_k 64.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La modificacion "abliterated" de la variante heretic-v2 consiste en una edicion pequena de parte de las matrices de pesos que reduce el comportamiento de rechazo; segun el autor del modelo fuente, en peticiones daninas retenidas el modelo original produce frases de rechazo en 100 de 100 casos frente a 6 de 100 en esta variante sin razonamiento (8 de 100 con razonamiento low, 2 de 100 en un segundo conjunto y 10 de 100 en 100 peticiones multilingues en frances, italiano, japones, coreano y ruso). En peticiones benignas, la divergencia KL del primer token respecto al original es de 0,043. Estas cifras fueron medidas por el autor del modelo fuente sobre pesos BF16 servidos en 4 bits o FP8, no sobre estos archivos GGUF, y no han sido reproducidas por el publicador de esta cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (1M+ tokens declarados).
- Entrada multimodal de imagen y video mediante el proyector de vision (no probado en esta release).
- Razonamiento con esfuerzo configurable por peticion (low, medium, high, xhigh).
- Programacion y tareas de agentes, segun la descripcion del modelo base.
- Decodificacion especulativa mediante el drafter dflash de Meta (no probado en esta release).
- Comportamiento de rechazo reducido respecto al modelo original (abliterated).
- Soporte de plantilla de chat estilo Jinja (`--jinja` en llama.cpp).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o terminales mediante llama.cpp con plantilla Jinja y contexto de 32K o superior, aprovechando su orientacion a codigo y su capacidad de razonamiento configurable para ajustar el coste computacional por consulta.
- Analisis de documentos extensos: con una ventana declarada de 1M+ tokens, es adecuado para resumir o consultar repositorios de codigo, libros tecnicos o expedientes largos en una sola pasada sin troceado agresivo.
- Agentes autonomos en local: el soporte de razonamiento multi-paso y la posibilidad de usar decodificacion especulativa con el drafter dflash permiten reducir latencia en bucles de agente ejecutados sobre GPU de consumo.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo, siempre que se respete la politica de uso de Meta incluida en el repositorio.
- Prototipado multimodal en local: con el proyector mmproj BF16 se pueden probar tareas de descripcion de imagenes o video, aunque el autor advierte de que esta funcionalidad no ha sido probada en esta release.
- Despliegue en entornos sin GPU de datacenter: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,8 GB) permiten ejecutar un modelo de 30B en estaciones de trabajo con 24 GB de VRAM o incluso en CPU con suficiente RAM, usando llama-server o llama-cli.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generados en cadena, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU u otros) para esta version modificada en la informacion disponible. La model card indica explicitamente que el autor del modelo fuente no reporta benchmarks de calidad para la variante heretic-v2, y que Meta advierte de que sus resultados de evaluacion no deben asumirse validos para modelos modificados.

Los unicos datos cuantitativos disponibles son las mediciones de rechazo del autor fuente, resumidas en la seccion de arquitectura y entrenamiento, y una prueba de humo realizada por el publicador en CPU con una cuantizacion Q2_K no publicada, en la que el modelo respondio "Paris" a la pregunta por la capital de Francia.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni proyector): Q4_K_M ~16,9 GB; Q5_K_M ~19,8 GB; Q6_K ~22,9 GB; Q8_0 ~29,6 GB. El proyector de vision anade ~3,9 GB si se usa entrada multimodal.
- GPU recomendadas: para Q4_K_M, GPUs de 24 GB como RTX 4090 o RTX 3090 permiten cargar los pesos con margen limitado para KV cache; para Q8_0 se requiere una GPU de 32 GB o superior (A100 40 GB, H100, RTX 5090 si dispone de 32 GB). En A100/H100 de 80 GB caben todas las cuantizaciones con contexto amplio.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M sobre GPUs de 24 GB, con contexto moderado (la model card usa 32K en los ejemplos). Contextos cercanos a 1M requieren mucha mas memoria para KV cache y no son viables en GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), cualquier programa compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. No se han publicado mediciones de velocidad para estos archivos. La decodificacion especulativa con el drafter dflash puede reducir latencia, pero el publicador no la ha probado sobre estos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF (este) | ~27,85B denso | 1M+ (declarado) | Texto, imagen, video | Apache 2.0 + politica de uso de Meta | GGUF en Hugging Face, 1474 descargas |
| Muse-Glimmer-1.5-30B (original, meta-models) | ~27,85B denso | 1M+ (declarado) | Texto, imagen, video | Apache 2.0 + politica de uso de Meta | Pesos originales en Hugging Face |
| meepen/Muse-Glimmer-1.5-30B-heretic-v2 | ~27,85B denso | 1M+ (declarado) | Texto, imagen, video | Apache 2.0 + politica de uso de Meta | BF16 en Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es el modelo original: los pesos fueron editados (variante heretic-v2) y recuantizados, por lo que la calidad difiere ligeramente y no existe medicion de calidad publicada para estos archivos.
- Los archivos publicados no han sido probados por el publicador: la unica prueba de inferencia se hizo con una cuantizacion Q2_K no publicada en un runner de CPU; los archivos Q4_K_M a Q8_0 quedan marcados como "untested by us".
- La entrada de imagen y video no ha sido probada en esta release, y la model card advierte de que la mayoria de builds de llama.cpp aun no soportan el proyector; de ahi el flag `--no-mmproj` en el ejemplo de ejecucion.
- La decodificacion especulativa con el drafter dflash no ha sido probada sobre estos archivos; el drafter fue creado para los pesos INT4 de Meta.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion para esta variante.
- Sesgos: no hay informacion sobre sesgos conocidos; al tratarse de un modelo abliterated, es esperable una menor adherencia a salvaguardas de contenido, lo que traslada al operador la responsabilidad de moderacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se incluye sin modificar la politica de uso de Meta (USAGE_POLICY.md), que debe revisarse y respetarse.
- Idiomas: no se enumeran idiomas soportados; las mediciones del autor fuente sobre rechazos multilingues cubren frances, italiano, japones, coreano y ruso, pero no constituyen una declaracion de cobertura linguistica.
- Contexto: aunque se declara 1M+ tokens, los ejemplos de ejecucion usan 32K y no hay mediciones de rendimiento a contextos largos en esta release.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base editado (heretic-v2): https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
