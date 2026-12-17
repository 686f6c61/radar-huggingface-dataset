# Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX2.5

## Resumen

Tileward-Kimi-K3.1-Pro-TWX2.5 es una version comprimida y cuantizada a 4 bits del modelo Kimi K3.1 Pro de Moonshot AI, desarrollada por Tileward Inc. mediante su metodo propietario de compresion TWX2.5. La compresion reduce el peso en disco de 1.561,3 GB a 1.008,3 GB (un 35 % menos, factor 1,5x) manteniendo la arquitectura MoE del modelo original y con una perdida de rendimiento inferior a un punto en MMLU (90,5 frente a 91,1).

El modelo esta pensado para despliegues de inferencia de gran escala donde el coste de almacenamiento y de memoria por tarjeta grafica es el cuello de botella. Segun los datos del autor, la compresion permite cargar 128,1 GiB por tarjeta frente a los 192,5 GiB del original, lo que multiplica por casi tres la capacidad de cache KV por GPU (6.086.715 tokens frente a 2.135.421) y reduce el numero de GPUs necesarias para servir el modelo.

Es relevante ahora porque demuestra que la cuantizacion agresiva a 4 bits sobre modelos MoE de frontera puede preservar capacidades de agente de codigo (SWE-bench Verified, DeepSWE, Terminal-Bench 2.0) con perdidas de uno o dos casos sobre centenares, algo critico para equipos que quieren autoalojar modelos de razonamiento y codigo sin la infraestructura del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos, heredada del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cache medida admite 6.086.715 tokens al 90 % de cada tarjeta) |
| Tipos de cuantizacion | 4 bits (formato TWX2.5 propietario de Tileward) |
| Idiomas soportados | en |
| Licencia | other (Kimi K3.1 Pro License) |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face; disponibles bajo peticion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Kimi K3.1 Pro de Moonshot AI. Tileward no ha publicado detalles sobre el numero de expertos, la dimension de las capas ni la composicion del dataset original; la unica informacion tecnica disponible es que el modelo se distribuye ya almacenado en 4 bits mediante el esquema TWX2.5, que reduce el espacio en disco un 35 % respecto al original y rebaja la memoria cargada por tarjeta de 192,5 GiB a 128,1 GiB.

No hay datos publicados sobre el proceso de entrenamiento, el numero de tokens vistos, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La unica innovacion documentada es el propio metodo de compresion TWX2.5, que segun el autor mantiene la fidelidad de la distribucion de siguiente token en un 88,4 % de coincidencia con el modelo original y limita la tasa de hechos inventados al 0,1 % frente al 0,0 % del original.

## Capacidades

- Generacion de texto en ingles con calidad cercana al modelo original (MMLU 90,5 frente a 91,1).
- Razonamiento de codigo y resolucion de issues reales: SWE-bench Verified con 381 de 500 issues resueltos (76,2 %).
- Agente de codigo multi-paso: DeepSWE con 87 de 113 tareas resueltas (77,0 %) y Terminal-Bench 2.0 con 62 de 78 tareas resueltas (79,5 %).
- Tool calling / function calling: 1.198 de 1.200 llamadas correctas en el test de Tileward (99,8 %), con 600/600 en esfuerzo de pensamiento bajo y 598/600 en alto.
- Modo de pensamiento con dos niveles de esfuerzo (low / high thinking effort), segun la tabla comparativa del autor.
- Capacidad de mantener coherencia factual al redactar documentos: 0,1 % de hechos inventados en el test de Tileward.
- Soporte multilingue limitado al ingles segun la etiqueta `language: en` de la model card.
- No hay evidencia publicada de capacidades de vision, audio ni de etiquetas think explicitas en la informacion disponible.

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo resuelve el 76,2 % de los 500 issues de SWE-bench Verified, por lo que es adecuado para pipelines que abren PRs automaticos sobre bugs reales con revision humana posterior.
- Automatizacion de tareas de terminal y DevOps: con un 79,5 % de exito en Terminal-Bench 2.0, puede ejecutar comandos y secuencias de shell en entornos controlados para tareas de mantenimiento, limpieza de logs o despliegues repetitivos.
- Orquestacion de herramientas en asistentes internos: la tasa de acierto en tool calling del 99,8 % (1.198 de 1.200) lo hace apto para agentes que encadenan APIs, consultas a bases de datos y acciones sobre sistemas internos con esfuerzo de pensamiento bajo para reducir latencia.
- Generacion de codigo en produccion con contexto muy largo: la cache ampliada a 6.086.715 tokens al 90 % de cada tarjeta permite mantener conversaciones o sesiones de refactorizacion sobre repositorios extensos sin truncar el contexto.
- Redaccion tecnica con control factual: la tasa de 0,1 % de hechos inventados en el test de Tileward lo hace util para generar documentacion, informes o resumenes donde la fidelidad a las fuentes es critica.
- Evaluacion comparativa de cuantizaciones: al ser una version comprimida del modelo original con metricas publicadas frente a el, sirve como referencia para equipos que evaluan si merece la pena desplegar una version cuantizada a 4 bits en lugar del modelo completo.
- Servicio de inferencia autoalojado con restricciones de memoria: la reduccion de 192,5 GiB a 128,1 GiB por tarjeta permite desplegar el modelo en configuraciones de 8 GPUs con menor huella de memoria, o aumentar el batch y la longitud de contexto en la misma infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Original (Kimi K3.1 Pro) | TWX2.5 | Metrica |
|---|---|---|---|
| MMLU (5-shot, 14.042 preguntas) | 91,1 | 90,5 | accuracy % |
| SWE-bench Verified (500 issues) | 383 resueltos (76,6 %) | 381 resueltos (76,2 %) | issues resueltos % |
| DeepSWE (113 tareas) | 89 resueltos (78,8 %) | 87 resueltos (77,0 %) | tareas resueltas % |
| Terminal-Bench 2.0 (78 tareas) | 60 resueltos (76,9 %) | 62 resueltos (79,5 %) | tareas resueltas % |
| Tool calls (test Tileward, 1.200 llamadas) | 1.200 | 1.198 (99,8 %) | llamadas correctas % |
| Hechos inventados (test Tileward) | 0,0 % | 0,1 % | tasa de error % (menor es mejor) |
| Coincidencia de siguiente palabra | – | 88,4 % | % de coincidencia con el original |
| Peso en disco | 1.561,3 GB | 1.008,3 GB | tamaño |
| Memoria cargada por tarjeta | 192,5 GiB | 128,1 GiB | memoria |
| Tokens en cache (90 % de cada tarjeta) | 2.135.421 | 6.086.715 | tokens |

## Requisitos de hardware

- Memoria cargada por tarjeta segun el autor: 128,1 GiB por GPU en la configuracion de referencia de 8 tarjetas, frente a 192,5 GiB del modelo original.
- Peso total en disco: 1.008,3 GB, ya almacenado en 4 bits.
- GPUs recomendadas: no disponibles de forma explicita, pero la medicion del autor sobre 8 tarjetas con 128,1 GiB cargados por tarjeta implica GPUs de 141 GB o superiores (clase H200 o similar); no cabe en GPUs de consumo como RTX 4090 (24 GB).
- Opciones de despliegue: no disponibles en la informacion proporcionada; el autor no publica pesos en Hugging Face y los ofrece bajo peticion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Peso en disco | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro (Moonshot AI) | 1.561,3 GB | 91,1 | Kimi K3.1 Pro License | Pesos publicos en Hugging Face |
| Tileward Kimi K3.1 Pro TWX3 | 1.178,4 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |
| Tileward Kimi K3.1 Pro TWX2.5 | 1.008,3 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |

No hay datos publicados en la informacion disponible sobre otros modelos comparables de la misma categoria (mismo tamano o misma tarea de agente de codigo).

## Limitaciones y advertencias

- Los pesos no se publican en Hugging Face: el acceso es bajo peticion mediante reunion con un ingeniero de Tileward, lo que impide descarga directa y automatizacion.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- La compresion introduce una perdida medible: 0,6 puntos en MMLU, dos issues menos en SWE-bench Verified, dos tareas menos en DeepSWE y dos llamadas de herramienta erroneas de 1.200.
- La tasa de hechos inventados sube de 0,0 % a 0,1 %, lo que, aunque pequeña, supone un riesgo no nulo en aplicaciones donde la exactitud factual es critica.
- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La licencia es la Kimi K3.1 Pro License (etiquetada como `other`), por lo que las condiciones de uso comercial deben revisarse en el enlace de licencia del modelo base antes de desplegarlo en produccion.
- No se han publicado datos sobre sesgos conocidos, longitud de contexto nominal, parametros totales, parametros activos ni requisitos de hardware detallados.
- El modelo base tiene fecha de creacion 2026-11-16 y de actualizacion 2026-11-30, con 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad muy reciente y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX2.5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Version TWX3: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX3
- Web de Tileward: https://tileward.com
- Investigacion R-013: https://tileward.com/research/a-smaller-kimi-k3-1-pro/
- Evaluaciones: https://tileward.com/evals/
- Evaluaciones del modelo comprimido: https://tileward.com/evals/#compressed-model-k31-pro
- Investigacion de Tileward: https://tileward.com/research/
- Reserva de reunion con ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
