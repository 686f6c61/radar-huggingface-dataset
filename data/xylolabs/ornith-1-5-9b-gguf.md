# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la familia de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta disenado para generacion de texto conversacional. Esta publicacion no introduce un modelo nuevo, sino que empaqueta el modelo base en ocho niveles de cuantizacion, desde Q2_K hasta Q8_0, calibrados con imatrix y evaluados frente a una referencia BF16 en GGUF.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 9B en hardware de consumo con perdidas de calidad medibles y documentadas. La model card incluye una tabla de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que facilita elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad. La licencia MIT del modelo base se mantiene en esta redistribucion.

El repositorio ocupa 49,2 GB en total, aunque cada archivo individual pesa entre 3,91 GB (Q2_K) y 9,79 GB (Q8_0). La model card indica soporte de contexto de 32K en las configuraciones de hardware listadas. No se proporcionan datos sobre arquitectura interna, composicion del dataset de entrenamiento ni resultados de benchmarks de capacidad en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle en la model card) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B en la documentacion proporcionada. El recuento de parametros (9,2B) y la naturaleza conversacional del pipeline (text-generation) son los unicos datos tecnicos confirmados. No se especifica si emplea atencion lineal, decodificacion especulativa, mezcla de expertos ni ninguna otra innovacion arquitectonica.

Respecto al entrenamiento, la model card de esta publicacion GGUF no documenta el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico relevante desde el punto de vista del proceso es la metodologia de cuantizacion: las ocho variantes han sido calibradas con imatrix y evaluadas contra una referencia BF16 en GGUF mediante divergencia KL media y acuerdo top-1, sobre WikiText-2 y un conjunto de prosa reservada.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Ejecucion local mediante llama.cpp, con soporte de los formatos GGUF publicados.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repositorio).
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Cobertura multilingue: no disponible.

## Casos de uso

- Prototipado local en estaciones de trabajo: con Q4_K_M (5,78 GB) el modelo cabe en GPUs de consumo de 8-12 GB, lo que permite iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Despliegue en portatiles y equipos con GPU integrada: Q2_K (3,91 GB) o Q3_K_M (4,74 GB) permiten ejecutar el modelo en hardware modesto, aceptando la perdida de fidelidad documentada (75,10% y 84,87% de acuerdo top-1 respectivamente).
- Servicio de chat de baja latencia en una RTX 4090 o 3090: con Q8_0 (9,79 GB) y contexto de 32K segun la model card, el modelo deja margen de VRAM para el cache KV y ofrece la mayor fidelidad de la escalera (98,06% top-1 en WikiText-2).
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 permite seleccionar el nivel adecuado para un pipeline de investigacion sin reentrenar ni recalibrar.
- Generacion de texto en entornos air-gapped: al ser pesos GGUF con licencia MIT, puede desplegarse en infraestructura sin conexion externa y modificarse libremente.
- Integracion en aplicaciones de escritorio o CLI: el comando `llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M` descarga y ejecuta el modelo directamente, adecuado para herramientas internas y demos.

## Benchmarks y rendimiento

La model card no incluye benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,91 GB | 0,369735 | 75,10% | 0,332749 | 76,33% |
| Q3_K_M | 4,74 GB | 0,140596 | 84,87% | 0,129023 | 85,13% |
| IQ4_XS | 5,33 GB | 0,057865 | 90,86% | 0,047032 | 90,88% |
| Q4_K_S | 5,49 GB | 0,090474 | 88,75% | 0,060145 | 89,75% |
| Q4_K_M | 5,78 GB | 0,086419 | 89,07% | 0,055736 | 90,20% |
| Q5_K_M | 6,64 GB | 0,071174 | 90,65% | 0,035467 | 92,34% |
| Q6_K | 7,56 GB | 0,011562 | 96,26% | 0,005605 | 96,79% |
| Q8_0 | 9,79 GB | 0,004728 | 98,06% | 0,002012 | 98,22% |

Destaca que IQ4_XS supera a Q4_K_S y Q4_K_M en KL y top-1 con menos tamano (5,33 GB frente a 5,49 y 5,78 GB), y que Q6_K da un salto notable de fidelidad (96,26% top-1) respecto a Q5_K_M (90,65%).

## Requisitos de hardware

- VRAM estimada: entre 3,91 GB (Q2_K) y 9,79 GB (Q8_0) solo para los pesos; hay que anadir el cache KV para el contexto deseado (la model card indica 32K en las configuraciones listadas).
- GPUs recomendadas segun la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- GPU de consumo: Q4_K_M (5,78 GB) e IQ4_XS (5,33 GB) caben en tarjetas de 8 GB o mas con contexto reducido; Q2_K y Q3_K_M caben en 6 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el destino declarado; el formato GGUF tambien es compatible con Ollama y otros runners basados en llama.cpp. No se mencionan vLLM ni TGI para esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-9B-GGUF | 9,2B | 32K (segun model card) | MIT | GGUF |
| Modelos comparables de ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se documenta mitigacion especifica.
- La cuantizacion introduce perdida de fidelidad medible: Q2_K baja al 75,10% de acuerdo top-1 en WikiText-2, lo que puede degradar tareas que requieran precision.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- La licencia MIT permite uso comercial y modificacion, pero el modelo base podria tener condiciones adicionales no reflejadas en esta publicacion; conviene verificar la model card de ornith-ai/Ornith-1.5-9B.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del autor (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
