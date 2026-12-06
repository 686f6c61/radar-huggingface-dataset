# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantizacion en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es el gpt-oss-20b de OpenAI, un transformer de tipo Mezcla de Expertos (MoE) con aproximadamente 20.900 millones de parametros totales. Esta publicacion no aporta pesos nuevos: su valor esta en los ficheros GGUF optimizados y en la documentacion de divergencia (KL y top-1) frente a los pesos originales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~21.000 millones de parametros en hardware de consumo, gracias a que los expertos MoE conservan sus pesos MXFP4 originales mientras que atencion, embeddings y LM head se almacenan en BF16 o Q8_0. El repositorio incluye dos variantes (BF16 de 13,79 GB y MXFP4 de 12,11 GB) mas una importance matrix para cuantizacion.

El modelo esta pensado para generacion de texto conversacional y tareas de razonamiento, con licencia Apache 2.0. La model card no detalla la composicion del dataset de entrenamiento ni las capacidades exactas del modelo base; esta ficha se limita a lo documentado por el autor de la cuantizacion y por los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mezcla de Expertos (MoE), segun modelo base openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | BF16 (13,79 GB) y MXFP4 (12,11 GB); expertos MoE en MXFP4 original, atencion/embedding/LM head en BF16 o Q8_0, normas/sesgos/router en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de Mezcla de Expertos. En esta publicacion GGUF, los expertos MoE conservan los pesos MXFP4 originales del modelo de OpenAI; las tensiones de atencion, embedding y LM head se almacenan en BF16 en el fichero BF16 y en Q8_0 en el fichero MXFP4, mientras que las normas, sesgos y el router permanecen en F32. Esta mezcla de precisiones busca preservar la calidad del router y de las capas sensibles mientras reduce el tamano total.

La cuantizacion se ha realizado con tecnicas descritas por el autor: Full-Hessian Block-OBS e Intra-Block GPTQ, aplicadas sobre una importance matrix (`gpt-oss-20b.imatrix`, 56,18 MB) generada para los niveles cuantizados. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints (`endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.
- Ejecucion en llama.cpp con soporte de plantillas Jinja (`--jinja`), necesaria para el formato de chat del modelo.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: el fichero MXFP4 (12,11 GB) permite ejecutar un modelo de ~21.000 millones de parametros en una GPU de consumo con 16 GB o mas de VRAM mediante llama.cpp, sin necesidad de servidores dedicados.
- Despliegue en CPU: al ser GGUF, el modelo puede ejecutarse en CPU con llama.cpp cuando no hay GPU disponible, a costa de mayor latencia; util para prototipos y entornos sin acelerador.
- Servidor de chat autoalojado: con `llama-server -m gpt-oss-20b-MXFP4.gguf --jinja -ngl 99 -c 32768` se levanta un endpoint compatible con plantillas de chat para aplicaciones conversacionales internas.
- Evaluacion comparativa de cuantizaciones: la model card incluye metricas de KL y top-1 frente a los pesos originales, lo que permite elegir entre BF16 y MXFP4 segun el equilibrio calidad/tamano requerido.
- Integracion en pipelines con llama.cpp: al ser un GGUF estandar, encaja en flujos existentes de generacion de texto, resumen o clasificacion que ya usen la libreria.
- Experimentacion en entornos Apple Silicon: el soporte de Metal en llama.cpp permite ejecutar el modelo en equipos Mac con memoria unificada suficiente para los 12-14 GB del fichero.

## Benchmarks y rendimiento

La model card solo publica metricas de divergencia de la cuantizacion frente a los pesos originales (referencia: expertos MXFP4 y resto BF16 sobre WikiText-2, chat y texto reservado, con 40/20/20 fragmentos de 512 tokens). No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 13,79 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Xylolabs MXFP4 | 12,11 GB | 0,064593 | 84,72% | 0,084704 | 84,99% | 0,063324 | 87,78% |

La actualizacion del 6 de diciembre de 2026 indica una KL media de 0,07087 para el fichero MXFP4. El autor referencia un `BENCHMARKS.md` con la comparacion completa frente a otras cuantizaciones, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12,1 GB para el fichero MXFP4 y 13,8 GB para el BF16, mas overhead de contexto KV segun la ventana usada.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM para el fichero MXFP4 (por ejemplo RTX 4080/4090, A100, H100); el BF16 requiere algo mas de margen.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM usando el fichero MXFP4; en GPUs de 12 GB no cabe completo y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (version `caea914e9d05153aa32b96a846dca543e7cb16be` o superior), con `llama-server`; soporte de CUDA, Metal y CPU. Otros runners compatibles con GGUF no se detallan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | ~20,9 mil millones | no disponible | GGUF (BF16, MXFP4) | Apache 2.0 | Cuantizacion del gpt-oss-20b con metricas KL publicadas |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible | safetensors | Apache 2.0 | Modelo base original; referencia de calidad |
| Otras cuantizaciones GGUF del gpt-oss-20b (SandLogicTechnologies, Unsloth, bartowski, lmstudio-community) | ~20,9 mil millones | no disponible | GGUF | Apache 2.0 | Citadas en la model card como alternativas comparadas en BENCHMARKS.md |

No se dispone de datos de rendimiento de benchmarks de tareas (MMLU, HumanEval) para establecer una comparativa de calidad frente a modelos de distinto tamano.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce divergencia respecto a los pesos originales: el fichero MXFP4 presenta KL de 0,0646 en WikiText-2 y top-1 del 84,72%, por lo que no es identico al modelo base.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la ficha de openai/gpt-oss-20b.
- El campo de idiomas no esta disponible, por lo que no se puede garantizar cobertura multilingue.
- La longitud de contexto no se declara en la model card; el ejemplo usa 32.768 tokens, pero no se confirma como maximo soportado.
- Requiere una version concreta o superior de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be`); versiones anteriores pueden no cargar correctamente el modelo o las plantillas Jinja.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros `USAGE_POLICY` y `NOTICE` incluidos en el repositorio por posibles condiciones adicionales.
- El repositorio tiene 38,1 GB, aunque los ficheros individuales son de 12-14 GB; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: BENCHMARKS.md (referenciado en la model card, no enlazado directamente)
- llama.cpp: https://github.com/ggml-org/llama.cpp
