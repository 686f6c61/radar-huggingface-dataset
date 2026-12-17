# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini-GGUF es la version cuantizada en formato GGUF de Raon-1-mini, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por KRAFTON y convertido a GGUF por Xylolabs. El modelo esta disenado para generacion de texto conversacional y soporta coreano e ingles como idiomas principales. La relevancia de esta publicacion reside en que ofrece el modelo base en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0) con metricas de fidelidad (KL divergence y top-1 agreement) frente a los pesos de referencia, permitiendo desplegar el modelo en hardware de consumo con perdidas controladas de calidad.

El repositorio incluye ocho variantes de cuantizacion con tamanos que van desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0), asi como un drafter DFlash2 para decodificacion especulativa. La model card proporciona tablas detalladas de requisitos de memoria y contexto maximo por cuantizacion, lo que facilita la seleccion de la variante adecuada segun el hardware disponible. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la cuantizacion (64K con Q4_K_S y Q6_K; 256K con Q8_0) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en MXFP8/BF16 en el repositorio original |

## Arquitectura y entrenamiento

Raon-1-mini emplea una arquitectura MoE (mixture of experts) segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de expertos, la dimension del modelo, el numero de capas ni la composicion del dataset de entrenamiento en la informacion proporcionada. Tampoco se especifica si se aplicaron tecnicas de RLHF o DPO.

La model card de la version GGUF indica que los pesos de referencia se publicaron en MXFP8 y que KRAFTON cuantizo sus propios archivos desde pesos BF16. Xylolabs realizo la conversion a GGUF y la cuantizacion posterior. Se menciona la disponibilidad de un drafter DFlash2 para decodificacion especulativa, lo que sugiere que el modelo base esta preparado para tecnicas de aceleracion de inferencia mediante draft models.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Soporte de arquitectura MoE, lo que permite activar solo un subconjunto de parametros por token (los detalles de activacion no estan disponibles).
- Compatibilidad con llama.cpp mediante el fork de KRAFTON (rama `raon-1-mini`).
- Decodificacion especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Soporte de plantillas de chat via `--jinja` en llama-server.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto de hasta 64K o 256K tokens segun la cuantizacion, adecuado para aplicaciones de atencion al cliente o chatbots en entornos con recursos limitados.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante Q4_K_S (18,7 GB) permite ejecutar el modelo con 64K de contexto en una GPU consumer de gama alta, como una RTX 4090, manteniendo un 91,79% de top-1 agreement en WikiText-2.
- Inferencia acelerada con decodificacion especulativa: el drafter DFlash2 incluido permite reducir la latencia en generacion autoregresiva combinado con el objetivo Q8_0, util en aplicaciones interactivas donde la latencia por token es critica.
- Servicio de generacion de texto en produccion con vLLM o llama-server: el formato GGUF y la compatibilidad con `--jinja` facilitan la integracion en pipelines de inferencia existentes basados en llama.cpp.
- Evaluacion comparativa de cuantizaciones: las metricas de KL divergence y top-1 agreement publicadas permiten seleccionar la cuantizacion optima segun el compromiso entre calidad y memoria disponible para un caso de uso concreto.
- Investigacion sobre modelos MoE cuantizados: el repositorio ofrece un conjunto de cuantizaciones con metricas de fidelidad detalladas, util para estudiar el impacto de la cuantizacion en modelos MoE.
- Aplicaciones de generacion de texto en entornos con memoria limitada: la variante Q2_K (13,14 GB) permite ejecutar el modelo en GPUs de 16 GB, aunque con una perdida notable de calidad (79,29% de top-1 en WikiText-2).

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL divergence y top-1 agreement) frente a los pesos MXFP8 de referencia, evaluadas en WikiText-2, Chat y Held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Xylolabs Q6_K | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Xylolabs Q5_K_M | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Xylolabs Q4_K_M | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Xylolabs Q4_K_S | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| Xylolabs IQ4_XS | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Xylolabs Q3_K_M | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Xylolabs Q2_K | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que anadir el overhead de contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas segun la model card:
  - 24 GB de memoria: `Raon-1-mini-Q4_K_S.gguf` (18,7 GB) con contexto de 64K.
  - 32 GB de memoria: `Raon-1-mini-Q6_K.gguf` (25,8 GB) con contexto de 64K.
  - 48 GB de memoria: `Raon-1-mini-Q8_0.gguf` (30,7 GB) con contexto de 256K.
- Cabe en GPU consumer: si, la variante Q4_K_S en una GPU de 24 GB (por ejemplo, RTX 4090). Las variantes Q2_K y Q3_K_M podrian caber en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (fork de KRAFTON, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior) mediante `llama-server`; compatible con `--jinja` y decodificacion especulativa con DFlash2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo base es KRAFTON/Raon-1-mini, pero no se han facilitado datos de arquitectura, parametros ni rendimiento de alternativas de la misma categoria.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo a partir de el.
- La cuantizacion Q2_K presenta una perdida significativa de calidad (79,29% de top-1 en WikiText-2), por lo que no se recomienda para produccion.
- El modelo solo soporta coreano e ingles; no hay informacion sobre otros idiomas.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La ejecucion requiere el fork de KRAFTON de llama.cpp (rama `raon-1-mini`), lo que limita la compatibilidad con versiones estandar de llama.cpp u otras herramientas de inferencia.
- El contexto maximo depende de la cuantizacion: 64K para Q4_K_S y Q6_K, 256K para Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE incluido en el repositorio.
- El repositorio ocupa 162,7 GB en total, lo que puede ser un inconveniente para descargas completas; se recomienda descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
