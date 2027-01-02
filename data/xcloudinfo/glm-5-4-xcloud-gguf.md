# xCloudinfo/GLM-5.4-xCloud-GGUF

## Resumen

GLM-5.4-xCloud-GGUF es la version cuantizada en formato GGUF del modelo GLM-5.4 de Z.AI, publicada por xCloudinfo (yunshuo keji) el 30 de diciembre de 2026. El modelo original es un transformer de tipo MoE con arquitectura Loop Transformer: de sus 78 capas, las 28 intermedias se ejecutan dos veces por token, y enruta 8 de 256 expertos por cada token. Los pesos oficiales suman unos 743.377 millones de parametros en FP8 (aproximadamente 780 GB).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de mas de 740.000 millones de parametros en infraestructura local mediante llama.cpp, una tarea imposible con los pesos FP8 originales en hardware de consumo. xCloudinfo ofrece seis niveles de cuantizacion (desde Q8_0 de 790,2 GB hasta IQ2_M de 241,8 GB), todos acompanados de una matriz de importancia (imatrix) calculada sobre un corpus propio.

Es importante senalar que esta version GGUF solo procesa texto: el modelo oficial acepta imagenes, pero llama.cpp todavia no soporta su codificador visual. Ademas, solo se ha realizado una prueba real de carga y ejecucion sobre el nivel IQ2_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (MoE), 78 capas con 28 capas intermedias ejecutadas dos veces; 256 expertos con 8 activos por token |
| Parametros totales | 743.377.032.194 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M oficial; 8K medido en la prueba del cuantizador |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M |
| Idiomas soportados | zh, en (etiquetas del Hub); la model card menciona chino tradicional |
| Licencia | glm-5.4-license (otra) |
| Formato de pesos | GGUF (archivos partidos en fragmentos de <=48 GB) |

Tabla de archivos disponible:

| Nivel | Fragmentos | Tamano total | Primer fragmento |
|---|---|---|---|
| Q8_0 | 18 | 790,2 GB | `model-Q8_0-00001-of-00018.gguf` |
| Q6_K | 14 | 610,3 GB | `model-Q6_K-00001-of-00014.gguf` |
| Q5_K_M | 12 | 525,0 GB | `model-Q5_K_M-00001-of-00012.gguf` |
| Q4_K_M | 10 | 444,8 GB | `model-Q4_K_M-00001-of-00010.gguf` |
| IQ4_XS | 9 | 395,6 GB | `model-IQ4_XS-00001-of-00009.gguf` |
| IQ2_M | 6 | 241,8 GB | `model-IQ2_M-00001-of-00006.gguf` |
| imatrix | 1 | 2,3 GB | `imatrix.dat` |

## Arquitectura y entrenamiento

El modelo base, GLM-5.4, es un transformer de mezcla de expertos con arquitectura Loop Transformer: de las 78 capas, las 28 intermedias se ejecutan en dos pasadas, lo que incrementa la profundidad efectiva sin anadir parametros. Cada token enruta 8 de los 256 expertos disponibles. La longitud de contexto oficial soportada es de 1M tokens, aunque el cuantizador solo ha medido 8K en su prueba.

El proceso de cuantizacion documentado por xCloudinfo parte de los 282 fragmentos de pesos oficiales (comprobados contra el indice, sin fragmentos ausentes). Se convirtio a un intermedio BF16 de 33 fragmentos (aproximadamente 1.487 GB) con `convert_hf_to_gguf.py` de llama.cpp (commit `3eb48dc7e`, 2026-12-24). La matriz de importancia se calculo sobre un corpus de texto propio de xCloudinfo, aplicando la plantilla de chat del modelo: se requirio comprimir previamente a Q2_K (sin imatrix) y distribuir el calculo en tres equipos DGX Spark mediante `llama-imatrix --rpc`, procesando 511 segmentos en 2 horas y 41 minutos. Todos los niveles por debajo de Q6_K se cuantizaron con esa imatrix; Q8_0 no la usa. No consta informacion sobre los datos de entrenamiento originales del modelo base, ni sobre RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino y, segun las etiquetas del Hub, ingles.
- Modo de razonamiento ("thinking") con niveles de esfuerzo configurables (`reasoning_effort`); el valor por defecto es `max`, configurable a `low`.
- Arquitectura MoE que permite un numero de parametros activos muy inferior al total, aunque el dato exacto de parametros activos no esta disponible.
- Contexto oficial de hasta 1M tokens (solo 8K medidos en esta distribucion).
- Capacidad de vision en el modelo original, NO soportada en esta version GGUF.
- Tool calling: no se especifica en la model card del cuantizador; el modelo base es compatible con endpoints conversacionales (etiqueta `endpoints_compatible`).
- Soporte de chino tradicional mencionado en las etiquetas (`traditional-chinese`).

## Casos de uso

- Despliegue local de un modelo de gran escala en centros de datos con multiples GPUs o unidades de memoria unificada: los niveles cuantizados (especialmente IQ2_M de 241,8 GB) permiten servir localmente sin depender de APIs de terceros, con 8 fragmas como minimo.
- Evaluacion e investigacion de arquitecturas Loop Transformer y MoE extremadamente dispersas: con las seis cuantizaciones y la imatrix publicada se puede estudiar el efecto de diferentes niveles de compresion sobre el mismo modelo.
- Atencion al cliente en chino tradicional y simplificado: el modelo soporta contexto largo oficial (1M) y un rendimiento comprobado del 81,3% en el examen de conocimiento taiwanes de xCloudinfo, con respuestas de hasta 4.096 tokens.
- Inferencia en entornos con restricciones de red donde no es viable usar servicios en la nube: el modelo es de pesos abiertos y se ejecuta con llama-server exponiendo una API local en `127.0.0.1:8080`.
- Generacion de contenido en chino tradicional con conocimiento cultural y regional: las preguntas del examen cubren materias locales (leyes cotidianas, tradiciones, historia), lo que indica utilidad paracontextos de Taiwan/HK.
- Ajuste de prestaciones frente a recursos mediante seleccion de nivel: con seis niveles entre 241,8 y 790,2 GB se puede elegir el compromiso calidad/memoria segun el hardware disponible (por ejemplo, Q4_K_M en 444,8 GB frente a IQ2_M en 241,8 GB).
- Automatizacion de agentes con razonamiento multi-paso: el modo de razonamiento configurable (`reasoning_effort`) soporta tareas de razonamiento complejo, siempre que se fije un limite de tokens de respuesta para evitar bucles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Examen de conocimiento taiwanes de xCloudinfo (1.200 preguntas, 10 materias) | 976 correctas (81,3%) | IQ2_M, 3x DGX Spark GB10 (121 GB cada una) via llama.cpp RPC, llama.cpp `3eb48dc7e`, contexto 8K por peticion, `reasoning_effort=low`, temperatura 0, limite 4.096 tokens. 24 preguntas quedaron sin responder por agotar el limite y se contaron como erroneas |

Tamano del repositorio: 3.009,9 GB. Descargas registradas: 1.350; likes: 1. No se han publicado otros resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria total necesaria: debe superar el tamano del nivel elegido, mas margen para el contexto y los buffers de ejecucion. Valores de referencia: 241,8 GB (IQ2_M) a 790,2 GB (Q8_0).
- Memoria unificada o distribuida: la unica configuracion medida es 3x NVIDIA DGX Spark (GB10, 121 GB de memoria unificada cada una, total 363 GB) conectados mediante RPC de llama.cpp; en esa configuracion cabe IQ2_M pero no niveles superiores.
- GPU recomendadas: no hay recomendaciones explicitas del autor; segun los tamanos, se requiere hardware multi-GPU o memoria unificada de varios cientos de GB (DGX Spark, o sistemas equiparables H100/A100 en paralelo). No cabe en ninguna GPU de consumo individual (RTX 4090 24 GB, etc.).
- Tiempo de carga IQ2_M: aproximadamente 4 minutos.
- Velocidad de generacion IQ2_M: 7,7 tokens/segundo (peticion unica, mediana de 310 respuestas de al menos 100 tokens).
- Velocidad de lectura de prompt IQ2_M: aproximadamente 55 tokens/segundo (prompts cortos de 100 a 253 tokens; prompts largos no medidos).
- Opciones de despliegue: llama.cpp (`llama-server`/`llama-cli`) con soporte RPC para distribucion entre maquinas; requisito minimo llama.cpp `3eb48dc7e` (2026-12-24). No consta que se haya probado con vLLM, Ollama ni TGI.
- Comando de ejemplo: `llama-server -m model-IQ2_M-00001-of-00006.gguf -c 8192 -fit on --jinja --host 127.0.0.1 --port 8080`.
- Parametros de muestreo oficiales: temperatura 1,0, top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultados comparables |
|---|---|---|---|---|---|
| GLM-5.4-xCloud-GGUF (este) | 743.377M (MoE, 256 expertos, 8 activos) | 1M oficial; 8K medido | glm-5.4-license | GGUF en Hugging Face (xCloudinfo) | 81,3% en examen taiwanes de 1.200 preguntas (IQ2_M) |
| zai-org/GLM-5.4 | 743.377M (mismo modelo base) | 1M | glm-5.4-license | FP8, ~780 GB | Puntuacion oficial no disponible en la informacion proporcionada; comparativa remitida al informe xCloudinfo |

No se dispone en la informacion proporcionada de datos de modelos de terceros comparables de la misma categoria (mismo tamano o misma tarea) para completar la comparativa. La model card del cuantizador remite a la seccion de examenes del informe de xCloudinfo para comparar con otros modelos.

## Limitaciones y advertencias

- No procesa imagenes: el modelo original acepta vision, pero llama.cpp no soporta su codificador visual.
- Solo IQ2_M ha sido cargado y probado en ejecucion real; los demas niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) fueron cuantizados y fragmentados pero no se probo su carga.
- El modo de razonamiento por defecto es `max`: algunas preguntas hacen que el modelo divague hasta agotar el limite de tokens. Con `reasoning_effort=low` persiste un 2% de casos en el examen; es obligatorio fijar un limite de tokens de respuesta.
- La longitud de contexto oficial es de 1M tokens, pero solo se ha medido con 8K en esta distribucion; el comportamiento con contextos largos no esta verificado en estos GGUF.
- Requiere llama.cpp `3eb48dc7e` (2026-12-24) o posterior; versiones anteriores no se han probado.
- Requiere memoria combinada de GPU y RAM superior al tamano del nivel, con margen para el contexto y los buffers; en la practica esto exige multiples GPUs o memoria unificada de cientos de GB.
- Riesgo de alucinacion: no documentado de forma explicitamente cuantificada por el autor; cabe esperar el comportamiento tipico de modelos generativos.
- Sesgos: no se documentan sesgos conocidos en la model card; el modelo base procede de Z.AI (China), y la evaluacion se limita a un examen de conocimiento taiwanes con 1.200 preguntas.
- Licencia: GLM-5.4 License (otra) con restricciones. La redistribucion requiere incluir el aviso de copyright y el texto completo de la licencia. Si se ofrece el modelo como servicio (API) a terceros y el usuario o sus afiliados superan 1.000 millones de dolares de ingresos totales consecutivos en 12 meses, se necesita autorizacion previa de Z.AI mediante una revision de seguridad.
- Aviso de compra/seguridad: el modelo original lo desarrolla Z.AI (China); los organismos publicos o sujetos a regulacion deberian comprobar las normas de contratacion y seguridad aplicables antes de usarlo.
- El cuantizador (xCloudinfo) no asume responsabilidad por las salidas del modelo ni por su uso posterior.
- Muchos fragmentos (hasta 18) y un total de 3.009,9 GB en el repositorio: la descarga y el almacenamiento completo son considerables.

## Enlaces

- Hugging Face: https://huggingface.co/xCloudinfo/GLM-5.4-xCloud-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Informe de analisis de modelos de xCloudinfo: https://xportal.xcloudai.com.tw/model-report.html#exam
- Repositorio de otros modelos de xCloudinfo: https://hf.co/xCloudinfo
- Licencia: archivo `LICENSE` incluido en el repositorio del modelo
- Sumas de comprobacion: `SHA256SUMS` en el repositorio del modelo
