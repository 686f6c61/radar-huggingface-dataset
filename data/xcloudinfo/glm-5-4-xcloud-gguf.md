# xCloudinfo/GLM-5.4-xCloud-GGUF

## Resumen

GLM-5.4 es un modelo de pesos abiertos publicado por Z.AI (organismo de origen chino) con arquitectura Loop Transformer: 78 capas en total, de las cuales las 28 intermedias se ejecutan dos veces, y un esquema MoE que enruta 8 de 256 expertos por token. El modelo oficial admite contexto de 1M de tokens y entrada de imagen, y sus pesos originales se distribuyen en FP8 con un tamano de unos 780 GB.

Esta ficha cubre la version GGUF que ha preparado xCloudinfo (云碩科技, empresa con sede en Taipei, Taichung, Kaohsiung y Hsinchu), orientada a despliegue local y privado con llama.cpp. xCloudinfo ha convertido el modelo a BF16 (unos 1.487 GB en 33 fragmentos) y ha generado un imatrix calibrado con su propio corpus, a partir del cual produce seis niveles de cuantizacion repartidos en ficheros de como maximo 48 GB por fragmento.

Su relevancia actual es que permite ejecutar un modelo MoE de escala frontera en hardware que no dispone de 780 GB de VRAM. Con el nivel IQ2_M (241,8 GB) se puede cargar en tres DGX Spark unidos por RPC de llama.cpp, con una velocidad medida de 7,7 tokens por segundo y un 81,3% de acierto en un examen propio de 1.200 preguntas. La contrapartida principal es que la version GGUF es solo de texto: llama.cpp no soporta todavia el codificador de imagen del modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con MoE (78 capas, 28 intermedias ejecutadas en dos pasadas; 256 expertos, 8 activos por token) |
| Parametros totales | no disponible (tamano de pesos oficial FP8: ~780 GB) |
| Parametros activos | 8 de 256 expertos por token; cifra de parametros activos no disponible |
| Longitud de contexto | 1M segun especificacion oficial; en estas GGUF solo se ha medido 8K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ2_M, IQ4_XS (en progreso); imatrix incluido |
| Idiomas soportados | zh (chino, con soporte declarado de chino tradicional) y en |
| Licencia | glm-5.4-license (derivada de Z.AI; redistribucion bajo condiciones y revision de seguridad para MaaS con ingresos > 1.000 M USD) |
| Formato de pesos | GGUF (fragmentado en piezas de <= 48 GB) + imatrix.dat |

Resumen de ficheros disponibles:

| Nivel | Fragmentos | Tamano total | Primer fragmento |
|---|---|---|---|
| Q8_0 | 18 | 790,2 GB | `model-Q8_0-00001-of-00018.gguf` |
| Q6_K | 14 | 610,3 GB | `model-Q6_K-00001-of-00014.gguf` |
| Q5_K_M | 12 | 525,0 GB | `model-Q5_K_M-00001-of-00012.gguf` |
| Q4_K_M | 10 | 444,8 GB | `model-Q4_K_M-00001-of-00010.gguf` |
| IQ4_XS | en progreso | en progreso | por anadir |
| IQ2_M | 6 | 241,8 GB | `model-IQ2_M-00001-of-00006.gguf` |
| imatrix | 1 | 2,3 GB | `imatrix.dat` |

## Arquitectura y entrenamiento

La arquitectura es un Loop Transformer con mezcla de expertos: las 78 capas incluyen 28 capas intermedias que se ejecutan dos veces por token, y una capa de enrutamiento elige 8 de los 256 expertos disponibles. El modelo oficial acepta imagenes, aunque el codificador de vision no es utilizable en llama.cpp en el momento de publicar esta ficha. La activacion de contexto oficial alcanza los 1M de tokens.

Detalles del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no disponibles en la informacion proporcionada. Si se conocen detalles del proceso de cuantizacion: los pesos se obtuvieron de `zai-org/GLM-5.4` (282 fragmentos verificados contra el indice), se convirtieron a BF16 con `convert_hf_to_gguf.py` de llama.cpp (`3eb48dc7e`) generando 33 fragmentos de unos 1.487 GB, y se calculo un imatrix con 511 segmentos de calibracion en texto propio aplicado con la plantilla de chat del modelo, distribuido entre tres DGX Spark mediante `llama-imatrix --rpc` (2 h 41 min). Todos los niveles por debajo de Q6_K se cuantizan con ese imatrix; Q8_0 no lo usa. La cadena de conversion, imatrix, cuantizacion y troceado se ejecuto en la plataforma xft Studio de xCloudinfo. El modelo oficial emplea FP8 como formato de distribucion de referencia.

## Capacidades

- Generacion de texto y razonamiento en chino (incluido chino tradicional) e ingles.
- Modo de razonamiento configurable con parametro `reasoning_effort` (`low`, `max` por defecto); la etiqueta think esta integrada en la plantilla de chat.
- Contexto declarado de hasta 1M de tokens en el modelo oficial (no verificado en estas GGUF).
- Capacidad multimodal en el modelo oficial (entrada de imagen) no disponible en esta version GGUF.
- Uso mediante `llama-server` con `--jinja` para plantillas de chat, lo que habilita conversacion multi-turno.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Generacion de codigo, matematicas y tareas de dominio juridico, financiero, maritimo, agrario, cultural y administrativo taiwanes segun el examen de referencia del autor de la cuantizacion.

## Casos de uso

- Despliegue local en infraestructura air-gapped: cargar IQ2_M (241,8 GB) en tres DGX Spark o en un nodo con 256 GB o mas de memoria unificada o de sistema permite ejecutar un MoE de escala frontera sin enviar datos a terceros, algo relevante en entornos regulados.
- Atencion al cliente en chino (simplificado y tradicional) e ingles: el modelo puede mantener conversaciones multi-turno con plantilla de chat jinja y, en el caso de servidores con memoria suficiente, ampliar el contexto de 8K hacia ventanas mayores, reduciendo cortes en hilos largos.
- Asistencia normativa y administrativa: el resultado de 976/1.200 (81,3%) en un examen propio que cubre legislacion cotidiana, servicios publicos, fiscalidad y sanidad indica utilidad como sistema de respuesta asistida sobre normativa regional, siempre con revision humana.
- Cuantizacion y ajuste propio: el fichero `imatrix.dat` (2,3 GB) y los niveles publicados permiten a un equipo recalibrar y generar cuantizaciones propias con llama.cpp para ajustar el equilibrio tamano/calidad a su hardware.
- Evaluacion de modelos y reproducibilidad: las pruebas documentadas (velocidades de generacion y lectura, tiempo de carga, temperatura 1.0, top_p 0.95) sirven como linea base para comparar con otras cuantizaciones o con herramientas alternativas como vLLM o TGI cuando exista soporte.
- Analisis de documentacion tecnica en chino e ingles: procesamiento de informes, manuales y normativa bilingue con prompts que aprovechen la ventana de contexto del modelo (limitada a 8K en las pruebas); util en equipos que trabajan con documentacion tradicional china.
- Investigacion en arquitecturas Loop Transformer: el modelo es un caso practico de capas reutilizadas con MoE, util para estudiar el impacto de la profundidad efectiva en calidad y coste computacional.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Examen de conocimiento sobre Taiwan (1.200 preguntas, 10 materias) | 976 correctas (81,3%) | IQ2_M, `reasoning_effort=low`, temperatura 0, limite 4.096 tokens; 24 preguntas sin respuesta contadas como fallo |

Rendimiento medido en IQ2_M:

| Metrica | Valor | Hardware |
|---|---|---|
| Tiempo de carga | ~4 minutos | 3 x NVIDIA DGX Spark (GB10, 121 GB memoria unificada), RPC llama.cpp `3eb48dc7e` |
| Velocidad de generacion | 7,7 tok/s (mediana de 310 respuestas >= 100 tokens, peticion unica) | misma configuracion, 8K de contexto |
| Velocidad de lectura de prompt | ~55 tok/s (prompts de 100-253 tokens) | misma configuracion; prompts largos sin medir |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los resultados de otros modelos en el mismo examen estan en el informe de xCloudinfo.

## Requisitos de hardware

- Memoria para inferencia (VRAM mas memoria de sistema debe superar el tamano del nivel, con margen para contexto y buffers): IQ2_M 241,8 GB; Q4_K_M 444,8 GB; Q5_K_M 525,0 GB; Q6_K 610,3 GB; Q8_0 790,2 GB.
- GPU recomendadas: para IQ2_M, tres NVIDIA DGX Spark (GB10, 121 GB de memoria unificada cada una) unidos por RPC; configuraciones con H100 80 GB x4 o A100 80 GB x4 no se han probado pero, en terminos de memoria, el nivel IQ2_M exige como minimo 242 GB mas margen. Los niveles Q4_K_M y superiores quedan fuera de nodos de menos de 512 GB de memoria agregada.
- Cabe en GPU consumer: no en tarjetas individuales. Incluso IQ2_M (241,8 GB) excede la VRAM de una RTX 4090 (24 GB) o de un Mac de 192 GB; solo es viable combinando GPU y RAM del sistema o varios nodos.
- Opciones de despliegue: llama.cpp version `3eb48dc7e` (2026-12-24) o posterior, con `llama-server -m <primer fragmento> -c 8192 -fit on --jinja`; RPC para repartir el modelo entre maquinas (`--rpc`). Soporte de vLLM, TGI, Ollama u otros: no disponible en la informacion proporcionada.
- Latencia y throughput: IQ2_M con 8K de contexto, 3 DGX Spark via RPC, 7,7 tok/s de generacion y ~55 tok/s de lectura de prompt; carga en ~4 minutos. Niveles superiores no tienen mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Formato y disponibilidad | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| GLM-5.4-tamano desconocido; arquitectura Loop Transformer MoE | 78 capas; 8 de 256 expertos por token | 1M (oficial) | FP8, ~780 GB | glm-5.4-license | No disponible |
| GLM-5.4-xCloud GGUF (IQ2_M) | mismos pesos; 241,8 GB en disco | 8K medido | GGUF, llama.cpp >= `3eb48dc7e` | glm-5.4-license | 81,3% en examen propio de 1.200 preguntas; 7,7 tok/s en 3 DGX Spark |
| Modelos de la misma categoria (tamano o tarea) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas con otros modelos MoE de pesos abiertos ni con cuantizaciones alternativas del mismo GLM-5.4.

## Limitaciones y advertencias

- Vision deshabilitada: el modelo oficial acepta imagenes, pero llama.cpp no soporta su codificador de vision; estas GGUF son solo de texto.
- Niveles sin probar: solo IQ2_M se ha cargado en hardware real; el resto (Q4_K_M, Q5_K_M, Q6_K, Q8_0) esta cuantizado y troceado pero no se ha validado su carga. IQ4_XS no estaba terminado en la fecha de publicacion.
- Razonamiento sin parada: el esfuerzo por defecto es `max` y algunas preguntas consumen todo el limite de tokens sin responder (24 de 1.200 con `low`, un 2%). Es obligatorio fijar un limite de respuesta.
- Contexto no verificado: aunque el modelo oficial soporta 1M, las pruebas se hicieron con 8K; el comportamiento con ventanas mayores no esta medido.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calibracion; los resultados en un examen propio del cuantizador no sustituyen evaluaciones externas.
- Sesgos: no se ha publicado analisis de sesgos; el modelo se distribuye para chino e ingles, con lo que el rendimiento en castellano u otros idiomas no es esperable.
- Licencia: redistribucion requiere incluir aviso de copyright y texto completo de la licencia; el uso como modelo como servicio (API) con ingresos agregados superiores a 1.000 millones de USD en 12 meses exige revision de seguridad previa de Z.AI.
- Origen y cumplimiento: el modelo base es de una empresa china; los organismos publicos o entidades reguladas deben verificar la normativa aplicable de compras y seguridad antes de usarlo.
- Responsabilidad: xCloudinfo declina responsabilidad sobre las salidas del modelo y su uso posterior.
- Ficheros en publicacion: los fragmentos y el `SHA256SUMS` se estaban subiendo a 2026-12-30; conviene verificar la integridad antes de produccion.
- Dependencia de version: los scripts y el servidor requieren llama.cpp `3eb48dc7e` (2026-12-24) o posterior; versiones anteriores no se han probado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xCloudinfo/GLM-5.4-xCloud-GGUF
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.4
- Otros modelos de xCloudinfo: https://hf.co/xCloudinfo
- Informe de modelos de xCloudinfo (incluye resultados del examen): https://xportal.xcloudai.com.tw/model-report.html#exam
- Fichero de licencia GLM-5.4: LICENSE dentro del repositorio
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
