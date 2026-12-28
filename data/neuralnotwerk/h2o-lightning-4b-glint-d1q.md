# NeuralNotwerk/h2o-lightning-4b-Glint-d1q

## Resumen

NeuralNotwerk/h2o-lightning-4b-Glint-d1q es una conversion cuantizada a enteros de 8 bits del modelo h2oai/h2o-lightning-4b, publicada por el usuario NeuralNotwerk el 28 de diciembre de 2026 bajo licencia Apache 2.0. El artefacto no es un modelo de generacion de texto al uso: es un modelo de decision disenado para el Glint Decision Server (gds), un servidor que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, ejecutandose sobre hardware de matrices enteras de Intel, AMD y NVIDIA o en CPU. Solo funciona dentro de Glint.

La conversion re-codifica 200 matrices del tronco (almacenadas como 208 lineares enteras) en codigos enteros de 8 bits, con codigos resueltos mediante GPTQ contra estadisticas de activacion extraidas de 115 peticiones reales de decision (293 preguntas, 238.174 tokens). El cabezal de calibracion se mantiene sin cambios y viaja dentro del archivo. Es una build exclusivamente de texto: la torre de vision se ha eliminado y tampoco soporta respuestas de tipo caja.

El repo ocupa 9,7 GB e incluye dos variantes de pesos safetensors de 4,9 GB cada una (`w8a8` y `w8a8e`, esta ultima con ecualizacion previa de canales de entrada), junto con tokenizer, configuracion y receta de construccion. Su relevancia es acotada pero concreta: demuestra un flujo de cuantizacion entera reproducido bit a bit respecto a una simulacion en Python y publica un analisis honesto de las derivas de decision frente al modelo original en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con gated-delta-net y atencion, 32 capas (tronco del modelo base h2oai/h2o-lightning-4b) |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Enteros de 8 bits: pesos 8 bits x activaciones 8 bits (`w8a8`) y variante ecualizada (`w8a8e`), formato propietario `d1q` del Glint Decision Server |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`h2o-lightning-4b-w8a8.d1q.safetensors` y `h2o-lightning-4b-w8a8e.d1q.safetensors`, 4,9 GB cada uno) |

## Arquitectura y entrenamiento

El modelo base es h2oai/h2o-lightning-4b, sobre el que se aplica una cuantizacion entera selectiva. En enteros quedan las proyecciones de la gated-delta-net y de la atencion, y las matrices feed-forward de las 32 capas. En punto flotante se mantienen el embedding (que tambien actua como matriz de salida), las normas, la convolucion de la gated-delta-net, gates, recurrencia y norma de salida, los productos de atencion y el cabezal de calibracion. Cada codigo entero se resolvio con GPTQ usando estadisticas de activacion de 115 peticiones reales de decision (293 preguntas, 238.174 tokens), sin redondeo directo de pesos. La revision de origen es `h2oai/h2o-lightning-4b@16910602afefc1ac381cc2a2e6f4fd51856b8ac4`.

La variante `w8a8e` aplica, antes de la resolucion, un escalado de los canales de entrada de cada matriz entera contra sus pesos para que los canales pequenos pierdan menos precision en el escalon de 8 bits; segun el autor, la funcion que computa el modelo es la misma. En el backend CPU, las sumas enteras coinciden bit a bit con la simulacion en Python (208 de 208 productos de una peticion patron). No se documentan datos de preentrenamiento, RLHF ni DPO del modelo base en la informacion disponible.

## Capacidades

- Clasificacion y puntuacion de texto mediante preguntas tipadas del Glint Decision Server: `noul`, `choice` y `score`.
- Respuestas `choice`: seleccion entre opciones; en la evaluacion alcanza un 100,0% de concordancia con el original en `w8a8` y un 98,0% en `w8a8e`.
- Respuestas `noul`: decision binaria de un estado; 99,6% de concordancia con el original en ambas builds.
- Respuestas `score`: puntuacion numerica; evaluada solo con 40 peticiones inventadas (120 respuestas), con diferencia media de 0,0109 y maxima de 0,088.
- Ejecucion sobre hardware de matrices enteras de Intel, AMD y NVIDIA, o en CPU; no hay soporte de GPU generica fuera de la implementacion de Glint.
- Sin capacidades de vision: la torre de vision se ha eliminado en esta conversion y no soporta respuestas de tipo caja.
- No dispone de generacion de texto libre, tool calling, agentes ni modo de razonamiento: es un modelo de decision de un solo proposito.

## Casos de uso

- Filtrado de admision en el servidor Glint: usando las preguntas `noul`, el modelo decide si un estado cumple una condicion booleana antes de ejecutar una accion, con el ahorro de no invocar un LLM generativo completo.
- Seleccion entre alternativas en flujos de enrutado: con preguntas `choice`, se elige entre opciones de configuracion, respuesta o ruta de proceso; la concordancia del 100% en `w8a8` con el modelo en float32 lo hace apto para replicar decisiones ya validadas.
- Puntuacion de candidatos en ranking: con preguntas `score`, se asigna un valor numerico a contrapartes o resultados; la desviacion media frente al original es de 0,0109 en la prueba con peticiones inventadas.
- despliegue en CPU sin GPU: al ejecutarse sobre matrices enteras y con pesos de 4,9 GB, permite servir decisiones en entornos donde no hay acelerador, segun la documentacion del autor.
- Inferencia en GPU de consumo o estaciones AMD con HIP: el autor valida la build sobre una Radeon AI PRO R9700, por lo que encaja en entornos con graficas AMD de ese perfil.
- Auditoria de cuantizacion en pipelines de investigacion: la build publica los comandos de la receta y el script `eq.py`, lo que permite reproducir la conversion y comparar las derivas entre `w8a8` y `w8a8e` antes de desplegar.
- Validacion previa en CI: `gds check` compara la build entera contra un backend float32 con umbrales explicitos (media 0,01, percentil 99 de 0,06, maximo 0,15, 1,5% de decisiones cambiadas), de modo que puede integrarse como comprobacion de regresion de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que si publica el autor es una comparacion de fidelidad de decision frente al modelo original en float32 sobre 78 peticiones reales retenidas (292 respuestas: 242 `noul` y 50 `choice`; 51.003 tokens), con el siguiente resultado:

| Ejecucion | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas | Veredicto |
|---|---|---|---|---|---|
| HIP (Radeon AI PRO R9700), `w8a8` | 0,0066 | 0,039 | 0,602 | 1 (0,3%) | fuera de limites |
| Simulacion entera exacta (42 peticiones, 130 respuestas), `w8a8` | 0,0094 | 0,039 | 0,602 | 2 (1,5%) | fuera de limites |
| HIP (Radeon AI PRO R9700), `w8a8e` | 0,0051 | 0,026 | 0,602 | 2 (0,7%) | fuera de limites |
| Simulacion entera exacta (42 peticiones, 130 respuestas), `w8a8e` | 0,0032 | 0,021 | 0,026 | 1 (0,8%) | dentro de limites |

Deteccion de decisiones cambiadas por margen del original en la ejecucion HIP:

| Margen del original entre sus dos mejores opciones | Respuestas | Cambiadas (`w8a8`) | Cambiadas (`w8a8e`) |
|---|---|---|---|
| Menor de 0,03 | 4 | 0 | 1 |
| 0,03 a 0,05 | 1 | 0 | 0 |
| 0,05 a 0,10 | 7 | 0 | 0 |
| 0,10 o mas | 280 | 1 | 1 |

Concordancia con el original: `noul` 99,6% (242 respuestas) en ambas builds; `choice` 100,0% en `w8a8` y 98,0% en `w8a8e`. En `score`, con 40 peticiones inventadas (120 respuestas), la diferencia media es 0,0109 con maximo de 0,088 y 2 decisiones cambiadas. El backend HIP y la simulacion difieren entre si con una media de 0,010 (130 respuestas, 2 decisiones) en `w8a8`, y 0,008 (130 respuestas, 1 decision) en `w8a8e`.

## Requisitos de hardware

- Almacenamiento: 4,9 GB por variante de pesos safetensors; el repo completo ocupa 9,7 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 4,9 GB conviene reservar memoria adicional para el embedding y los componentes mantenidos en float.
- GPU recomendadas: Radeon AI PRO R9700 (es la unica validada en la informacion disponible, con backend HIP). El servidor Glint admite hardware de matrices enteras de Intel, AMD y NVIDIA, pero no se enumeran modelos concretos.
- CPU: soportada, con sumas enteras verificadas bit a bit contra la simulacion en Python.
- Encaje en GPU de consumo: no disponible; no se indica compatibilidad con tarjetas de gama consumidor.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), con los archivos `release/tokenizer/tokenizer.json`, `release/config.json` y `release/serve_config.json`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso de despliegue | Disponibilidad |
|---|---|---|---|---|---|---|
| h2oai/h2o-lightning-4b | 4B (modelo base) | no disponible | pesos originales h2oai | no disponible en la informacion proporcionada | sirve de referencia en float32 | Hugging Face, es el modelo base de esta build |
| NeuralNotwerk/h2o-lightning-4b-Glint-d1q | 4B (modelo base) | no disponible | `d1q` 8 bits entero | Apache 2.0 | solo Glint Decision Server | Hugging Face |
| Otros modelos de clasificacion de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No constan alternativas de la misma categoria ni datos de comparacion frente a otros modelos en la informacion disponible.

## Limitaciones y advertencias

- El veredicto del autor es que ambas builds quedan "fuera de limites" en la verificacion por la diferencia maxima de 0,602, aunque esa cifra no proviene de un error de conversion sino de una regla del modelo original: todo `noul` con seguridad inferior a 0,801 se fuerza a 0,801 o 0,199, de modo que un empate cercano que cae al otro lado de 0,5 aparece como un salto de 0,602.
- Los valores 0,801 y 0,199 no deben interpretarse como confianza: significan "indeciso". Ademas, 72 de las 242 respuestas `noul` se situan en esa regla y ocultan diferencias pequenas, por lo que la media puede parecer mejor de lo que indican los numeros subyacentes.
- Cualquier respuesta cercana a un empate debe tratarse como indecisa, con cualquiera de las dos builds.
- Solo funciona dentro de Glint Decision Server; no hay integracion con frameworks de inferencia estandar.
- Build solo de texto: sin torre de vision y sin respuestas de tipo caja.
- La respuesta `score` no se ha evaluado con trafico real: el evaluador declara que no tiene ese tipo de pregunta y uso 40 peticiones inventadas, por lo que su fiabilidad en produccion es menos segura que `noul` y `choice`.
- El perfil de idiomas no esta declarado, por lo que no puede garantizarse cobertura multilingue.
- La build `w8a8e` mejora las metricas de simulacion exacta pero reduce la concordancia en `choice` al 98,0% frente al 100,0% de `w8a8`; la eleccion entre ambas implica un compromiso.
- Antes de desplegar en produccion se recomienda ejecutar `gds check`, cuyos umbrales por defecto para backend float32 son media 0,01, percentil 99 de 0,06, maximo 0,15 y 1,5% de decisiones cambiadas; el autor aplica estos umbrales estrictos tambien a las ejecuciones en float16.
- Licencia Apache 2.0: permite uso comercial, pero la conversion depende de la implementacion propietaria del servidor Glint y de su compatibilidad de versiones, no detallada en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/h2o-lightning-4b-Glint-d1q
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
