# novyn/Muse-Glimmer-1.5-30B-Decision-Model

## Resumen

Muse-Glimmer-1.5-30B-Decision-Model es un adaptador publicado por el usuario novyn sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (30.000 millones de parametros, licencia Apache 2.0). No es un modelo de lenguaje generativo autonomo: es una cabeza de decision de 255 salidas que sustituye la capa de salida original del modelo base para convertir la generacion de texto en una tarea de clasificacion cerrada. En una sola pasada hacia delante devuelve una etiqueta elegida entre 2 y 255 opciones junto con su probabilidad normalizada sobre las opciones aportadas por el usuario.

El adaptador no ha sido entrenado: la cabeza se construye copiando filas exactas de la matriz de salida del modelo base correspondientes a los tokens numericos del 0 al 254, y se conserva intacto el backbone en BF16 y el vocabulario de entrada. El repositorio solo contiene la cabeza (6,8 MB en FP32, matriz de 255 x 6.656), un mapa de slots, un cargador en Python y los ficheros de evaluacion y manifiesto; los pesos base (unos 59,6 GB) se descargan bajo demanda desde el repositorio de Meta.

Su relevancia practica es que permite usar un modelo de 30B como decisor determinista para enrutado, clasificacion y puntuacion ordenada sin entrenar nada, con interfaz de tres metodos (`choice`, `noul` y `score`) y un limite de 16.384 tokens de entrada. La evaluacion propia reportada por el autor (JevBench) alcanza 213/231 aciertos (92,21%), aunque no existe ranking oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de Muse-Glimmer 1.5 30B con cabeza de decision lineal sin sesgo de 255 x 6.656 en FP32 |
| Parametros totales | 30.000 millones (modelo base); cabeza de decision: 255 x 6.656 = 1.697.280 parametros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 16.384 tokens (limite impuesto por el cargador; rechaza prompts por encima) |
| Tipos de cuantizacion | No disponible (el backbone se usa en BF16; la cabeza se distribuye en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye la licencia original y la politica de uso de Meta) |
| Formato de pesos | Safetensors para la cabeza; el backbone se descarga del repositorio base |

## Arquitectura y entrenamiento

El componente distribuido es una cabeza de decision que reemplaza la capa de salida original del modelo base, de 202.048 filas, por una matriz FP32 sin sesgo de 255 x 6.656. Cada fila es una copia exacta de la fila de salida del modelo base correspondiente a un token numerico del 0 al 254. El vocabulario de entrada y el backbone en BF16 no se modifican, y se aplica el escalado de salida y el tope tanh propios de Muse. El cargador traduce la posicion seleccionada a la etiqueta del usuario y normaliza las probabilidades solo sobre las opciones proporcionadas, preservando su orden.

No hubo entrenamiento ni ajuste fino: la model card indica explicitamente "no training". La revision base fijada es `4bc2b405` del repositorio meta-models/Muse-Glimmer-1.5-30B. El cargador acepta estado en texto o JSON y criterios en texto, y ofrece tres interfaces: `choice` para opciones nombradas, `noul` para la probabilidad de una respuesta afirmativa y `score` para el valor esperado de criterios ordenados partiendo de cero.

## Capacidades

- Seleccion de una opcion entre 2 y 255 candidatas en una sola pasada, devolviendo etiqueta y probabilidad por opcion.
- Preguntas de si/no mediante `noul`, con criterios separados para verdadero y falso.
- Puntuacion de criterios ordenados mediante `score`, con valor esperado calculado sobre la escala aportada.
- Entrada de estado en texto libre o en JSON estructurado.
- Procesamiento de prompts de hasta 16.384 tokens.
- Preservacion del orden de las opciones y normalizacion de probabilidades restringida al conjunto suministrado.
- No es un modelo de lenguaje autonomo: el repositorio no contiene un LM independiente y no genera texto libre.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; en la evaluacion se indica que el modelo no genero tokens de razonamiento.

## Casos de uso

- Enrutado de tickets de soporte: con `choice` se clasifica una incidencia entrante entre acciones como reemplazo, seguimiento o cierre, usando el estado en texto o JSON y obteniendo la probabilidad de cada accion para fijar umbrales de derivacion humana.
- Clasificacion de documentos en pipelines de ingestion: seleccion entre categorias predefinidas (factura, contrato, reclamacion) aprovechando el contexto de 16.384 tokens para incluir cabeceras y fragmentos relevantes.
- Validacion de reglas de negocio con `noul`: comprobaciones binarias como si una factura esta vencida o si una solicitud cumple un requisito, con criterios explicitos de verdadero y falso que hacen auditable la decision.
- Evaluacion de calidad de respuestas generadas: con `score` se puntua la completitud o correccion de una respuesta frente a una escala ordinal, util en pipelines de evaluacion automatica de otros modelos.
- Moderacion y filtrado de contenido: decision entre categorias de riesgo con probabilidades por clase, integrable como etapa previa a un modelo generativo.
- Sistemas de recomendacion de siguiente accion en flujos de trabajo: dado el estado actual en JSON, elegir la siguiente transicion entre un conjunto acotado de pasos.
- Triaje en entornos con requisitos de trazabilidad: al devolver etiqueta y distribucion de probabilidad sobre opciones conocidas, facilita el registro de decisiones y la comparacion entre versiones del modelo.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre JevBench (conjunto publico, 231 casos, sin ranking oficial):

| Tarea | Aciertos |
|---|---:|
| Choice | 128/139 |
| Yes or no | 70/74 |
| Ordered score | 15/18 |
| Total | 213/231 (92,21%) |

Detalles metodologicos reportados: cada caso se ejecuto por separado contra el modelo completo, con entre 2 y 6 opciones y entre 312 y 3.913 tokens de entrada; se conservo el orden original, se usaron los mismos prompts para la cabeza BF16 original y para la cabeza de 255 salidas, y se puntuo directamente el primer token de respuesta. La plantilla de Muse uso `reasoning_effort="low"` y la fecha fija 2026-12-18. La cabeza BF16 original y la de 255 salidas coincidieron en las 231 respuestas y ambas produjeron 231 salidas validas. El autor advierte que la evaluacion no establece precision en tareas de 255 opciones.

## Requisitos de hardware

- VRAM estimada: el backbone en BF16 ocupa unos 59,6 GB de pesos, por lo que se necesita al menos un acelerador con 64 GB o mas; el autor probo la interfaz de texto en una NVIDIA RTX PRO 6000 Blackwell de 96 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GiB, configuracion probada), H100 80 GB, A100 80 GB. No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16 sin cuantizacion, y no se documentan recetas de cuantizacion.
- Despliegue: el repositorio incluye un cargador Python propio (`muse_decision.Decider`) con `huggingface-hub==2.8.0` y Python 3.12; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion se ejecuto caso por caso, sin datos agregados de rendimiento.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El modelo es un adaptador de decision sobre un backbone concreto (Muse-Glimmer 1.5 30B) y no se ofrecen alternativas equivalentes de cabeza de decision para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje autonomo: sin el backbone base descargado (unos 59,6 GB) el adaptador no funciona.
- Las probabilidades devueltas no tienen calibracion separada; solo se normalizan sobre las opciones suministradas.
- La evaluacion reportada cubre casos de 2 a 6 opciones y no establece precision en tareas de 255 opciones.
- El limite de 16.384 tokens lo impone el cargador, que rechaza prompts mas largos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un decisor cerrado, el riesgo de alucinacion se traslada a la seleccion incorrecta entre opciones.
- La licencia Apache 2.0 se acompania de la politica de uso de Meta, que debe respetarse en uso comercial.
- El autor recomienda usar el cargador incluido; no se documenta compatibilidad con otros runtimes.
- El modelo base esta fijado a la revision `4bc2b405`; cambios en el repositorio base pueden afectar la reproducibilidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/novyn/Muse-Glimmer-1.5-30B-Decision-Model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision base fijada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Evaluacion: https://huggingface.co/novyn/Muse-Glimmer-1.5-30B-Decision-Model/blob/main/evaluation.json
- Manifiesto: https://huggingface.co/novyn/Muse-Glimmer-1.5-30B-Decision-Model/blob/main/manifest.json
