# webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF es una redistribucion comunitaria en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, con su comportamiento de rechazo reducido mediante una edicion parcial de matrices de pesos (tecnica conocida como abliteration). El modelo base es un transformer denso de aproximadamente 30.000 millones de parametros (27.854.794.240 segun los metadatos del Hub) con entrada multimodal de texto, imagen y video, y una ventana de contexto superior al millon de tokens, orientado a tareas de codigo y agentes.

El autor de esta ficha (webmp3) no ha realizado la edicion de pesos: unicamente ha convertido a GGUF y cuantizado los pesos BF16 publicados por el autor del modelo fuente. Se ofrecen ocho cuantizaciones entre 10,7 GB y 29,6 GB, ademas del proyector de vision BF16 sin modificar y un drafter de decodificacion especulativa INT4. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia practica radica en que permite ejecutar en hardware de consumo un modelo de 30B con contexto muy largo mediante llama.cpp, aunque con la advertencia de que las cuantizaciones pequenas degradan la calidad y de que el autor no ha medido el rendimiento de los ficheros publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video), segun la model card del modelo base |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens segun la documentacion del modelo base; el ejemplo de ejecucion usa 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS, Q2_K (las tres ultimas con imatrix); proyector de vision en BF16; drafter especulativo en INT4-Q4_K |
| Idiomas soportados | No disponibles en los metadatos del Hub; el autor cita pruebas en ingles, frances, italiano, japones, coreano y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos fuente BF16 |
| Tamano del repositorio | 130,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Descargas / likes | 6.075 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-20 |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B de Meta, es un transformer denso de unos 30.000 millones de parametros disenado para entrada multimodal de texto, imagen y video, con una ventana de contexto de mas de un millon de tokens y orientacion a programacion y flujos agente. La model card del modelo base menciona un proyector de vision independiente (mmproj) y un drafter de decodificacion especulativa (dflash) para acelerar la inferencia; el autor de esta redistribucion incluye ambos sin modificar.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF o DPO. La modificacion aplicada por el autor del modelo fuente consiste en una edicion pequena de parte de las matrices de pesos para reducir el comportamiento de rechazo (abliteration), publicada como pesos BF16 a partir de los cuales se generan estas cuantizaciones. El autor de la ficha no ha reproducido las mediciones del modelo fuente ni ha evaluado la calidad de los ficheros GGUF publicados; las cifras de reduccion de rechazo (100/100 rechazos en el original frente a 6/100 sin razonamiento en el modelo editado, y 8/100 con razonamiento bajo) son mediciones del autor del modelo fuente sobre sus propios pesos BF16 servidos en 4 bits o FP8, no sobre estos GGUF.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`), ajustables por peticion.
- Entrada multimodal de imagen y video, siempre que se use el proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` y una compilacion de llama.cpp que lo soporte; el autor no ha probado esta ruta.
- Codigo y tareas de programacion, segun la descripcion del modelo base ("built for coding and agent work").
- Flujos de agente y razonamiento multi-paso, con los niveles de esfuerzo de razonamiento como control.
- Contexto muy largo (1M+ tokens segun el modelo base), aunque las pruebas publicadas por el autor usan 32.768 tokens.
- Decodificacion especulativa opcional con el drafter `dflash` incluido (comando adaptado de los ficheros de Meta, no probado por el autor sobre estos GGUF).
- Multilingue: el autor cita pruebas con peticiones en frances, italiano, japones, coreano y ruso, sin listado oficial de idiomas.
- Comportamiento de rechazo reducido respecto al modelo original, con las cifras del autor del modelo fuente.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo con un contexto de 32.768 tokens (o mayor con la configuracion adecuada) en una estacion de trabajo con GPU de 24 GB usando Q4_K_M, lo que permite integrarlo en editores y flujos de desarrollo sin depender de API externas.
- Agente autonomo multi-paso: los niveles de esfuerzo de razonamiento (`low` a `xhigh`) permiten ajustar el coste de inferencia segun la complejidad de la tarea, y el soporte de contexto largo facilita mantener el estado de tareas largas con muchos ficheros o herramientas.
- Analisis de documentos extensos: la ventana de 1M+ tokens del modelo base permite procesar bases de codigo completas o informes largos en una sola pasada, siempre que la memoria disponible permita la longitud de contexto configurada.
- Atencion al cliente y conversacion multi-turno: el formato conversacional y los parametros de muestreo recomendados (temperatura 1.0, top_p 0.95, top_k 64) estan pensados para dialogos abiertos; el comportamiento de rechazo reducido es relevante en dominios donde el modelo original rechazaba peticiones legitimas.
- Procesamiento de imagen y video en local: con el proyector BF16 y una build de llama.cpp compatible, el modelo puede describir o analizar imagenes y video, aunque el autor advierte de que no ha probado esta ruta.
- Despliegue en servidor con API compatible con OpenAI: la etiqueta `endpoints_compatible` y `llama-server` permiten exponer el modelo como servicio HTTP para integrarlo en aplicaciones existentes.
- Experimentacion en investigacion sobre seguridad y alineacion: la comparativa entre el modelo original y la version con rechazo reducido (KL 0.043 en el primer token sobre peticiones inocuas, segun el autor del modelo fuente) sirve para estudiar el efecto de la abliteration en modelos de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de estos ficheros GGUF en la informacion disponible. El autor indica explicitamente que no ha medido la calidad de ninguna de las cuantizaciones y que el autor del modelo fuente no reporta benchmarks de calidad como MMLU para la version editada. La model card incluye una imagen con los benchmarks publicados por Meta para el modelo original (no reproducidos aqui como tabla porque no se dispone de los valores numericos en el texto), y advierte de que Meta senala que sus resultados de evaluacion no deben asumirse validos para modelos modificados.

| Medicion | Modelo original | Modelo editado (segun autor del modelo fuente) |
|---|---|---|
| Rechazos en 100 peticiones daninas, sin razonamiento | 100/100 | 6/100 (0 rechazos reales en ingles tras revision manual) |
| Rechazos con razonamiento bajo | No disponible | 8/100 en un conjunto, 2/100 en un segundo conjunto |
| Rechazos en 100 peticiones multilingues (FR, IT, JA, KO, RU) | No disponible | 10/100 (4 en frances) |
| Divergencia KL en peticiones inocuas (primer token) | Referencia | 0.043 |

## Requisitos de hardware

- VRAM estimada para inferencia, segun el tamano de los ficheros publicados: Q2_K 10,7 GB; IQ3_XXS 11,1 GB; Q3_K_M 13,7 GB; Q4_K_M 16,9 GB; Q5_K_M 19,8 GB; Q6_K 22,9 GB; Q8_0 29,6 GB. A esto hay que sumar la memoria para el contexto KV; el ejemplo del autor usa 32.768 tokens, que anade varios GB adicionales.
- El proyector de vision BF16 ocupa 3,9 GB adicionales y el drafter especulativo INT4 1,9 GB.
- GPU recomendadas: el autor no publica recomendaciones. Por tamano, Q4_K_M (16,9 GB) cabe en GPU de 24 GB (RTX 4090, RTX 3090, A5000) con contexto moderado; Q8_0 (29,6 GB) requiere GPU de 40 GB o mas (A100 40GB, A100 80GB, H100). Las cuantizaciones Q2_K a Q3_K_M pueden caber en GPU de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores, y en GPUs de 12-16 GB con Q3_K_M o IQ3_XXS, siempre con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), con soporte de `--jinja`, `--no-mmproj`, `--spec-type draft-dflash2`, `-ngl` y `-fa on` para decodificacion especulativa. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El unico test de inferencia reportado es en CPU con el fichero Q2_K, que completo la pregunta "What is the capital of France?" con "Paris"; los ficheros mayores no se probaron por falta de memoria en el runner del autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. A nivel de ficha tecnica, las alternativas naturales serian el modelo original `meta-models/Muse-Glimmer-1.5-30B` (mismos parametros y contexto, sin edicion de rechazo, con benchmarks publicados por Meta) y la cuantizacion GGUF de mradermacher `Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF` (misma fuente de pesos editados, con imatrix propia). La diferencia principal frente al original es el comportamiento de rechazo reducido y la ausencia de benchmarks de calidad en la version editada; frente a la de mradermacher, el autor de esta ficha reutiliza su imatrix sin cambios para Q3_K_M, IQ3_XXS y Q2_K.

| Modelo | Parametros | Contexto | Edicion de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF | ~27,9B | 1M+ (base) | Si (abliteration) | Apache 2.0 | GGUF en HF, 8 cuantizaciones |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | 1M+ | No | No disponible en la informacion | Modelo base en HF |
| mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF | ~30B | 1M+ (base) | Si | No disponible en la informacion | GGUF en HF, fuente de la imatrix |

## Limitaciones y advertencias

- No es el modelo original: los pesos fueron editados y recuantizados, por lo que la calidad difiere ligeramente y el autor no ha medido la calidad de ninguno de los ficheros publicados.
- Las cifras de reduccion de rechazo provienen del autor del modelo fuente sobre sus pesos BF16 servidos en 4 bits o FP8, no de estos GGUF, y no han sido reproducidas por el autor de la ficha.
- El autor no ha probado la mayoria de los ficheros: solo verifico Q2_K en CPU con una unica pregunta; el resto esta marcado como "untested by us".
- La entrada de imagen y video requiere el proyector BF16 y una build de llama.cpp que lo soporte; el autor no ha probado esta ruta, y por eso el comando recomendado usa `--no-mmproj`.
- El drafter especulativo fue creado para los pesos INT4 de Meta, no para estos GGUF; el comando de decodificacion especulativa esta adaptado y no probado.
- La reduccion de rechazo implica que el modelo puede responder a peticiones daninas o sensibles que el original rechazaba, lo que traslada al operador la responsabilidad de filtrado y moderacion en produccion.
- Las cuantizaciones de 3 y 2 bits (Q3_K_M, IQ3_XXS, Q2_K) conllevan perdida de calidad, que el autor describe como clara en Q2_K.
- No hay listado oficial de idiomas soportados; las pruebas multilingues del autor cubren cinco idiomas ademas del ingles.
- La licencia Apache 2.0 se hereda del modelo base, pero la edicion de pesos y la redistribucion comunitaria no estan avaladas por Meta, que declara que sus resultados de evaluacion no deben asumirse validos para modelos modificados.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Imatrix de referencia (mradermacher): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF/tree/bfa9d061bdb730eece78331f4291b26e12f52340
