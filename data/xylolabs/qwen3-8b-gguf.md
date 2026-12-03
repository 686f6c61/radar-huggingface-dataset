# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen3-8B, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, publicado por Xylolabs, empaqueta los pesos del modelo base en múltiples niveles de cuantización (desde Q8_0 hasta Q2_K) optimizados para su uso con llama.cpp en CPU, CUDA y Metal. El modelo base Qwen3-8B es un transformer denso de aproximadamente 8.190 millones de parámetros, con licencia Apache 2.0.

La relevancia de este repositorio radica en que ofrece cuantizaciones con métricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia), lo que permite elegir el nivel de compresión adecuado según el hardware disponible. Incluye variantes con imatrix (IQ4_XS-imat) y archivos de matrices de importancia (imatrix) para generar cuantizaciones personalizadas.

El modelo está etiquetado para generación de texto y conversación, con soporte declarado de inglés y coreano. La información disponible no detalla la longitud de contexto nativa del modelo base ni los detalles de entrenamiento; los datos de la model card se centran en el proceso de cuantización y en las recomendaciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona 32K en las recomendaciones de hardware) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat, Q2_K (mas archivos imatrix) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones del modelo base Qwen/Qwen3-8B. La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.190 millones de parámetros. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; esa información correspondería a la documentación oficial de Qwen.

La innovación técnica de este repositorio reside en el proceso de cuantización. Se publican métricas de fidelidad frente a los pesos BF16 de referencia, medidas mediante divergencia KL sobre WikiText-2 y sobre un conjunto held-out, además de un conjunto de chat. También se incluyen dos archivos de matriz de importancia (`Qwen3-8B-2m.imatrix` y `Qwen3-8B-imat.imatrix`, de 10,70 MB cada uno) que permiten generar cuantizaciones IQ personalizadas. La model card especifica que se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y que el uso con plantillas de chat requiere el flag `--jinja`.

## Capacidades

- Generación de texto y conversación multi-turno, según la pipeline declarada (`text-generation`) y la etiqueta `conversational`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia compatibles.
- Ejecución en CPU, CUDA y Metal mediante llama.cpp, con soporte de `llama-cli` y `llama-server`.
- Soporte de plantillas de chat mediante el flag `--jinja` de llama.cpp.
- Idiomas declarados: inglés y coreano.
- No se detallan en la información disponible capacidades específicas de tool calling, razonamiento multi-paso, visión o audio para este repositorio; estas dependerían de las capacidades del modelo base Qwen3-8B, que no se documentan aquí.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con el archivo Q8_0 (8,7 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, según la tabla de la model card, lo que permite ejecutar un asistente conversacional local sin dependencia de la nube.
- Inferencia en CPU para entornos sin GPU: el formato GGUF y llama.cpp permiten ejecutar las cuantizaciones Q4_K_M (5,0 GB) o Q2_K (3,3 GB) en servidores sin acelerador, útil para prototipos y pruebas de integración.
- Servicio de chat mediante `llama-server`: al ser compatible con endpoints, puede levantarse como servidor HTTP con plantilla de chat (`--jinja`) y consumirse desde aplicaciones cliente, integrándose en arquitecturas de microservicios.
- Generación de cuantizaciones a medida: los archivos imatrix incluidos permiten a equipos con requisitos específicos de tamaño o latencia generar sus propias cuantizaciones IQ con llama.cpp, ajustando el equilibrio entre compresión y fidelidad.
- Aplicaciones multilingües inglés-coreano: el etiquetado de idiomas permite usar el modelo en asistentes o herramientas de generación de contenido para esos dos idiomas.
- Evaluación comparativa de cuantizaciones: las tablas de divergencia KL y acuerdo top-1 publicadas permiten a un equipo de MLOps seleccionar el nivel de cuantización que cumple un umbral de calidad definido antes de desplegar en producción.
- Experimentación e investigación en hardware heterogéneo: la model card documenta configuraciones para DGX Spark, Mac Studio con memoria unificada y GPUs Blackwell, lo que facilita reproducir experimentos en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001430 | 98,235% | 0,001289 | 98,431% |
| Q6_K | 6,726 GB | 0,004610 | 96,735% | 0,004184 | 97,343% |
| Q5_K_M | 5,851 GB | 0,014643 | 94,941% | 0,012691 | 95,471% |
| Q4_K_M | 5,028 GB | 0,025368 | 93,402% | 0,023066 | 93,833% |
| IQ4_XS | 4,593 GB | 0,051816 | 90,618% | 0,048253 | 91,157% |
| IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353% | 0,032134 | 92,863% |
| Q2_K | 3,282 GB | 0,232082 | 80,216% | 0,264580 | 79,549% |

En el conjunto de chat, las métricas publicadas son: Q8_0 (KL 0,001321, top-1 98,696%), Q6_K (KL 0,004262, top-1 97,902%), Q4_K_M (KL 0,023227, top-1 95,157%) y Q2_K (KL 0,287853, top-1 84,363%). La model card incluye además comparaciones con cuantizaciones de Unsloth, bartowski y Qwen para los mismos tamaños; por ejemplo, en Q4_K_M este repositorio obtiene KL 0,025368 frente a 0,045635 de llama.cpp y 0,035628 de Qwen, aunque Unsloth logra 0,025701 y bartowski 0,026167.

## Requisitos de hardware

- VRAM estimada: entre 3,3 GB (Q2_K) y 8,7 GB (Q8_0) solo para los pesos; el consumo total depende del contexto y del backend.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB) con Q8_0 y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 32K; una H100 (80 GB) con Q8_0 y 32K; RTX PRO 6000 Blackwell (96 GB) con Q8_0 y 32K.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (5,0 GB) o IQ4_XS (4,6 GB) en GPUs de 8 GB o más; Q8_0 requiere al menos 12 GB aproximadamente solo para pesos.
- Memoria unificada: la model card menciona DGX Spark (128 GB unificada) y Mac Studio M5 Max (128 GB unificada) con Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte de CUDA (`-DGGML_CUDA=ON`) y Metal. No se documentan en la información disponible otros motores como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8.190 M | No disponible (32K en recomendaciones de hardware) | Apache 2.0 | GGUF | Cuantizaciones con métricas KL publicadas |
| Unsloth Qwen3-8B (cuantizaciones) | 8.190 M (base) | No disponible | Apache 2.0 | GGUF | Referencia comparativa en las tablas de KL; mejor KL en Q4_K_M (0,025701) según la model card |
| bartowski Qwen3-8B (cuantizaciones) | 8.190 M (base) | No disponible | Apache 2.0 | GGUF | Referencia comparativa; KL Q4_K_M 0,026167 |
| Qwen Qwen3-8B (cuantizaciones oficiales) | 8.190 M (base) | No disponible | Apache 2.0 | GGUF | Referencia comparativa; KL Q4_K_M 0,035628 |

Las tres alternativas comparadas son cuantizaciones del mismo modelo base, por lo que las diferencias se limitan al proceso de cuantización y a las métricas de fidelidad, no a capacidades del modelo.

## Limitaciones y advertencias

- Este repositorio no es un modelo original: cualquier limitación del modelo base Qwen3-8B se hereda, y la model card no documenta sesgos, tasas de alucinación ni limitaciones idiomáticas específicas.
- Los idiomas declarados son únicamente inglés y coreano; el rendimiento en castellano no está documentado en la información disponible.
- La ventana de contexto nativa no se especifica; las recomendaciones de hardware asumen 32K, pero debe verificarse contra la documentación del modelo base antes de usarlo en producción con contextos largos.
- Las cuantizaciones agresivas degradan la calidad de forma medible: Q2_K cae a un top-1 del 80,216% en WikiText-2 y del 84,363% en el conjunto de chat, frente al 98,235% y 98,696% de Q8_0. Para producción se recomienda Q5_K_M o superior salvo que el tamaño sea crítico.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-8B por si añaden condiciones adicionales.
- Se requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar correctamente los archivos.
- El uso de plantillas de chat depende del flag `--jinja`; sin él, el formato de conversación puede no aplicarse correctamente.
- El repositorio tiene 0 likes y 5.818 descargas en el momento de la consulta; es un artefacto de cuantización de un tercero, no una publicación oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
