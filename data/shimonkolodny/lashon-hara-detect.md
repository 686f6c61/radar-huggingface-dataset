# shimonkolodny/lashon-hara-detect

## Resumen

Lashon Hara Detect es una familia de seis modelos de clasificación de texto desarrollada por el usuario de Hugging Face shimonkolodny. Su tarea es detectar "lashon hara" (literalmente "lengua malvada" en hebreo, el habla prohibida por la halajá) en texto mostrado en pantalla, distinguiéndolo de casos que se le parecen pero están permitidos, como la crítica constructiva directa, las advertencias para proteger a alguien de un daño (to'eles), las referencias honestas o el estudio de las propias leyes. La familia se organiza en seis carpetas por nivel de recursos: mobile-legacy, mobile-lite, mobile-flash, pc, server-small y server, cada una con su propio README y licencia.

El modelo principal del repositorio, según los pesos en safetensors, tiene 2.697.198.592 parámetros (aproximadamente 2,7 mil millones), lo que lo sitúa en la gama de modelos pequeños-medianos aptos para despliegue en una sola GPU o incluso en hardware de consumo con cuantización. El repositorio ocupa 49,6 GB e incluye pesos en formatos onnx, safetensors y gguf, lo que sugiere artefactos preparados para inferencia en CPU, GPU y entornos ligeros.

La relevancia actual del proyecto es doble: por un lado, aborda una tarea de clasificación culturalmente específica y con matices halájicos que exige distinguir entre habla prohibida y habla permitida; por otro, lo hace con una familia de modelos escalonada por coste computacional, desde un modelo casi en tiempo real sin GPU hasta uno de servidor para procesamiento por lotes. La model card advierte explícitamente de que es una ayuda de cribado y no un dictamen halájico: las cuestiones reales debe decidirlas un rabino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 2.697.198.592 (segun safetensors del repositorio principal) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos gguf, lo que implica cuantizaciones GGUF, pero no se detallan los niveles) |
| Idiomas soportados | ingles y hebreo |
| Licencia | por carpeta: pc, mobile-legacy, server y server-small bajo Apache 2.0; mobile-flash y mobile-lite bajo LFM Open License v1.0 |
| Formato de pesos | onnx, safetensors, gguf |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El repositorio incluye pesos en safetensors y ONNX, y el pipeline declarado es text-classification, por lo que se trata de un modelo de clasificacion binaria que emite una de dos etiquetas: `lashon_hara` o `not_lashon_hara`. El tamano de 2,7 mil millones de parametros corresponde al modelo del repositorio principal; la familia incluye variantes de menor tamano (mobile-lite, mobile-flash) y de mayor capacidad (server), aunque no se publican sus recuentos de parametros en la informacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card si describe el objetivo de discriminacion: separar lashon hara real de casos permitidos como la critica constructiva directa, las advertencias de proteccion (to'eles), las referencias honestas y la discusion de las propias leyes. Esa distincion fina es el nucleo del problema de aprendizaje y sugiere un etiquetado cuidadoso de casos negativos dificiles, aunque no se aportan cifras sobre el corpus.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `lashon_hara` y `not_lashon_hara`.
- Deteccion de lashon hara en mensajes que van desde chats cortos hasta correos electronicos largos.
- Discriminacion frente a casos permitidos: critica constructiva directa, advertencias para proteger a alguien de un dano (to'eles), referencias honestas y estudio de las leyes.
- Soporte bilingue: ingles y hebreo.
- Familia escalonada por recursos: un modelo para hardware antiguo y de baja potencia sin GPU, variantes para GPU modesta u ordenador portatil reciente, un modelo de escritorio de alta precision y dos modelos de servidor.
- Formatos de despliegue multiples: ONNX, safetensors y GGUF, lo que permite inferencia en CPU, GPU y entornos ligeros.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes; es un clasificador, no un modelo generativo de proposito general.

## Casos de uso

- Moderacion de comentarios en comunidades y foros: el modelo puede clasificar cada mensaje entrante como lashon hara o no, y derivar los positivos a revision humana; la variante server-small es adecuada como valor por defecto para trafico constante.
- Cribado de correo electronico en entornos comunitarios: el modelo pc esta pensado para correos largos y casos sutiles, por lo que puede procesar hilos de correo completos antes de que un moderador los revise.
- Filtrado en tiempo real de chats: la variante mobile-lite ofrece cribado casi en tiempo real sin GPU en hardware antiguo, util para aplicar avisos al usuario mientras escribe.
- Herramienta de aprendizaje de las leyes de lashon hara: al distinguir habla prohibida de discusion de las propias leyes, el clasificador puede senalar ejemplos dudosos en materiales de estudio para que un docente los comente.
- Procesamiento por lotes de archivos historicos: el modelo server, el mas grande, esta indicado para cribado por lotes y pipelines de alto volumen donde prima el juicio mas cuidadoso sobre la velocidad.
- Integracion en aplicaciones de escritorio: la variante pc, con pesos ONNX y GGUF, puede ejecutarse en una estacion de trabajo con una unica GPU moderna para revisar texto en pantalla antes de publicarlo.
- Asistencia a moderadores humanos: el modelo actua como primera pasada que reduce el volumen de mensajes a revisar, dejando la decision final a una persona o, en cuestiones halajicas, a un rabino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para el modelo principal de 2,7 mil millones de parametros, una estimacion orientativa en FP16 seria de unos 5,4 GB solo de pesos, y en cuantizacion de 8 bits unos 2,7 GB, pero son calculos derivados del recuento de parametros, no datos publicados por el autor.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que mobile-flash funciona en una GPU modesta o un portatil reciente, y que pc esta pensado para una estacion de trabajo o una unica GPU moderna.
- Cabe en GPU de consumo: si, segun la propia model card, que describe variantes para portatiles recientes y hardware de baja potencia; mobile-lite esta disenado para funcionar sin GPU.
- Opciones de despliegue: los formatos incluidos (ONNX, safetensors, GGUF) permiten inferencia con runtimes ONNX, llama.cpp u Ollama para GGUF, y frameworks de transformers para safetensors; no se confirma compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card solo califica mobile-lite como "casi en tiempo real" sin GPU y mobile-flash como rapido para uso interactivo, sin cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion de lashon hara en la documentacion proporcionada. Como referencia de categoria (clasificadores de texto bilingues de tamano pequeno-mediano), podrian citarse clasificadores multilingues genericos, pero no se aportan datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lashon Hara Detect | 2.697.198.592 (modelo principal) | no disponible | por carpeta (Apache 2.0 / LFM Open License v1.0) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una ayuda de cribado, no un dictamen halajico: la propia model card indica que un rabino debe decidir las cuestiones reales.
- Riesgo de alucinacion y falsos positivos o negativos: al tratarse de un clasificador con matices halajicos, puede confundir critica constructiva o advertencias de proteccion con lashon hara, y viceversa; no se publican metricas de precision o recall.
- Idiomas limitados a ingles y hebreo; no se documenta soporte de castellano ni de otras lenguas.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento en documentos muy largos pese a que la model card menciona correos largos.
- Licencia heterogenea: mobile-flash y mobile-lite usan LFM Open License v1.0, cuyos terminos deben revisarse antes de un uso comercial; el resto es Apache 2.0.
- El repositorio ocupa 49,6 GB, por lo que descargar la familia completa exige espacio y ancho de banda considerables.
- No se documentan sesgos conocidos, datos de entrenamiento ni proceso de evaluacion, lo que dificulta auditar su comportamiento en produccion.
- Popularidad muy baja (36 descargas y 1 like en el momento de la consulta), sin evidencia externa de validacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shimonkolodny/lashon-hara-detect
- Seccion de licencias del repositorio: https://huggingface.co/shimonkolodny/lashon-hara-detect#licenses
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
