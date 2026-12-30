# Xylolabs/GLM-5.4-GGUF

## Resumen

GLM-5.4-GGUF es la cuantizacion en formato GGUF para llama.cpp del modelo GLM-5.4 de Z.ai, publicado por Xylolabs el 24 de diciembre de 2026. El modelo original es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, segun el autor, con un rendimiento comparable a modelos de 2-3 billones de parametros. La ficha del repositorio declara 743.377.032.194 parametros segun los metadatos del Hub, aunque la model card lo describe como un modelo MoE de tipo *looped-model*.

El modelo aborda el razonamiento, la generacion de codigo y las tareas agénticas, y se distribuye en cinco cuantizaciones que van desde IQ1_M (183,8 GB) hasta Q4_K_M (427,6 GB), pensadas para su uso en equipos con memoria limitada como un Mac Studio de 256 GB o GPU de 288 GB. La relevancia del lanzamiento reside en que permite ejecutar localmente un modelo de esta escala con llama.cpp, con cuantizaciones de imatrix optimizadas y datos de divergencia KL frente al modelo BF16 original.

La ventana de contexto documentada en la model card llega hasta 256K en la cuantizacion IQ3_S sobre un Mac Studio de 512 GB, y 32K en IQ1_M sobre un Mac Studio de 256 GB. El modelo esta orientado a texto unicamente y su licencia es la GLM-5.4 License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (looped-model) con mezcla de expertos (MoE) segun etiquetas |
| Parametros totales | 743.377.032.194 (metadatos del Hub); el autor no detalla desglose |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K (IQ3_S en 512 GB); 32K en IQ1_M; 64K en IQ2_M |
| Tipos de cuantizacion | Q4_K_M (427,6 GB), IQ3_S (331,1 GB), IQ2_M (268,5 GB), IQ2_S (232,9 GB), IQ1_M (183,8 GB); imatrix; version EXL3 2.25 bpw (212,7 GB) en otro repo |
| Idiomas soportados | en, zh (segun model card y metadatos) |
| Licencia | GLM-5.4 License (license: other, license_name: glm-5.4) |
| Formato de pesos | GGUF (safetensors en el modelo base zai-org/GLM-5.4-BF16) |

## Arquitectura y entrenamiento

GLM-5.4 se presenta como el primer modelo insignia de Z.ai basado en la arquitectura Loop Transformer, una topologia de tipo *looped-model* que segun la documentacion alcanza niveles de inteligencia comparables a modelos de 2-3 billones de parametros con un tamano declarado de 743.377.032.194 parametros en los metadatos del Hub. El autor tambien etiqueta el modelo como MoE. No se detallan en la informacion disponible numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. La model card del modelo base menciona el concepto de "Generalized Coding" y el paso del "Vibe Coding" al "Agentic Engineering" como eje del desarrollo.

La cuantizacion la ha realizado Xylolabs con su metodologia basada en imatrix (tag `imatrix`) y ofrece metricas de divergencia KL y concordancia Top-1 frente al modelo BF16. El repositorio ocupa 1.443,8 GB en total. La implementacion requiere una rama especifica de llama.cpp fijada a un commit concreto (`67ce250e9d576a90185001e307ecc5f0ef1655c0`). El autor indica que las cuantizaciones Q4_K_M y la familia IQ estan calibradas para el modelo y que la exportacion de conversacion emplea plantilla Jinja con `--jinja`, temperatura recomendada 1.0 y top-p 0.95. Existe un modo de razonamiento (etiquetas think) con nivel de esfuerzo `reasoning_effort` configurable, por defecto `high` segun la model card.

## Capacidades

- Generacion de texto conversacional y no conversacional, con plantilla de chat Jinja compatible con llama.cpp.
- Razonamiento en modo *thinking* con nivel de esfuerzo configurable (`reasoning_effort`: por defecto alto, reducible a `low`).
- Generacion de codigo y tareas agénticas, segun la orientacion del modelo base hacia coding agéntico.
- Razonamiento multi-paso y flujos de agente segun el enfoque del modelo base.
- Capacidades multilingues limitadas a ingles y chino (segun model card y metadatos).
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- **Desarrollo asistido por codigo en local**: el modelo puede usarse mediante llama-server como servidor HTTP local para autocompletar y refactorizar codigo, manteniendo la privacidad al ejecutarse en hardware propio y con ventana de hasta 32K o 64K en cuantizaciones reducidas.
- **Agentes de codigo autonomos**: la orientacion del modelo base hacia "coding agéntico" y su modo de razonamiento configurable lo hacen adecuado para pipelines de agentes que iteran sobre repositorios, con la cuantizacion IQ3_S como opcion para contextos de 256K.
- **Analisis de documentos extensos**: con ventana de hasta 256K tokens en IQ3_S, se puede procesar codigo, documentacion tecnica o logs completos en una sola pasada en un Mac Studio de 512 GB.
- **Investigacion reproductible con llama.cpp**: el repositorio documenta metricas de KL y Top-1 frente al modelo BF16, lo que permite comparar calidad de cuantizaciones en entornos con memoria restringida.
- **Despliegue en estaciones con memoria unificada**: los archivos de 183,8 GB a 331,1 GB caben en un Mac Studio de 256 GB o 512 GB, lo que permite sustituir API remotas por inferencia local.
- **Servicio conversacional en ingles y chino**: el soporte de plantilla Jinja, configuracion de temperatura y top-p sugeridos (1.0, 0.95) permite desplegar un servicio de chat con LLM local para usuarios angloparlantes y sinohablantes.
- **Evaluacion de calidad post-cuantizacion**: el changelog documenta correcciones de KL para IQ2_S (de 0.1124 a 0.1049) e IQ1_M (de 0.2450 a 0.2360), util para equipos que validan cuantizaciones frente al BF16 antes de adoptarlas.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL y concordancia Top-1 frente al modelo BF16 (menor KL y mayor Top-1 son mejores). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | KL (replies A) | KL (replies B) | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 427,6 GB | 0,0203 | 0,0191 | 0,0386 | 0,0354 | 96,3% |
| Xylolabs IQ3_S | 331,1 GB | 0,0298 | 0,0274 | 0,0575 | 0,0508 | 95,4% |
| Xylolabs IQ2_M | 268,5 GB | 0,0620 | 0,0545 | 0,1244 | 0,0944 | 93,7% |
| Xylolabs IQ2_S | 232,9 GB | 0,1049 | 0,0893 | 0,2284 | 0,1398 | 91,8% |
| Xylolabs IQ1_M | 183,8 GB | 0,2360 | 0,1989 | 0,5270 | 0,2854 | 87,1% |

El autor indica que el Q4_K_M es 17,2 GB mas pequeno que otra publicacion publica y que su KL es 41-53% menor en los cuatro textos de evaluacion. Existe ademas una version EXL3 2.25 bpw (212,7 GB) en otro repositorio, que segun el autor queda mas cerca del original que IQ2_S en los cinco textos evaluados.

## Requisitos de hardware

- VRAM/memoria estimada: tamano del archivo mas aproximadamente 6 GB adicionales a 32.768 tokens, repartidos entre GPU y RAM. La sugerencia del autor es fijar `-fitt 4096` (el valor por defecto de 1 GB puede agotar memoria en configuraciones multi-GPU).
- Combinaciones recomendadas por el autor:
  - Mac Studio de 256 GB con IQ1_M (183,8 GB) a 32K de contexto.
  - GPU tipo B300 con 288 GB con IQ2_M (268,5 GB) a 64K.
  - Mac Studio de 512 GB con IQ3_S (331,1 GB) a 256K.
- No cabe en GPU de consumo (Las cuantizaciones minimas son de 183,8 GB).
- Opciones de despliegue: exclusivamente llama.cpp en este repositorio, mediante la rama `glm-5.4` de Xylolabs fijada a un commit concreto, con `llama-server`, `--jinja`, `--temp 1.0`, `--top-p 0.95`. Para el modelo base BF16 se mencionan SGLang, vLLM, TokenSpeed y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-GGUF (Xylolabs) | 743.377.032.194 | hasta 256K (segun cuantizacion) | GGUF (llama.cpp) | GLM-5.4 License | Hugging Face, 66.979 descargas |
| GLM-5.4-BF16 (zai-org) | segun modelo base | no disponible en la informacion | safetensors | GLM-5.4 License | Hugging Face |
| GLM-5.4-EXL3-2.25bpw (Xylolabs) | modelo base | no disponible | EXL3 (212,7 GB) | GLM-5.4 License | Hugging Face |
| Otras publicaciones GGUF publicas de GLM-5.4 | no disponible | no disponible | GGUF | GLM-5.4 License | el autor indica que el Q4_K_M propio es 17,2 GB mas pequeno y de menor KL |

No se dispone de datos suficientes para comparar con modelos de otras familias de la misma categoria. El autor afirma que GLM-5.4 alcanza niveles de inteligencia comparables a modelos de 2-3 billones de parametros, pero no aporta comparativas publicas detalladas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos generativos; el autor no aporta evaluaciones especificas.
- Limitaciones de contexto e idioma: solo ingles y chino; la ventana practica depende de la cuantizacion (32K en IQ1_M, 64K en IQ2_M, 256K en IQ3_S).
- Restricciones de licencia: GLM-5.4 License (license: other, license_name: glm-5.4). Las condiciones concretas de uso comercial no estan detalladas en la informacion proporcionada; debe revisarse el archivo LICENSE del repositorio y su NOTICE.
- Caveat de produccion: requiere una rama y un commit especificos de llama.cpp; la cuantizacion Q4_K_M y familia IQ se generaron con metodologia imatrix propia. Los archivos IQ2_S e IQ1_M se reemplazaron el 2026-12-27, por lo que descargas anteriores deben repetirse.
- Configuracion recomendada por el autor: `--fitt 4096`, `-c 32768`, `--jinja`, `--temp 1.0`, `--top-p 0.95`; valores por defecto pueden provocar problemas de memoria en multi-GPU.
- Modo de razonamiento por defecto en esfuerzo alto, lo que incrementa consumo de tokens y latencia; puede reducirse con `reasoning_effort: low`.
- No soporta vision ni audio segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-5.4-gguf/
- llama.cpp (repositorio del autor): https://github.com/XylolabsInc/llama.cpp
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- EXL3 2.25 bpw: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Blog GLM-5.4: https://z.ai/blog/glm-5.4
- Informe tecnico: https://arxiv.org/abs/2602.15763
- API Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang: https://github.com/sgl-project/sglang
- Cookbook SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM: https://github.com/vllm-project/vllm
- Recipes vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Recipes TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Transformers: https://github.com/huggingface/transformers
- Documentacion Transformers GLM Loop: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
