# UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw

## Resumen

Glistening-Citrus-31B-exl3-2.50bpw es una cuantizacion de 2,50 bits por peso (bpw) del modelo base Vortex5/Glistening-Citrus-31B, realizada por el usuario UnstableLlama mediante la herramienta exllamav3 y el generador automatico ezexl3. El modelo base pertenece a la familia "gemma4" segun las etiquetas del Hub y cuenta con 31.000 millones de parametros nominales; el checkpoint cuantizado almacena 6.667.071.724 parametros en un repositorio de 13,4 GB.

La ficha corresponde a una revision extrema de cuantizacion: con 2,50 bpw el peso ocupa 12,42 GiB, lo que permite cargar un modelo de 31B en GPUs de consumo con 16 GB de VRAM, a costa de una divergencia KL de 0,028989 y una perplejidad de 1,3452 frente a 1,3021 del bf16 original. Es relevante ahora porque demuestra que la cuantizacion agresiva con exllamav3 (formato EXL3) hace viable la inferencia local de modelos de 31B en hardware consumer, aunque con perdida de calidad medible y no despreciable.

La licencia declarada es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato safetensors con el esquema de cuantizacion EXL3 de exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: gemma4) |
| Parametros totales | 31B nominales (6.667.071.724 parametros en el checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 2,50 bpw (revision SCP H5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Vortex5/Glistening-Citrus-31B en la documentacion proporcionada. La etiqueta `gemma4` del Hub sugiere que deriva de la familia Gemma 4 de Google, pero no se confirma en la model card. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica concreta disponible se refiere al proceso de cuantizacion: se ha aplicado exllamav3 con el algoritmo de cuantizacion SCP en el nivel H5 a 2,50 bits por peso, generando el repositorio de forma automatica con ezexl3. La model card incluye graficas de divergencia KL y perplejidad frente a bits por peso, y una tabla comparativa con otras revisiones del mismo modelo (3,50 bpw, 5,00 bpw, 6,00 bpw y bf16).

## Capacidades

- Generacion de texto autoregresiva (capacidad heredada del modelo base; no se detalla en la model card).
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La model card de esta revision se limita a documentar el proceso de cuantizacion, las metricas de calidad (KLD y PPL) y las revisiones alternativas; no describe capacidades funcionales del modelo.

## Casos de uso

- Inferencia local de un modelo de 31B en GPU de consumo: con 12,42 GiB de pesos, el modelo cabe en tarjetas de 16 GB (RTX 4080, RTX 4070 Ti Super, RTX 5080) dejando margen para la cache KV en contextos moderados. Es el caso de uso principal de esta revision.
- Despliegue en servidores con VRAM limitada: en un entorno con A10G o L4 de 24 GB se pueden servir varias instancias o mantener contextos largos, algo inviable con el bf16 de 58,25 GiB.
- Experimentacion e investigacion con modelos de 31B en una unica GPU: permite evaluar el comportamiento del modelo base antes de decidir si merece la pena desplegar una cuantizacion de mayor precision (3,50 o 5,00 bpw).
- Prototipado de aplicaciones de generacion de texto en estaciones de trabajo: integrable mediante el runtime de exllamav3, con la ventaja de que el modelo cabe en memoria junto con otras herramientas del entorno de desarrollo.
- Evaluacion comparativa de cuantizaciones: la tabla de KLD y PPL de la model card permite medir el impacto de bajar de 3,50 a 2,50 bpw (KLD pasa de 0,005321 a 0,028989) y decidir el punto de equilibrio calidad/memoria.
- Uso en entornos con restricciones de almacenamiento: el repositorio de 13,4 GB frente a los 58,25 GiB del bf16 reduce el espacio en disco y el tiempo de carga en mas de un 75 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de la cuantizacion:

| Revision | Tamano (GiB) | KLD | PPL |
|---|---|---|---|
| 2.50bpw SCP H5 (esta revision) | 12,42 | 0,028989 | 1,3452 |
| 3.50bpw SCP H5 | 15,83 | 0,005321 | 1,3082 |
| 5.00bpw SCP H5 | 20,94 | 0,001063 | 1,3035 |
| 6.00bpw H6 | 24,52 | 0,000387 | 1,3016 |
| bf16 (modelo base) | 58,25 | — | 1,3021 |

La divergencia KL de 0,028989 a 2,50 bpw es aproximadamente 27 veces mayor que la de 3,50 bpw y 27 veces menor que la de 5,00 bpw en sentido inverso; la perplejidad sube de 1,3021 (bf16) a 1,3452, un incremento del 3,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,42 GiB solo de pesos; con cache KV y overhead del runtime, se recomienda un minimo de 14-16 GB para contextos cortos y 24 GB para contextos largos.
- GPU recomendadas: RTX 4080 / 4080 Super (16 GB), RTX 4070 Ti Super (16 GB), RTX 5080 (16 GB), RTX 4090 (24 GB), RTX 5090 (32 GB), A10G (24 GB), L4 (24 GB), A100 (40/80 GB) y H100 (80 GB).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas; en tarjetas de 12 GB no cabe con margen para cache KV.
- Opciones de despliegue: exllamav3 (runtime nativo para el formato EXL3); no es compatible con llama.cpp, Ollama ni vLLM en el momento de la publicacion, ya que el formato EXL3 es especifico de exllamav3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-2.50bpw | 31B (6,67B en checkpoint) | no disponible | PPL 1,3452 / KLD 0,028989 | Apache 2.0 | safetensors EXL3 |
| Glistening-Citrus-31B-exl3-3.50bpw | 31B | no disponible | PPL 1,3082 / KLD 0,005321 | Apache 2.0 | safetensors EXL3 |
| Glistening-Citrus-31B-exl3-5.00bpw | 31B | no disponible | PPL 1,3035 / KLD 0,001063 | Apache 2.0 | safetensors EXL3 |
| Glistening-Citrus-31B (bf16) | 31B | no disponible | PPL 1,3021 | Apache 2.0 | safetensors bf16 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw introduce una perdida de calidad medible: la divergencia KL de 0,028989 es notablemente superior a la de 3,50 bpw (0,005321), por lo que se recomienda validar tareas concretas antes de usar esta revision en produccion.
- La perplejidad aumenta un 3,3 % respecto al bf16 (1,3452 frente a 1,3021); en tareas sensibles a errores (codigo, matematicas, razonamiento) el impacto puede ser mayor que el sugerido por la PPL.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la documentacion proporcionada.
- El formato EXL3 solo es compatible con exllamav3; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI, lo que restringe las opciones de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Vortex5/Glistening-Citrus-31B mantiene la misma licencia y no impone restricciones adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Perfil del autor del modelo base: https://huggingface.co/Vortex5
- Revision 3.50bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Revision 5.00bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Revision 6.00bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Repositorio ezexl3: https://github.com/UnstableLlama/ezexl3
