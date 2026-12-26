# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicadas por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), desarrollado originalmente por Alibaba Qwen, y esta variante redistribuye pesos cuantizados calibrados con imatrix desde IQ1_S hasta Q8_0.

El interés de esta ficha radica en que ofrece una matriz completa de cuantizaciones con métricas de fidelidad respecto a la referencia BF16/F16 (divergencia KL y acuerdo top-1 sobre WikiText-2), lo que permite elegir el compromiso entre tamaño en disco y degradación de calidad. El repositorio ocupa 68,6 GB en total y acumula 17.217 descargas.

La relevancia práctica es directa: permite ejecutar un modelo de 7,6B en GPUs de 8 GB o en Apple Silicon con contextos de hasta 32K usando la cuantización Q4_K_M de 4,7 GB, algo imposible con los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5, modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun la model card (con Q4_K_M en 8 GB o Apple Silicon) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar de calibracion Qwen2.5-7B-Instruct.chat2.imatrix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de la familia Qwen2.5 con 7,6 mil millones de parámetros. Esta publicacion no entrena un modelo nuevo: cuantiza los pesos del modelo base de Qwen mediante calibracion imatrix, generando ficheros GGUF en un rango que va desde 1,904 GB (IQ1_S) hasta 8,082 GB (Q8_0). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; esos datos corresponden a la documentacion de Qwen y no se reproducen aqui.

La innovacion tecnica destacable de esta publicacion es la calibracion imatrix, que ajusta los factores de cuantizacion por capa usando estadisticas de activacion, y la publicacion de metricas de fidelidad frente a la referencia BF16/F16. Las mediciones se hicieron con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks de calibracion, 40 chunks held-out), reportando divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun los idiomas declarados.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct.
- Soporte de plantillas de chat mediante la opcion `--jinja` de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en metadatos).
- Ejecucion local en llama.cpp y motores derivados que consumen GGUF.
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con Q4_K_M (4,683 GB) el modelo cabe en GPUs de 8 GB y permite conversaciones multi-turno con contexto de hasta 32K, adecuado para prototipos sin dependencia de la nube.
- Generacion de codigo en estaciones de trabajo: el modelo base Qwen2.5-7B-Instruct esta orientado a tareas de codigo; la cuantizacion Q5_K_M (5,436 GB) conserva un 95,16% de acuerdo top-1 en WikiText-2, un compromiso razonable para autocompletado y refactorizacion local.
- Despliegue en Apple Silicon: la model card indica que Q4_K_M cabe en Macs con Apple Silicon hasta 32K de contexto, lo que habilita asistentes offline en portatiles.
- Procesamiento por lotes de texto en servidores modestos: con Q8_0 (8,082 GB) y 97,62% de acuerdo top-1 se puede usar en tareas de clasificacion o resumen donde la fidelidad prima sobre el coste de memoria.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 por tamano permite a un equipo de infraestructura elegir la cuantizacion minima que cumple un umbral de calidad para su caso de uso.
- Integracion en pipelines con llama.cpp: la invocacion `llama-cli -hf Xylolabs/Qwen2.5-7B-Instruct-GGUF:Q4_K_M --jinja -ngl 99` facilita pruebas reproducibles en CI y entornos de desarrollo.
- Atencion en coreano e ingles: los idiomas declarados permiten atender consultas bilingues en esos dos idiomas, aunque no se documenta cobertura de otros.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,082 GB | 0,0018 | 97,62% | 0,0016 | 98,01% |
| Q6_K | 6,245 GB | 0,0044 | 96,50% | 0,0038 | 96,72% |
| Q5_K_M | 5,436 GB | 0,0091 | 95,16% | 0,0070 | 95,86% |
| Q4_K_M | 4,683 GB | 0,0218 | 93,04% | 0,0148 | 93,97% |
| Q4_K_S | 4,449 GB | 0,0293 | 92,03% | 0,0232 | 92,96% |
| IQ4_NL | 4,438 GB | 0,0333 | 91,61% | 0,0274 | 92,38% |
| IQ4_XS | 4,212 GB | 0,0346 | 91,69% | 0,0283 | 92,49% |
| Q3_K_M | 3,800 GB | 0,0832 | 87,35% | 0,0656 | 88,86% |
| IQ3_M | 3,572 GB | 0,1037 | 85,94% | 0,0827 | 87,65% |
| IQ3_S | 3,499 GB | 0,1068 | 85,75% | 0,0831 | 87,89% |
| IQ3_XXS | 3,115 GB | 0,1675 | 81,77% | 0,1386 | 83,40% |
| Q2_K | 3,013 GB | 0,2576 | 77,00% | 0,2320 | 78,42% |
| IQ2_M | 2,777 GB | 0,2916 | 76,75% | 0,2671 | 77,33% |
| IQ2_S | 2,596 GB | 0,3856 | 73,42% | 0,3560 | 74,67% |
| IQ2_XS | 2,469 GB | 0,4345 | 72,45% | 0,4222 | 72,04% |
| IQ2_XXS | 2,273 GB | 0,7028 | 65,43% | 0,7106 | 64,78% |
| IQ1_M | 2,042 GB | 1,0481 | 56,58% | 1,1805 | 53,89% |
| IQ1_S | 1,904 GB | 1,5850 | 48,30% | 1,7358 | 43,77% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,9 GB (IQ1_S) hasta 8,1 GB (Q8_0) solo para pesos; hay que anadir el coste del contexto KV, que crece con la longitud de contexto (la model card cita hasta 32K en 8 GB con Q4_K_M).
- GPU recomendadas: la model card menciona GPUs de 8 GB o superiores y Apple Silicon Macs; no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas con Q4_K_M (4,683 GB) y cuantizaciones menores; con Q8_0 requiere al menos ~8 GB solo de pesos.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf` y `--jinja`), y por extension cualquier motor compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos rivales en la informacion proporcionada (la model card menciona un fichero BENCHMARKS.md con comparativas, pero su contenido no esta incluido). Se indica como referencia el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF | 7,615.616.512 | Hasta 32K (segun model card) | GGUF cuantizado (IQ1_S a Q8_0) | Apache 2.0 | Hugging Face, 17.217 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,615.616.512 | No disponible en esta ficha | Pesos originales (no GGUF) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,615.616.512 | No disponible | GGUF | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Las cuantizaciones agresivas degradan notablemente la calidad: IQ1_S cae a 48,30% de acuerdo top-1 en WikiText-2 e IQ1_M a 56,58%; no son recomendables para produccion.
- El modelo solo declara soporte de ingles y coreano; el rendimiento en castellano no esta documentado y puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de 7B en tareas de razonamiento abierto; no se publican evaluaciones de veracidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de copyright de Xylolabs Inc. y el modelo base.
- El contexto maximo de 32K se cita para Q4_K_M en 8 GB; con cuantizaciones mayores o contextos mas largos el requisito de memoria crece y no se detalla el coste KV exacto.
- Los benchmarks publicados miden fidelidad de cuantizacion, no capacidad de tareas; no sustituyen a evaluaciones de MMLU, HumanEval o GSM8K.
- El repositorio ocupa 68,6 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/accuracy-by-size.csv
