# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la version cuantizada en formato GGUF del decodificador de texto ("thinker") del modelo Sophon-Realtime-32B-Flash-BF16, desarrollado originalmente por adventists-ai y convertido a GGUF por Xylolabs. El objetivo de esta publicacion es facilitar la ejecucion local del modelo en llama.cpp y ecosistemas compatibles, ofreciendo cuantizaciones desde Q3_K_M hasta Q8_0 con metricas de fidelidad frente al BF16 original.

El modelo cuenta con 32.762.123.264 parametros (aproximadamente 32,8 mil millones) y esta orientado a generacion de texto conversacional en chino e ingles. La relevancia de esta entrega radica en que permite desplegar un modelo de 32B en hardware de consumo o GPUs de gama alta mediante cuantizacion K-quant e imatrix, con perdidas de acuerdo top-1 documentadas frente a la version de referencia.

La ficha se centra en la version GGUF; no se dispone de informacion detallada sobre la arquitectura interna, datos de entrenamiento o benchmarks de tareas del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el material indica que esta version GGUF contiene solo el decodificador de texto "thinker") |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se indica como limite oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | zh (chino) y en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix incluida (`Sophon-Realtime-32B-Flash.imatrix`, 30,60 MB) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, posible mezcla de expertos, etc.), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO. La model card solo indica que esta publicacion contiene los pesos BF16 del "thinker" convertidos a GGUF y cuantizados por Xylolabs, con cuantizacion asistida por una matriz de importancia (imatrix) para mejorar la fidelidad.

La innovacion destacable de esta entrega es la publicacion de metricas de fidelidad respecto al BF16 en tres conjuntos (40 fragmentos de WikiText-2, 20 de chat y 20 de held-out, en bloques de 512 tokens), con divergencia KL media y acuerdo top-1 para cada cuantizacion. Los valores oscilan entre una KL de 0,000685 y un 98,81 % de top-1 en Q8_0, y una KL de 0,050523 y un 91,61 % de top-1 en Q3_K_M.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Modo "thinker" de texto del modelo original (el decodificador de texto), orientado a razonamiento y generacion.
- Compatibilidad con llama.cpp mediante `llama-server` y la opcion `--jinja` para plantillas de chat.
- Soporte de cuantizacion K-quant e imatrix para ejecucion local en CPU y GPU.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o agentes multi-paso.

## Casos de uso

- Asistente conversacional local en chino e ingles: el modelo puede atender dialogos multiturno mediante `llama-server --jinja -c 32768`, aprovechando una ventana de hasta 32K tokens en despliegues locales.
- Prototipado de aplicaciones de IA en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M (19,76 GB) o Q3_K_M (15,97 GB) permiten cargar el modelo en GPUs de consumo de 24 GB o en configuraciones con CPU y RAM abundante.
- Evaluacion comparativa de calidad de cuantizaciones: las metricas de KL y top-1 permiten elegir el equilibrio entre tamano de archivo y fidelidad para un caso de uso concreto.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse con llama.cpp de forma local, se evita enviar conversaciones a servicios externos.
- Investigacion sobre confusion de modelos cuantizados: el imatrix y los datos de fidelidad frente a BF16 sirven de referencia para estudiar el efecto de la cuantizacion en modelos de 32B.
- Integracion en pipelines de generacion de texto por lotes: `llama-server` expone una API compatible con endpoints, lo que permite conectar el modelo a aplicaciones internas de procesamiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica unicamente metricas de fidelidad de las cuantizaciones frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 34,82 GB | 0,000685 | 98,81 % | 0,000573 | 99,02 % | 0,000611 | 98,41 % |
| Xylolabs Q6_K | 26,88 GB | 0,002299 | 98,08 % | 0,001711 | 98,31 % | 0,001823 | 97,84 % |
| Xylolabs Q5_K_M | 23,21 GB | 0,004594 | 97,50 % | 0,003465 | 97,96 % | 0,003409 | 97,31 % |
| Xylolabs Q4_K_M | 19,76 GB | 0,013806 | 95,73 % | 0,011394 | 96,18 % | 0,009583 | 95,72 % |
| Xylolabs Q4_K_S | 18,77 GB | 0,016686 | 95,29 % | 0,012971 | 96,10 % | 0,011656 | 95,14 % |
| Xylolabs IQ4_XS | 17,69 GB | 0,020251 | 94,75 % | 0,013146 | 96,16 % | 0,014480 | 95,06 % |
| Xylolabs Q3_K_M | 15,97 GB | 0,050523 | 91,61 % | 0,033689 | 93,35 % | 0,038118 | 91,82 % |

## Requisitos de hardware

- Los pesos Q8_0 ocupan 34,82 GB; la cache KV en f16 consume 262.144 bytes por token, es decir, 8,59 GB con 32K de contexto.
- Con Q4_K_M (19,76 GB) o Q3_K_M (15,97 GB) el modelo puede cargarse en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) siempre que la cache KV y los buffers adicionales quepan en la memoria disponible; con contexto reducido es viable, con 32K habria que valorar cuantizar la cache KV o usar offloading.
- Con Q8_0 se requiere una GPU de 40 GB o superior (A100 40/80 GB, H100) o bien una configuracion con varios modulos y offloading a RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 32768`), ecosistemas compatibles con GGUF como Ollama o interfaces derivadas de llama.cpp.
- La model card indica que se requiere llama.cpp commit `cd959bae` o posterior.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (mismo tamano o misma tarea). La propia model card menciona la existencia de una seccion `BENCHMARKS.md` con "all files and rivals", pero los valores no se incluyen en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-GGUF | 32,8B | 32K (ejemplo de uso) | Apache 2.0 | Hugging Face (GGUF) | - |
| Alternativas 32B GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al tratarse de un modelo de 32B, debe validarse en produccion.
- Idiomas: la model card declara solo chino e ingles; el modelo puede no mantener calidad en castellano u otros idiomas.
- Esta publicacion contiene solo el decodificador de texto ("thinker") del modelo original; el componente de "realtime" no esta incluido en estos GGUF.
- Restricciones de licencia: Apache 2.0 declarada por adventists-ai para el modelo original; se permite uso comercial con las condiciones de la licencia (atribucion y aviso).
- Las metricas de fidelidad publicadas son respecto al BF16 del propio modelo y no equivalen a rendimiento en tareas; no hay benchmarks externos en la informacion disponible.
- La cuantizacion Q3_K_M muestra un descenso notable de fidelidad (top-1 de 91,61 % en WikiText-2); para produccion conviene usar Q4_K_M o superior.
- Requiere una version reciente de llama.cpp (`cd959bae` o superior); versiones anteriores pueden no soportar correctamente la plantilla o el modelo.
- El contexto de 32.768 tokens aparece en el ejemplo de ejecucion y no como limite oficial documentado; no se ha confirmado la maxima longitud soportada por la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Modelo original: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo en Hugging Face
