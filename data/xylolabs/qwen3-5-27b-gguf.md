# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Xylolabs/Qwen3.5-27B-GGUF es una escalera de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un transformer denso de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) desarrollado por el equipo Qwen de Alibaba, mientras que este repositorio contiene unicamente los pesos cuantizados calibrados con imatrix, desde Q2_K hasta Q8_0, con licencia Apache 2.0.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 27B en hardware de consumo: la cuantizacion Q4_K_M ocupa 16,81 GB y cabe en una RTX 4090 o RTX 3090 de 24 GB con una ventana de contexto de 32K, mientras que Q8_0 (29,05 GB) requiere GPUs profesionales como la RTX 6000 Ada, H100 o RTX PRO 6000.

El repositorio incluye evaluaciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada, lo que permite al desarrollador elegir el nivel de cuantizacion en funcion del compromiso entre tamano, latencia y fidelidad de la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-27B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (contexto del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer denso de 27,3 mil millones de parametros. La model card de este repositorio no detalla la arquitectura interna del modelo original (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que esos datos se consideran no disponibles en la informacion proporcionada. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica de este repositorio es el proceso de cuantizacion: Xylolabs aplica calibracion con matrices de importancia (imatrix) para generar la escalera de cuantizaciones, y publica una evaluacion de fidelidad frente a la referencia BF16 en GGUF. Las metricas de divergencia KL y acuerdo top-1 permiten cuantificar la perdida de calidad en cada nivel: Q4_K_M alcanza un 95,04% de acuerdo top-1 en WikiText-2 con una KL de 0,017850, mientras que Q8_0 llega al 98,75% con KL de 0,003554. El commit del modelo base referenciado es `81a287ca`.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline declarado (text-generation) y la etiqueta "conversational".
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Ejecucion en llama.cpp mediante `llama-cli`, con soporte de carga directa desde Hugging Face.
- Capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling o modo thinking del modelo base: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con Q4_K_M (16,81 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite prototipar asistentes conversacionales sin depender de la nube.
- Servicio de generacion de texto en produccion sobre llama.cpp: la escalera de cuantizaciones permite elegir el punto de equilibrio entre calidad y memoria; Q5_K_M (19,54 GB, 96,80% top-1 en WikiText-2) es adecuado cuando se dispone de 24 GB y se prioriza fidelidad.
- Evaluacion y benchmarking de cuantizaciones: las tablas de KL y top-1 publicadas sirven como referencia para equipos que investigan el impacto de la cuantizacion en la calidad de la generacion, comparando Q4_K_S frente a IQ4_XS con tamanos casi identicos (15,83 GB frente a 15,31 GB).
- Inferencia en servidores con GPU profesional: Q8_0 (29,05 GB) en una RTX 6000 Ada, H100 o RTX PRO 6000 ofrece la maxima fidelidad de la escalera (98,75% top-1 en WikiText-2) para tareas que requieren maxima cercania al modelo BF16.
- Despliegue en hardware Apple Silicon: la tabla del autor indica que un Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto, lo que habilita flujos de trabajo locales en equipos de desarrollo sin GPU dedicada.
- Entornos con restricciones de memoria: Q2_K (10,86 GB) permite ejecutar el modelo en GPUs de 12-16 GB, aceptando una caida de fidelidad (85,48% top-1 en WikiText-2) para tareas de generacion menos exigentes.
- Integracion en pipelines de CI o herramientas de desarrollo: al ser GGUF y funcionar con llama.cpp, puede incorporarse en scripts y automatizaciones que necesiten generacion de texto sin infraestructura de servido compleja.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16 en GGUF, sobre WikiText-2 y prosa reservada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,124308 | 85,48% | 0,169930 | 83,71% |
| Q3_K_M | 13,50 GB | 0,047392 | 91,00% | 0,055978 | 91,19% |
| IQ4_XS | 15,31 GB | 0,019789 | 94,69% | 0,018885 | 94,09% |
| Q4_K_S | 15,83 GB | 0,021465 | 94,59% | 0,018919 | 94,69% |
| Q4_K_M | 16,81 GB | 0,017850 | 95,04% | 0,015805 | 95,08% |
| Q5_K_M | 19,54 GB | 0,009929 | 96,80% | 0,006036 | 96,73% |
| Q6_K | 22,43 GB | 0,004910 | 97,97% | 0,001987 | 98,05% |
| Q8_0 | 29,05 GB | 0,003554 | 98,75% | 0,000684 | 98,89% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,86 GB (Q2_K) y 29,05 GB (Q8_0), segun la tabla de ficheros del autor; el contexto adicional consume memoria extra no cuantificada en la model card.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K; RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) con Q8_0.
- Caben en GPU de consumo: si, Q4_K_M en RTX 4090/3090 y Q6_K en RTX 5090; Q2_K y Q3_K_M podrian caber en GPUs de 12-16 GB, aunque el autor no lo confirma explicitamente.
- Apple Silicon: Mac Studio M5 Max con 128 GB ejecutando Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M`); otros motores compatibles con GGUF no se mencionan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card no incluye comparaciones con otros modelos. Como referencia de categoria, se compara con el modelo base sin cuantizar y con alternativas densas de tamano similar, usando solo datos disponibles.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-GGUF | 27,3B | 32K (segun tabla de hardware) | GGUF (Q2_K a Q8_0) | Apache 2.0 | Cuantizaciones calibradas con imatrix y evaluacion KL/top-1 publicada |
| Qwen/Qwen3.5-27B | 27,3B | No disponible | BF16 (safetensors) | Apache 2.0 | Modelo base de referencia; requiere mucha mas memoria |
| Otras alternativas de ~27B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: Q2_K baja al 85,48% de acuerdo top-1 en WikiText-2 y Q3_K_M al 91,00%, lo que puede degradar tareas sensibles a la precision.
- Las metricas KL y top-1 se midieron sobre WikiText-2 y prosa reservada; no cubren codigo, matematicas ni razonamiento, por lo que su extrapolacion a esas tareas es incierta.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base en la documentacion proporcionada.
- El contexto de 32K aparece en la tabla de hardware del autor; no se confirma en la model card la longitud de contexto nativa del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-27B antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica de estas cuantizaciones.
- El rendimiento real (latencia, throughput) dependera del hardware y de la configuracion de llama.cpp; no hay cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del toolkit de cuantizacion de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
