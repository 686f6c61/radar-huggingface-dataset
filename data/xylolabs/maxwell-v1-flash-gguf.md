# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash-GGUF es la version cuantizada en formato GGUF de Maxwell-V1.0-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Maxwell y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 35 000 millones de parametros totales y 3 000 millones de parametros activos por token (ambos excluyendo embeddings), y esta disenado para razonamiento, uso agentico y contexto largo a un coste de inferencia reducido.

La relevancia de esta publicacion radica en que el modelo base declara soporte de hasta 256 000 tokens de contexto y una arquitectura de atencion dispersa por bloques denominada Maxwell Block Sparse Attention (MBSA), que limita la atencion principal a 4096 tokens por grupo KV manteniendo disponible la cache KV historica completa. Xylolabs distribuye cinco cuantizaciones (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) con metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite elegir el compromiso entre precision y memoria de forma cuantificada.

El repositorio ocupa 130,1 GB, las cuantizaciones van de 17,80 GB (Q3_K_M) a 39,26 GB (Q8_0), y la licencia declarada es Apache 2.0 tanto para el modelo original como para la conversion. Con 7917 descargas, es una opcion practica para desplegar un MoE de 35B en GPU de 24 GB a 80 GB mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con Maxwell Block Sparse Attention (MBSA) y Manifold-Constrained Hyper-Connections |
| Parametros totales | 36 810 559 422 (metadatos del Hub); 35B segun la model card del modelo base, excluyendo embeddings |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens en el modelo original; la configuracion de ejemplo usa 32K (`-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con imatrix: `Maxwell-V1-Flash.imatrix`, 409,70 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Tabla de cuantizaciones disponibles, con tamano y metricas de precision frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14 % | 0,028775 | 94,28 % | 0,055147 | 89,94 % |
| Q6_K | 30,37 GB | 0,109851 | 88,08 % | 0,053008 | 91,80 % | 0,093705 | 86,72 % |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00 % | 0,229617 | 83,10 % | 0,400551 | 74,33 % |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70 % | 0,268583 | 81,61 % | 0,464970 | 71,35 % |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12 % | 0,465470 | 77,63 % | 0,815610 | 64,75 % |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con un backbone mayoritariamente MoE que combina expertos enrutados de granularidad fina con componentes siempre activos (la model card se interrumpe en ese punto de la descripcion). Introduce dos innovaciones tecnicas declaradas: la Maxwell Block Sparse Attention (MBSA), en la que cada grupo KV mantiene cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens, y anade hasta 16 bloques remotos seleccionados por un indexador aprendido, acotando la atencion principal a 4096 tokens por grupo KV mientras la cache KV del historial completo sigue disponible; el kernel de MBSA es, segun la model card, 6,7 veces mas rapido que GQA denso a 256K. La segunda innovacion son las Manifold-Constrained Hyper-Connections: multiples flujos residuales con agregacion aprendida dependiente de la entrada y mezcla restringida, que amplian el flujo de informacion sin evaluaciones adicionales de atencion ni de feed-forward.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card original enlaza un informe tecnico (`Maxwell_v1_flash_tech_report.pdf`) en el repositorio de GitHub del proyecto, que no se ha incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y uso agentico, segun la descripcion del modelo base ("strong reasoning, agentic, and long-context capabilities").
- Contexto largo de hasta 256K tokens en el modelo original, con cache KV completa disponible pese a la atencion dispersa.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue gestionado.
- Ejecucion mediante llama.cpp con la arquitectura Maxwell anadida en el PR #32643 del repositorio ggml-org/llama.cpp.
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento sobre documentos extensos: el modelo original admite hasta 256K tokens de contexto y la MBSA mantiene la cache KV historica completa, por lo que puede resumir, extraer datos o responder preguntas sobre contratos, informes o codebases completos en una sola pasada cuando se dispone de memoria suficiente (por ejemplo, Q4_K_M con 32 GB de VRAM a 32K de contexto).
- Asistente conversacional autoalojado: con la cuantizacion Q4_K_M (22,35 GB) el modelo cabe en una GPU de 32 GB y ofrece un 83,10 % de acuerdo top-1 frente a BF16 en el conjunto Chat, suficiente para dialogos multi-turno en produccion con plantilla `--jinja`.
- Analisis de codigo y tareas de desarrollo: la model card orienta el despliegue a agentes de codificacion que ejecutan llama.cpp con la arquitectura Maxwell; el modelo actua como backend de un agente que navega repositorios y razona sobre fragmentos largos de codigo.
- Pipelines de procesamiento por lotes sobre texto: al ser un MoE con solo 3B parametros activos, el coste por token es bajo frente a un modelo denso de 35B, lo que resulta adecuado para clasificacion, extraccion y generacion masiva cuando se prioriza el throughput.
- Despliegue en una unica GPU de 24 GB: la model card indica que con 24 GB se puede hacer offload manteniendo 32K de contexto; es un escenario realista para prototipado, entornos de investigacion o servidores de baja concurrencia.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 frente a BF16 permiten seleccionar la cuantizacion segun el presupuesto de memoria y la perdida de precision tolerada; por ejemplo, Q4_K_M reduce el tamano a 22,35 GB frente a los 39,26 GB de Q8_0 a costa de una KL de 0,419570 frente a 0,063726 en WikiText-2.
- Servicio de alta precision en GPU de 80 GB: con Q8_0 (39,26 GB) y 32K de contexto se obtiene un 89,94 % de acuerdo top-1 en held-out, adecuado para aplicaciones donde el error de cuantizacion es critico.
- Despliegue con contexto ampliado: aunque la configuracion de ejemplo usa 32K, el modelo original soporta hasta 256K; con una GPU de 80 GB y Q4_K_M o Q6_K queda margen de VRAM para ampliar `-c` mas alla de 32K, sometiendo la atencion esparsa a mayor recorrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de cuantizacion frente a BF16 (KL divergence y acuerdo top-1 en WikiText-2, Chat y held-out), ya recogidas en la tabla de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada segun la tabla de hardware de la model card: 24 GB con offload y 32K de contexto; 32 GB con Q4_K_M (22,4 GB) y 32K; 48 GB con Q6_K (30,4 GB) y 32K; 80 GB con Q8_0 (39,3 GB) y 32K.
- Cuantizacion mas pequena disponible: Q3_K_M, con 17,80 GB, apta para GPUs de 24 GB sin offload completo.
- GPU recomendadas: la model card cita compilacion con `-DGGML_CUDA=ON` para GPUs NVIDIA y `-ngl 99`; no se especifican modelos concretos como A100, H100 o RTX 4090, aunque los tamanos de 24 GB, 32 GB, 48 GB y 80 GB corresponden a las clases de VRAM de RTX 3090/4090, A6000, A40/L40S y A100/H100 respectivamente.
- Compatibilidad con GPU de consumo: si, en placas de 24 GB con offload a 32K (la model card indica "24 GB | offload | 32K") o con Q3_K_M (17,80 GB) completamente en GPU.
- Opciones de despliegue: llama.cpp con el PR #32643 (que anade la arquitectura Maxwell) y `llama-server` con `--jinja`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. vLLM, Ollama y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La unica cifra de rendimiento declarada es que el kernel de MBSA es 6,7 veces mas rapido que GQA denso a 256K.

## Comparativa con modelos similares

No se han publicado comparativas del modelo con alternativas en la informacion disponible. La model card enlaza un archivo `BENCHMARKS.md` que mencionaria "rivals", pero su contenido no se ha incluido en los datos proporcionados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Maxwell-V1-Flash-GGUF | 36,8B totales / 3B activos | Hasta 256K en el modelo original (32K en la configuracion de ejemplo) | Apache 2.0 | GGUF |
| maxwell-model/Maxwell-V1-Flash | 35B totales / 3B activos | Hasta 256K | Apache 2.0 | Original (no GGUF) |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La arquitectura Maxwell requiere una version de llama.cpp que incluya el PR #32643; las builds estandar no cargaran el modelo sin ese parche.
- La cuantizacion Q4_K_M cae al 77,00 % de acuerdo top-1 en WikiText-2 y al 74,33 % en held-out, con KL de 0,419570 y 0,400551 respectivamente; Q3_K_M desciende al 70,12 % / 64,75 %, lo que puede degradar tareas sensibles a la precision.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad factual ni tasas de alucinacion; aplica el riesgo habitual de los modelos de lenguaje generativos.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados: no disponible; la model card no especifica cobertura linguistica, por lo que conviene validar el rendimiento en castellano antes de usarlo en produccion.
- El contexto de 256K es una capacidad declarada del modelo original; la configuracion de ejemplo de esta conversion usa 32K y no se proporcionan metricas de degradacion a 256K tras la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el archivo `NOTICE` del repositorio nombra el modelo fuente.
- Uso del imatrix: la model card indica que los ficheros se generaron con `Maxwell-V1-Flash.imatrix` (409,70 MB); cubrir el caso de uso con el mismo corpus puede ser relevante para reproducir las metricas publicadas.
- El repositorio pesa 130,1 GB, por lo que descargar el conjunto completo no es necesario: cada cuantizacion se descarga de forma individual.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base en Hugging Face: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/maxwell-v1-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp que anade la arquitectura Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Informe tecnico: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- Repositorio GitHub del modelo base: https://github.com/maxwell-model/Maxwell-V1-Flash
- Web del proyecto Maxwell: https://maxwell-llm.ai/
- Playground de chat: https://maxwell-llm.ai/playground
- Comparativa de cuantizaciones (referenciada, no incluida): BENCHMARKS.md en el repositorio GGUF
