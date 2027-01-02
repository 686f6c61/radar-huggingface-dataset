# Xylolabs/GLM-5.4-GGUF

## Resumen
GLM-5.4-GGUF es la distribucion cuantizada en formato GGUF del modelo zai-org/GLM-5.4-BF16, publicada por Xylolabs para su uso con llama.cpp y motores compatibles. Se trata de un modelo de lenguaje de gran escala construido sobre la arquitectura Loop Transformer, con 743.377.032.194 parametros totales segun los metadatos del Hub, y esta disenado para tareas de generacion de texto, razonamiento y programacion, incluyendo un modo de pensamiento configurable mediante las etiquetas think y `reasoning_effort`.

El repo ofrece cuatro variantes cuantizadas (IQ1_M, IQ2_M, IQ3_S y Q4_K_M) con tamanos de archivo que van de 183,8 GB a 427,6 GB, lo que permite ejecutar el modelo en estaciones de trabajo de gama alta con 256-512 GB de memoria unificada o en GPUs de centro de datos como B300. La licencia GLM-5.4 es de tipo "other" con terminos propios, identica a la del modelo original. Con 80.492 descargas registradas, es una de las opciones practicas para desplegar GLM-5.4 fuera de la API de Z.ai.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (looped-model), MoE |
| Parametros totales | 743.377.032.194 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K-256K segun configuracion y memoria (ejemplos: 32K en 256 GB Mac Studio con IQ1_M, 256K en 512 GB con IQ3_S) |
| Tipos de cuantizacion | IQ1_M, IQ2_M, IQ3_S, Q4_K_M (imatrix) |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4 (other, con licencia y NOTICE propios) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
GLM-5.4 se presenta como el primer modelo insignia de zai-org sobre la arquitectura Loop Transformer, una variante de transformer con bucles de iteracion recurrentes que, segun el autor, alcanza niveles de inteligencia comparables a modelos de 2T-3T parametros con 743B parametros. Los tags del repo indican que es un modelo MoE ("moe") combinado con el esquema de bucles ("looped-model").

La cuantizacion la realiza Xylolabs mediante imatrix, con mapas de divergencia KL frente al modelo BF16 original para cada nivel de compresion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion solo aparece, si acaso, en el informe tecnico de GLM-5 referenciado (arXiv:2602.15763). El modelo base soporta un modo de razonamiento con esfuerzo ajustable (`reasoning_effort`: high por defecto, low opcional).

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think, esfuerzo alto o bajo).
- Especializacion en "Generalized Coding": programacion y resolucion de tareas generales usando codigo como base.
- Razonamiento multi-paso y comportamiento agentico (el autor promociona "Agentic Engineering").
- Capacidades multilingues limitadas a ingles y chino (en, zh) segun los metadatos.
- Soporte de plantilla de chat con Jinja (`--jinja`) en llama.cpp.
- Inferencia solo texto: los pesos GGUF publicados son text-only, sin vision ni audio.

## Casos de uso
- Asistente de programacion local: el modelo puede ejecutarse con llama-server y plantilla Jinja, integrarse en un IDE o agente de codigo y mantener 32K-64K de contexto para proyectos completos.
- Revision de codigo en pipelines de CI: con el modo de razonamiento y 256K de contexto en configuraciones grandes (IQ3_S en 512 GB), se pueden analizar repositorios completos y emitir diagnosticos.
- Procesamiento de documentos en chino e ingles: su soporte bilingue en/zh lo hace adecuado para empresas con contenido mixto.
- Analisis de datos exploratorio mediante generacion de codigo: el modelo traduce preguntas en scripts y analisis reproducibles.
- Generacion de documentacion tecnica y resumenes largos: con contexto extendido y baja cuantizacion (Q4_K_M, top-1 96,3% frente a BF16), se mantiene calidad cercana al modelo original.
- Investigacion sobre arquitecturas looped/MoE: el repo proporciona puntos de comparacion KL frente a BF16, util para estudiar degradacion por cuantizacion.

## Benchmarks y rendimiento
La unica metrica publicada en la model card es la divergencia KL y el acuerdo top-1 frente al modelo BF16, no benchmarks clasicos como MMLU o HumanEval.

| Cuantizacion | Tamano | KL replies A | KL replies B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 427,6 GB | 0,0203 | 0,0191 | 0,0386 | 0,0354 | 96,3% |
| IQ3_S | 331,1 GB | 0,0298 | 0,0274 | 0,0575 | 0,0508 | 95,4% |
| IQ2_M | 268,5 GB | 0,0620 | 0,0545 | 0,1244 | 0,0944 | 93,7% |
| IQ1_M | 183,8 GB | 0,2360 | 0,1989 | 0,5270 | 0,2854 | 87,1% |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria RAM: el tamano del archivo mas unos 6 GB adicionales a 32.768 tokens (cache KV y buffers), segun la model card.
- Configuraciones de referencia documentadas: 256 GB Mac Studio con IQ1_M (32K de contexto), 288 GB en B300 con IQ2_M (64K), 512 GB Mac Studio con IQ3_S (256K).
- Q4_K_M (427,6 GB) no tiene una configuracion de hardware documentada en la model card; por tamano exige sistemas multi-GPU o estaciones con al menos ~430 GB de memoria.
- No cabe en GPUs consumer convencionales (RTX 4090, 24 GB) ni en un unico A100/H100 de 80 GB; requiere sistemas multi-GPU grandes o memoria unificada de Mac Studio de gama alta.
- Opciones de despliegue: llama.cpp (rama `glm-5.4` de XylolabsInc, commit `67ce250e9d576a90185001e307ecc5f0ef1655c0`), llama-server con `--jinja`; el modelo base admite tambien SGLang, vLLM, TokenSpeed y Transformers.
- Ajuste recomendado: `--fitt 4096` (el valor por defecto de 1 GB puede agotar la memoria en configuraciones multi-GPU).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-GGUF (Xylolabs) | 743B (metadatos) | hasta 256K segun memoria | glm-5.4 (other) | GGUF para llama.cpp |
| zai-org/GLM-5.4-BF16 | 743B (mismo modelo base) | hasta 256K | glm-5.4 (other) | BF16, Transformers/SGLang/vLLM |
| Modelos de 2T-3T | no aplica comparativa directa | no disponible | no disponible | no disponible |

No hay otros modelos estrictamente comparables documentados en la informacion disponible; la comparativa natural es con el propio BF16 original, del que este repo es una cuantizacion.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; todo modelo de lenguaje puede reflejar sesgos de sus datos de entrenamiento, pero la model card no ofrece analisis.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo tiene un modo de razonamiento que puede mitigar pero no eliminar errores.
- Limitaciones de idioma: los metadatos indican solo ingles y chino; su rendimiento en castellano no esta evaluado en la informacion disponible.
- Licencia: es "other" (GLM-5.4), con terminos propios y un archivo NOTICE; hay que revisar limitaciones y condiciones comerciales en el archivo LICENSE antes de producir.
- Cuantizacion agresiva: IQ1_M (183,8 GB) tiene un KL de 0,236 y solo 87,1% de top-1 frente a BF16, lo que supone una degradacion notable; usar solo en configuraciones con enorme restriccion de memoria.
- Requiere una rama especifica de llama.cpp (commit fijado); el servidor estandar no necesariamente carga el modelo.
- IQ1_M fue reemplazado el 2026-12-27 (KL de 0,2450 a 0,2360); si el archivo se descargo antes, conviene volver a bajarlo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/glm-5.4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Rama GLM-5.4 de llama.cpp: https://github.com/XylolabsInc/llama.cpp.git
- Blog GLM-5.4: https://z.ai/blog/glm-5.4
- Informe tecnico: https://arxiv.org/abs/2602.15763
- API Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang cookbook: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM recipes: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed recipes: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentacion de Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/BENCHMARKS.md
