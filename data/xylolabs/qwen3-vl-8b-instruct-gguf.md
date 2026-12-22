# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Qwen3-VL-8B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo combina comprension de texto e imagen con 8.190.735.360 parametros, y esta pensado para ejecutarse en hardware de consumo y estaciones de trabajo con GPU de 16 GB o mas, o Apple Silicon.

La relevancia de esta publicacion reside en la calibracion con imatrix y en la disponibilidad de un rango amplio de cuantizaciones, desde IQ1_S (2,12 GB) hasta Q8_0 (8,71 GB), junto con ficheros mmproj separados para la entrada multimodal. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y texto reservado, lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

Se distribuye bajo licencia Apache 2.0 y hereda del modelo base la arquitectura, el contexto y las capacidades de Qwen3-VL-8B-Instruct, del que esta ficha solo dispone de los metadatos y la model card del repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-VL-8B-Instruct; multimodal texto-imagen) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K en configuracion Q8_0 con 16 GB+ de VRAM segun el autor |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj Q8_0 y BF16 para entrada multimodal |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. Se trata de una conversion a GGUF de Qwen/Qwen3-VL-8B-Instruct (revision `0c351dd0`) calibrada con imatrix, orientada a llama.cpp y con soporte multimodal mediante ficheros mmproj independientes (`mmproj-Qwen3-VL-8B-Instruct-Q8_0.gguf` de 0,75 GB o la variante BF16). El pipeline declarado en el Hub es text-generation y el modelo es conversacional (instruct).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de arquitectura especificas en la model card del repositorio cuantizado.

## Capacidades

- Generacion de texto conversacional en formato instruct.
- Procesamiento multimodal de imagen y texto mediante llama-mtmd-cli y los ficheros mmproj.
- Ejecucion local en llama.cpp con cuantizaciones desde 2,12 GB.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada para esta ficha.

## Casos de uso

- Asistente conversacional local en portatil o sobremesa: con Q4_K_M (5,03 GB) o Q5_K_M (5,85 GB) el modelo cabe en GPUs de 8-16 GB y permite mantener conversaciones multi-turno sin depender de la nube.
- Analisis de imagenes en local con llama-mtmd-cli: cargando el mmproj Q8_0 (0,75 GB) junto al GGUF se pueden procesar capturas, documentos escaneados o fotos con un flujo completamente offline.
- Prototipado de aplicaciones multimodales en Apple Silicon: el autor indica compatibilidad con Macs de memoria unificada, lo que facilita desarrollar demos sin GPU dedicada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp y pesos locales, los datos de texto e imagen no salen de la maquina, adecuado para entornos sanitarios, legales o industriales.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 permiten seleccionar el nivel de compresion optimo para un presupuesto de VRAM concreto (por ejemplo, IQ4_XS con 93,26 % de top-1 en WikiText-2 frente a Q8_0 con 97,79 %).
- Integracion en pipelines de generacion de texto por lotes: el formato GGUF es consumible por llama.cpp y servidores compatibles, lo que permite servir el modelo en una estacion de trabajo para tareas de resumen o clasificacion.
- Uso educativo e investigacion: el rango de cuantizaciones y las metricas publicadas permiten estudiar el impacto de la cuantizacion en modelos multimodales de 8B.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y texto reservado):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,12 GB | 1,369242 | 53,71 % | 1,430678 | 50,65 % |
| IQ1_M | 2,26 GB | 0,948729 | 60,43 % | 1,043370 | 58,16 % |
| IQ2_XXS | 2,49 GB | 0,585643 | 68,17 % | 0,603933 | 68,07 % |
| IQ2_XS | 2,70 GB | 0,407573 | 72,98 % | 0,388020 | 74,37 % |
| IQ2_S | 2,86 GB | 0,362653 | 74,39 % | 0,324521 | 76,73 % |
| IQ2_M | 3,05 GB | 0,217264 | 79,99 % | 0,223157 | 80,07 % |
| Q2_K | 3,28 GB | 0,209577 | 80,50 % | 0,212153 | 81,34 % |
| IQ3_XXS | 3,37 GB | 0,132559 | 83,43 % | 0,118765 | 85,55 % |
| IQ3_S | 3,79 GB | 0,073504 | 88,03 % | 0,062823 | 88,99 % |
| IQ3_M | 3,90 GB | 0,074152 | 88,25 % | 0,061420 | 89,11 % |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05 % | 0,059914 | 89,25 % |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26 % | 0,021234 | 93,88 % |
| IQ4_NL | 4,79 GB | 0,021736 | 93,43 % | 0,019781 | 93,96 % |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43 % | 0,019342 | 94,08 % |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75 % | 0,016494 | 94,30 % |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22 % | 0,006901 | 96,22 % |
| Q6_K | 6,73 GB | 0,005222 | 96,25 % | 0,003209 | 97,43 % |
| Q8_0 | 8,71 GB | 0,002069 | 97,79 % | 0,001020 | 98,47 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: desde unos 3 GB en IQ1_S/IQ2 hasta 8,71 GB en Q8_0, mas 0,75 GB para el mmproj Q8_0 si se usa entrada multimodal.
- El autor indica que cabe en GPUs de 16 GB o mas y en Apple Silicon Macs, con hasta 32K de contexto en Q8_0.
- GPUs recomendadas: no se especifican modelos concretos; por tamano de pesos, cualquier GPU con 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100) puede ejecutar Q8_0 con margen para contexto.
- En GPUs de 8 GB caben las cuantizaciones Q3_K_M o Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-VL-8B-Instruct-GGUF:Q4_K_M`) y `llama-mtmd-cli` para multimodal; no se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8.190.735.360 | hasta 32K (Q8_0, 16 GB+) | Apache 2.0 | GGUF | Cuantizaciones imatrix de Qwen3-VL-8B-Instruct |
| Qwen/Qwen3-VL-8B-Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | pesos originales | Modelo base del que deriva esta cuantizacion |
| Otras cuantizaciones GGUF de Qwen3-VL-8B-Instruct | 8.190.735.360 | segun cuantizacion | Apache 2.0 (heredada) | GGUF | No se dispone de datos concretos de otros repositorios en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la busqueda proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M) degradan notablemente la fidelidad: top-1 de 53,71 % y 60,43 % en WikiText-2, con divergencia KL superior a 0,9; no son recomendables para produccion.
- No se dispone de informacion sobre sesgos del modelo base ni sobre tasas de alucinacion.
- Los idiomas soportados no estan documentados en esta ficha; no se puede confirmar cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- El autor reemitió varias cuantizaciones el 2026-12-08 (IQ4_XS, Q2_K, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M y Q6_K); si se descargaron versiones anteriores, pueden diferir de las metricas publicadas.
- El uso multimodal requiere cargar el fichero mmproj adicional, lo que incrementa el consumo de VRAM en 0,75 GB (Q8_0) o mas en BF16.
- El contexto maximo de 32K esta condicionado al hardware indicado (16 GB+ en Q8_0); en configuraciones menores habra que reducirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
