# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Xylolabs/granite-3.0-8b-base-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicadas por Xylolabs para su uso con llama.cpp. Incluye variantes desde Q2_K hasta Q8_0, cubriendo un rango de tamanos de 3,10 GB a 8,68 GB, lo que permite desplegar el modelo en GPUs de consumo y en Apple Silicon con distintos compromisos de precision y memoria.

El modelo subyacente es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,17 mil millones) orientado a generacion de texto, con licencia Apache 2.0. Esta ficha se centra en el artefacto cuantizado publicado por Xylolabs, que anade una tabla de fidelidad frente a la referencia BF16 medida en WikiText-2 y en prosa reservada, con divergencia KL media y acuerdo top-1 por cuantizacion.

La relevancia practica reside en que ofrece cuantizaciones con calibracion imatrix y metricas de degradacion publicadas, algo poco habitual en repositorios GGUF de terceros. La cuantizacion Q4_K_M (4,94 GB) mantiene un 93,75 % de acuerdo top-1 en WikiText-2 y un 92,84 % en datos reservados, mientras que Q8_0 (8,68 GB) alcanza el 98,47 % y el 98,07 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ibm-granite/granite-3.0-8b-base); artefacto en formato GGUF para llama.cpp |
| Parametros totales | 8.170.835.968 (aproximadamente 8,17 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en GPUs de 24 GB o superiores y Apple Silicon) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo base ibm-granite/granite-3.0-8b-base (revision 4fad7f8a), un transformer decoder-only de 8,17 mil millones de parametros. Xylolabs no entrena el modelo: aplica cuantizacion GGUF calibrada con imatrix para llama.cpp, generando variantes desde Q2_K hasta Q8_0. No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica del repositorio es la publicacion de metricas de fidelidad frente a la referencia BF16 en formato GGUF, evaluadas en WikiText-2 y en un conjunto de prosa reservada, mediante divergencia KL media y acuerdo top-1 de token. Esto permite seleccionar la cuantizacion segun el presupuesto de memoria y la tolerancia a la degradacion. La calibracion imatrix se utiliza para reducir el error de cuantizacion en pesos sensibles.

## Capacidades

- Generacion de texto autoregresiva en el modelo base (pipeline text-generation).
- El modelo base es de tipo "base", no instruct: no se documenta un modo de chat ni plantilla de instrucciones en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado en el repositorio).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion en llama.cpp con carga directa desde el Hub mediante llama-cli.

## Casos de uso

- Generacion de texto en local con llama.cpp: el repositorio permite ejecutar el modelo con un solo comando (`llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M`), lo que facilita prototipos y pruebas sin infraestructura GPU dedicada.
- Despliegue en GPUs de consumo: la variante Q4_K_M (4,94 GB) cabe en GPUs de 8-12 GB de VRAM y ofrece un 93,75 % de acuerdo top-1 en WikiText-2, adecuada para estaciones de trabajo con RTX 3060/4060 o superiores.
- Fine-tuning posterior sobre base cuantizada para tareas de dominio: al ser un modelo base, sirve como punto de partida para completar texto o adaptar con LoRA en pipelines de investigacion, aunque para produccion se recomienda partir de los pesos BF16.
- Servicio de completado de texto con contexto largo: la model card indica soporte de hasta 32K de contexto en Q8_0 sobre GPUs de 24 GB o Apple Silicon, util para tareas de resumen o continuacion de documentos extensos.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores medir el impacto de la cuantizacion en tareas propias antes de elegir una variante.
- Ejecucion en Apple Silicon: el formato GGUF y los tamanos desde 3,10 GB (Q2_K) permiten ejecutar el modelo en Macs con memoria unificada, usando llama.cpp con Metal.
- Integracion en pipelines de generacion offline: al no requerir conexion a servicios externos, es apto para entornos con requisitos de privacidad donde el texto no puede salir de la maquina.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cada cuantizacion frente a la referencia BF16 en formato GGUF (divergencia KL media y acuerdo top-1 de token):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28 % | 0,305275 | 73,47 % |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06 % | 0,082745 | 86,28 % |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85 % | 0,027803 | 91,28 % |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07 % | 0,024957 | 91,75 % |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75 % | 0,019896 | 92,84 % |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97 % | 0,007352 | 95,29 % |
| Q6_K | 6,71 GB | 0,002709 | 97,46 % | 0,002960 | 97,02 % |
| Q8_0 | 8,68 GB | 0,000816 | 98,47 % | 0,001057 | 98,07 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad de cuantizacion, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,10 GB (Q2_K), 4,94 GB (Q4_K_M) y 8,68 GB (Q8_0) solo para pesos; hay que anadir la memoria de la cache KV para el contexto elegido, que crece con la longitud de contexto (hasta 32K segun la model card).
- GPUs recomendadas: la model card indica que cabe en GPUs de 24 GB o superiores (por ejemplo RTX 3090, RTX 4090, A5000, A100, H100) usando Q8_0 con contexto de hasta 32K.
- GPUs de consumo: las variantes Q2_K a Q4_K_M caben en GPUs de 8-12 GB (RTX 3060, RTX 4060, RTX 4070) con contextos moderados; Q5_K_M y Q6_K requieren 8-16 GB segun contexto.
- Apple Silicon: la model card confirma ejecucion en Macs con memoria unificada usando Q8_0 hasta 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y cualquier runtime compatible con GGUF; la etiqueta del repositorio incluye endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | 8,17 B | hasta 32K (segun model card) | Apache 2.0 | GGUF (Q2_K a Q8_0) | Cuantizaciones imatrix con metricas KL/top-1 publicadas |
| ibm-granite/granite-3.0-8b-base | 8,17 B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de granite-3.0-8b-base | 8,17 B | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tarea ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no incluye plantilla de chat ni alineacion para seguir instrucciones; usarlo en tareas conversacionales requerira fine-tuning o prompting especifico.
- La cuantizacion introduce degradacion medible: Q2_K pierde hasta un 26,5 % de acuerdo top-1 en datos reservados (73,47 %) frente a la referencia BF16, por lo que no es recomendable para tareas sensibles a la precision.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de sesgos en la informacion disponible.
- Idiomas soportados no informados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento originales de IBM.
- El repositorio ocupa 71,6 GB en total y contiene multiples cuantizaciones; conviene descargar solo la variante necesaria.
- No se proporcionan datos de latencia, throughput ni requisitos de memoria de cache KV para contextos largos.
- La fecha de creacion y actualizacion del repositorio en los metadatos (diciembre de 2026) debe verificarse antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de la organizacion Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
