# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Granite-4.2-8b-GGUF es la version cuantizada en formato GGUF del modelo base ibm-granite/granite-4.2-8b, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 8.790 millones de parametros desarrollado por IBM, orientado a generacion de texto y conversacion. Esta publicacion no introduce un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que va desde Q2_K (3,41 GB) hasta Q8_0 (9,35 GB), pensada para ejecutar el modelo en hardware de consumo y estaciones de trabajo.

El interes practico de esta ficha reside en que permite desplegar un modelo de 8B con licencia Apache 2.0 en GPUs consumer, con una evaluacion publicada de la degradacion de calidad por cuantizacion (divergencia KL y acuerdo top-1 frente a la referencia BF16). El autor documenta ademas requisitos de hardware y tamanos de fichero concretos, lo que facilita la planificacion del despliegue.

La informacion disponible no incluye datos sobre la arquitectura interna del modelo base, el dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks de tareas, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer denso, segun nomenclatura del autor) |
| Parametros totales | 8.791.592.960 (8,79 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ibm-granite/granite-4.2-8b en la documentacion proporcionada. Por el numero de parametros y la nomenclatura, se trata de un modelo denso de 8,79 mil millones de parametros con una ventana de contexto de 32K tokens, segun la tabla de hardware del autor. No se especifican el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion: el autor ha generado la escalera de GGUF con calibracion mediante imatrix (matriz de importancia) y ha evaluado cada nivel frente a una referencia BF16 en GGUF, midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y un corpus de prosa reservado. Esta evaluacion permite elegir el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Ejecucion local con llama.cpp y compatibilidad con endpoints (tag endpoints_compatible).
- Despliegue en hardware de consumo gracias a los formatos GGUF cuantizados.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en una maquina de sobremesa usando la cuantizacion Q4_K_M (5,35 GB), que mantiene un acuerdo top-1 del 89,21% frente a la referencia BF16 y cabe en GPUs de 8-12 GB.
- Despliegue en portatiles y equipos sin GPU dedicada: la variante Q2_K (3,41 GB) permite ejecucion en CPU con llama.cpp, a costa de una fidelidad menor (72,28% de acuerdo top-1).
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o transcripciones de varias decenas de paginas en una sola pasada.
- Generacion de texto en pipelines por lotes: la cuantizacion Q8_0 (9,35 GB) ofrece un 97,44% de acuerdo top-1 con la referencia y es adecuada cuando se prioriza la fidelidad sobre el rendimiento, por ejemplo en generacion de borradores o clasificacion de contenido.
- Prototipado de aplicaciones sobre llama.cpp: la etiqueta endpoints_compatible facilita integrar el modelo en servicios HTTP locales para pruebas de concepto antes de migrar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL publicados permiten medir el impacto real de cada nivel de cuantizacion en una tarea concreta antes de fijar el formato de produccion.
- Inferencia en estaciones de trabajo con mucha memoria: en Mac Studio con 128 GB o GPUs de 48-96 GB se puede ejecutar Q8_0 con contexto completo de 32K sin desbordar a memoria del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,41 GB | 0,528974 | 72,28% | 0,646606 | 68,00% |
| Q3_K_M | 4,35 GB | 0,248784 | 82,00% | 0,238110 | 81,22% |
| IQ4_XS | 4,82 GB | 0,119851 | 87,97% | 0,097859 | 87,69% |
| Q4_K_S | 5,09 GB | 0,111676 | 88,14% | 0,090314 | 88,72% |
| Q4_K_M | 5,35 GB | 0,097330 | 89,21% | 0,073322 | 89,34% |
| Q5_K_M | 6,25 GB | 0,050171 | 92,88% | 0,031393 | 93,10% |
| Q6_K | 7,22 GB | 0,023382 | 95,43% | 0,013117 | 95,47% |
| Q8_0 | 9,35 GB | 0,011274 | 97,44% | 0,003813 | 97,56% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,41 GB (Q2_K) y 9,35 GB (Q8_0) solo para los pesos; hay que anadir el espacio para la cache KV segun la longitud de contexto.
- GPUs recomendadas segun el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas con Q8_0 y contexto completo; las cuantizaciones Q4_K_M y Q5_K_M son adecuadas para GPUs de 8-12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con descarga directa desde Hugging Face mediante `llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`. Otros motores compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, esta publicacion se diferencia de otras distribuciones GGUF por incluir calibracion imatrix y una evaluacion KL/top-1 publicada por nivel de cuantizacion, lo que permite comparar directamente la fidelidad entre formatos. La comparativa con otros modelos de 8B queda como no disponible.

## Limitaciones y advertencias

- La calidad se degrada de forma notable en las cuantizaciones mas agresivas: Q2_K reduce el acuerdo top-1 al 72,28% en WikiText-2 y al 68,00% en el corpus reservado, con una divergencia KL de 0,53 y 0,65 respectivamente.
- La evaluacion de fidelidad se limita a divergencia KL y acuerdo top-1 sobre texto; no mide rendimiento en tareas de razonamiento, codigo o instrucciones, por lo que no garantiza el comportamiento en esos dominios.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se aplican los riesgos habituales de los modelos de lenguaje.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo base ibm-granite/granite-4.2-8b antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; se trata de una publicacion reciente sin validacion comunitaria.
- El contexto de 32K requiere memoria adicional para la cache KV; en GPUs de 24 GB con Q8_0 el margen es limitado y puede obligar a reducir la ventana efectiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
