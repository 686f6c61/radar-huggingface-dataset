# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es un repositorio de cuantizaciones GGUF del modelo ibm-granite/granite-3.0-8b-instruct, desarrollado por Xylolabs y calibrado con imatrix para su uso en llama.cpp. El modelo base es un transformer denso de 8.170.848.256 parametros (~8,17 mil millones) de IBM, orientado a generacion de texto conversacional con instrucciones.

El repositorio ofrece ocho niveles de cuantizacion, desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), lo que permite desplegar el modelo en un rango amplio de hardware, desde GPUs consumer de 12 GB hasta Apple Silicon, manteniendo hasta 32K de contexto segun la model card. La utilidad practica del repositorio es doble: reduce la huella de memoria del modelo base y publica metricas de fidelidad (divergencia KL y acuerdo top-1 contra la referencia BF16) para cada nivel de cuantizacion.

Es relevante ahora porque estandariza el despliegue local de un modelo de 8B con licencia Apache 2.0, y porque la calibracion con imatrix y las metricas publicadas permiten elegir una cuantizacion con datos objetivos en lugar de estimaciones. El repo ocupa 71,6 GB en total y acumula 9953 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base ibm-granite/granite-3.0-8b-instruct; no se detalla en la informacion disponible) |
| Parametros totales | 8.170.848.256 (~8,17B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la model card (con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 3.0, de 8.170.848.256 parametros, afinado para instrucciones. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica concreta de este repositorio es la cuantizacion GGUF calibrada con imatrix (importance matrix) para llama.cpp, derivada del checkpoint `5af56291` del modelo base. Xylolabs publica para cada cuantizacion la divergencia KL media y el acuerdo top-1 contra la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite cuantificar la perdida de fidelidad de cada nivel.

## Capacidades

- Generacion de texto conversacional con seguimiento de instrucciones (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Razonamiento multi-turno y contexto largo de hasta 32K tokens segun la model card.
- Ejecucion local mediante llama.cpp (comando `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M`).
- Capacidades de tool calling, agentes, vision, audio o modo think: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados en los metadatos).

## Casos de uso

- Despliegue local en GPU consumer de 12 GB: con Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) el modelo cabe en una RTX 3060 12 GB o RTX 4070, con 93,16% y 95,78% de acuerdo top-1 respectivamente, adecuado para asistentes personales offline.
- Inferencia en Apple Silicon: la model card indica que Q8_0 (8,7 GB) cabe en Macs con Apple Silicon y soporta hasta 32K de contexto, util para asistentes de escritorio con documentos largos.
- Atencion al cliente automatizada: el contexto de 32K permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia en el mismo prompt.
- Generacion de codigo en pipelines locales: al ejecutarse con llama.cpp, puede integrarse en herramientas de desarrollo o CI/CD que requieran inferencia sin salida a la nube.
- Prototipado de aplicaciones de texto con presupuesto de memoria ajustado: Q2_K (3,10 GB) permite probar el modelo en GPUs de 4-6 GB, asumiendo una caida de fidelidad (79,98% top-1 en WikiText-2).
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun el compromiso memoria/calidad en un entorno de produccion.
- Procesamiento de documentos largos en local: el contexto de 32K con Q8_0 (98,54% top-1) sirve para resumen y extraccion sobre textos extensos sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion contra la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,305592 | 79,98% | 0,365238 | 73,28% |
| Q3_K_M | 4,00 GB | 0,109187 | 87,59% | 0,112910 | 84,87% |
| IQ4_XS | 4,43 GB | 0,043943 | 92,06% | 0,040426 | 90,65% |
| Q4_K_S | 4,69 GB | 0,036546 | 92,34% | 0,036182 | 90,89% |
| Q4_K_M | 4,94 GB | 0,031078 | 93,16% | 0,030345 | 91,63% |
| Q5_K_M | 5,80 GB | 0,011178 | 95,78% | 0,011061 | 94,98% |
| Q6_K | 6,71 GB | 0,003906 | 97,45% | 0,004314 | 96,75% |
| Q8_0 | 8,68 GB | 0,001120 | 98,54% | 0,001423 | 98,40% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,68 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV, que no se cuantifica en estas cifras.
- La model card indica que el modelo cabe en GPUs de 12 GB o mas y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (8,7 GB).
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070 o superiores para Q4_K_M/Q5_K_M; GPUs de 4-6 GB solo con Q2_K o Q3_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M`); el repo es compatible con endpoints. Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8,17B | Hasta 32K | GGUF (8 niveles, imatrix) | Apache 2.0 | Hugging Face, llama.cpp |
| ibm-granite/granite-3.0-8b-instruct | 8,17B | No disponible | Pesos originales (BF16) | Apache 2.0 | Hugging Face |
| Alternativas GGUF de otros 8B | No disponible | No disponible | GGUF | No disponible | No disponible |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base de IBM, del que este repositorio es una cuantizacion.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: Q2_K baja al 73,28% de acuerdo top-1 en held-out, por lo que no es recomendable para tareas sensibles a la precision.
- El modelo base es un 8B denso; no se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Los idiomas soportados no estan especificados, por lo que no se puede garantizar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de ibm-granite/granite-3.0-8b-instruct.
- El contexto maximo de 32K se declara para Q8_0; con cuantizaciones menores y contextos largos, la memoria KV puede superar la VRAM disponible.
- El repositorio ocupa 71,6 GB por incluir todos los niveles de cuantizacion; descargar solo el archivo GGUF necesario.
- No se publican benchmarks de tareas ni latencias, lo que limita la evaluacion previa al despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
