# Xylolabs/GLM-5.4-MLX-4bit

## Resumen

GLM-5.4-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo GLM-5.4 de Z.ai (zai-org), pensada para ejecutarse en Mac con Apple Silicon a traves de mlx-vlm. El modelo base es un transformer con arquitectura Loop Transformer (capas repetidas iterativamente) y mezcla de expertos (MoE), con capacidades multimodales de texto e imagen y modo de razonamiento.

Este repositorio, publicado por Xylolabs el 24 de diciembre de 2026, empaqueta los pesos cuantizados del modelo BF16 original (zai-org/GLM-5.4-BF16) en safetensors, con un tamano de 422,2 GB. El autor reporta una divergencia KL entre el 58 % y el 69 % inferior frente a otra cuantizacion MLX 4-bit de la comunidad (nativ-community/GLM-5.4-4bit) sobre cuatro textos de evaluacion, y un top-1 de coincidencia del 96,3 % frente al modelo BF16.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un modelo de la categoria de GLM-5.4, que Z.ai describe como comparable a modelos de 2T-3T de parametros, sin depender de la API en la nube. La cuantizacion tiene un coste de fidelidad medido y documentado (KL de 0,0222-0,0460 segun el conjunto), lo que facilita decidir si es aceptable para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Loop y mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el repo es una unica cuantizacion |
| Idiomas soportados | Ingles y chino (etiquetados en la model card y en los metadatos) |
| Licencia | GLM-5.4 License (categoria "other"); el codigo modelo `glm_loop.py` procede de nativ-community/GLM-5.4-4bit y tiene licencia MIT |
| Formato de pesos | safetensors (MLX), tamano del repo 422,2 GB |
| Modelo base | zai-org/GLM-5.4-BF16 (relacion: cuantizado) |
| Libreria | mlx (mlx-vlm) |
| Pipeline | image-text-to-text |
| Descargas / likes | 334 descargas, 0 likes (a 26 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 emplea la Loop Transformer, una arquitectura en la que las capas se ejecutan de forma iterativa o repetida, y mezcla de expertos (MoE), segun las etiquetas y la model card del autor (tags `looped-model` y `moe`). Z.ai la presenta como su primera arquitectura Loop Transformer insignia, orientada a "Generalized Coding", donde el codigo actua como base para resolver tareas mas amplias. El modelo procesa entrada de texto e imagen (pipeline `image-text-to-text`) y dispone de modo de razonamiento, con soporte para etiquetas think, y de un parametro ajustable `reasoning_effort` (por ejemplo, `low`) para reducir la longitud del razonamiento.

Los detalles de entrenamiento -numero de tokens, composicion del dataset, fases de RLHF/DPO, y cualquier innovacion como decodificacion especulativa- no estan disponibles en la informacion proporcionada. Si consta un informe tecnico de GLM-5 (arXiv:2602.15763) y el blog de GLM-5.4, que son las referencias para consultarlo. La cuantizacion de Xylolabs se limita a convertir el modelo BF16 en pesos de 4 bits para MLX, por lo que no anade entrenamiento nuevo; en su model card se documenta que la capa MTP (Multi-Token Prediction) se omite del repositorio. El codigo de ejecucion (`glm_loop.py`) proviene de otra cuantizacion de la comunidad y se distribuye bajo licencia MIT, con un fichero NOTICE que aclara la procedencia.

## Capacidades

- Generacion de texto, razonamiento y codigo, con enfasis en "Generalized Coding" (codigo aplicado a tareas generales).
- Procesamiento multimodal: entrada conjunta de texto e imagen (image-text-to-text).
- Modo de razonamiento activable y regulable mediante `reasoning_effort`; la model card documenta el comportamiento con y sin etiquetas think.
- Capacidades conversacionales multi-turno.
- Multilingue limitado a ingles y chino.
- Servidor local compatible con OpenAI a traves de `mlx_vlm.server`, apto para integracion con agentes de codigo.
- Capacidad de ser invocado desde un agente de codificacion mediante un prompt que apunta a la model card.
- No consta: tool calling, function calling, busqueda web, audio, o soporte de agentes multi-paso de forma explicita en la informacion disponible.

## Casos de uso

- Asistente de codigo local en un Mac de gama alta: con 422,2 GB de pesos residentes en memoria unificada, el modelo puede atender peticiones de generacion y revision de codigo sin salida a la nube, algo relevante para entornos con restricciones de confidencialidad. Encaja en equipos Apple con 512 GB o mas de memoria unificada.
- Generacion de codigo con razonamiento controlado: el parametro `reasoning_effort` permite reducir el presupuesto de razonamiento en tareas sencillas y aumentarlo en tareas complejas, lo que ayuda a equilibrar latencia y calidad en un pipeline de generacion.
- Analisis de imagenes con texto, como extraccion de datos de capturas, diagramas o documentacion escaneada: el pipeline `image-text-to-text` permite pasar imagenes junto a una instruccion en lenguaje natural y obtener una respuesta textual estructurada.
- Atencion en chino e ingles: para equipos que trabajan con contenido en chino e ingles, el modelo cubre ambos idiomas sin necesidad de un modelo adicional.
- Integracion con agentes de programacion: el servidor `mlx_vlm.server` expone un endpoint local que los agentes pueden usar como backend, tal como plantea la propia tarjeta mediante el prompt de "Quickstart with agents".
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL divergencia frente al modelo BF16 (0,0222 en respuestas A, 0,0460 en WikiText-2, 0,0387 en held-out), lo que permite a un equipo medir el coste de fidelidad de la cuantizacion 4-bit antes de decidir su uso en produccion.
- Reproduccion de experimentos de investigacion: para investigadores que quieran probar la arquitectura Loop Transformer en local sin acceso a la API, esta es una de las pocas vias disponibles de ejecucion local de GLM-5.4 documentadas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). Si publica una comparativa de fidelidad de cuantizacion frente al modelo BF16 base, que se reproduce a continuacion:

| Cuantizacion | Tamano | KL, respuestas A | KL, respuestas B | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 422,2 GB | 0,0222 | 0,0214 | 0,0460 | 0,0387 | 96,3 % |
| nativ-community MLX 4-bit | 422,4 GB | 0,0706 | 0,0607 | 0,1205 | 0,0920 | 93,1 % |

La divergencia KL es menor cuanto mas baja, y el top-1 mide la frecuencia con la que ambos modelos eligen el mismo token en las respuestas A. La tarjeta afirma que la cuantizacion de Xylolabs tiene entre un 58 % y un 69 % menos de divergencia KL que la de nativ-community en los cuatro textos, y un 39 % menos sin modo de razonamiento. Los textos y la metodologia se detallan en el fichero BENCHMARKS.md del repositorio. No hay datos de rendimiento comparativos frente a modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card indica 422,2 GB mas contexto. En un Mac de 512 GB hay que elevar el limite de memoria cableada, por ejemplo con `sudo sysctl iogpu.wired_limit_mb=460000`.
- GPU: no se especifican GPU compatibles; el repositorio esta orientado a MLX, es decir, Apple Silicon.
- En GPU de consumo: no consta compatibilidad; 422,2 GB de pesos no caben en ninguna GPU de consumo actual, y tampoco en A100 (80 GB) o H100 (80 GB) sin tecnicas de descarga a memoria del sistema.
- Despliegue: `mlx-vlm 0.8.6` con `mlx 0.33.0`, mediante `python -m mlx_vlm.server --model Xylolabs/GLM-5.4-MLX-4bit --trust-remote-code --port 8080`. Es obligatorio `--trust-remote-code` para cargar `glm_loop.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Limitacion practica del modelo base: Z.ai documenta que GLM-5.4 se sirve con SGLang, vLLM, TokenSpeed y Transformers, pero esta cuantizacion concreta es solo para MLX.

## Comparativa con modelos similares

La unica alternativa documentada con datos comparables es otra cuantizacion MLX 4-bit del mismo modelo base:

| Modelo | Parametros | Contexto | Fidelidad KL (respres A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-5.4-MLX-4bit | no disponible (422,2 GB en 4 bits) | no disponible | 0,0222 | GLM-5.4 + MIT para `glm_loop.py` | Hugging Face, MLX |
| nativ-community/GLM-5.4-4bit | no disponible (422,4 GB en 4 bits) | no disponible | 0,0706 | no disponible | Hugging Face, MLX |
| zai-org/GLM-5.4-BF16 (referencia BF16) | no disponible | no disponible | 0 (referencia) | GLM-5.4 | Hugging Face, SGLang, vLLM, TokenSpeed, Transformers |

No se han encontrado en la informacion disponible modelos de la misma categoria (Loop Transformer MoE multimodal de este tamano) para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo base solo declara soporte para ingles y chino, por lo que el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; en una cuantizacion 4-bit el error acumulado es medible (KL de hasta 0,0460 en WikiText-2 y top-1 del 96,3 %), lo que implica discrepancias token a token frente al modelo BF16.
- Licencia: GLM-5.4 License (categoria "other") con condiciones que no se detallan en la informacion disponible; conviene revisar el fichero LICENSE antes de cualquier uso comercial. El codigo `glm_loop.py` tiene licencia MIT, pero los pesos mantienen la licencia del modelo original.
- Requisito de hardware muy alto: 422,2 GB de memoria mas contexto, lo que restringe su uso a equipos Apple Silicon con al menos 512 GB de memoria unificada. No es ejecutable en GPU de consumo.
- `--trust-remote-code` obligatorio: la ejecucion implica cargar codigo Python de terceros (el `glm_loop.py` de la comunidad), lo que supone un riesgo de seguridad que debe evaluarse.
- Capa MTP omitida: el repositorio no incluye la capa de Multi-Token Prediction, por lo que no se puede usar decodificacion especulativa basada en MTP con esta cuantizacion.
- Contexto y parametros no disponibles: no se han publicado en la informacion proporcionada los parametros totales, activos ni la longitud de contexto, datos necesarios para planificar memoria y latencia en produccion.
- Procedencia comunitaria: la cuantizacion la publica Xylolabs, no Z.ai; no existe una validacion oficial del fabricante del modelo base sobre esta version de 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Cuantizacion de la comunidad comparada: https://huggingface.co/nativ-community/GLM-5.4-4bit
- Informe tecnico GLM-5: https://arxiv.org/abs/2602.15763
- Blog GLM-5.4 de Z.ai: https://z.ai/blog/glm-5.4
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- LoRA/servidor mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Documentacion de MLX para modelos grandes: https://github.com/ml-explore/mlx-lm#large-models
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- SGLang: https://github.com/sgl-project/sglang y cookbook https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM: https://github.com/vllm-project/vllm y recetas https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://github.com/lightseekorg/tokenspeed y recetas https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Transformers (documentacion glm_loop): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Repositorio GLM-5 de Z.ai: https://github.com/zai-org/GLM-5
