# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-base-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo original es un transformer decoder-only de aproximadamente 8.000 millones de parametros, mientras que esta version comprimida reduce el peso total del repositorio a 6,0 GB (5,99 GB segun la comparativa de precision del autor), lo que permite ejecutarlo en equipos Mac con 16 GB de memoria unificada.

La relevancia de esta publicacion radica en que pone a disposicion de desarrolladores en macOS una alternativa local de un modelo base de IBM bajo licencia Apache 2.0, con una cuantizacion mixta que combina capas de 4, 6 y 8 bits. El autor reporta metricas de divergencia KL media de 0,024944 y una concordancia top-1 del 92,05 % frente a la referencia en BF16 sobre WikiText-2, lo que permite evaluar de forma cuantitativa el coste de precision de la cuantizacion.

Al tratarse de un modelo base (sin ajuste instruccional), no dispone de modo conversacional nativo ni de plantilla de chat: esta pensado para generacion y adaptacion mediante fine-tuning. La ventana de contexto indicada en la documentacion del autor es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de IBM Granite 3.0) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo indica 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit mixta (4-bit/6-bit/8-bit, affine, group size 64, normas, escalas y sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una cuantizacion post-entrenamiento del checkpoint ibm-granite/granite-3.0-8b-base (revision 4fad7f8a). La cuantizacion emplea un esquema mixto con pesos de 4, 6 y 8 bits y cuantizacion afin de group size 64, manteniendo normas, escalas y sesgos en BF16, y aplicando una tecnica de cuantizacion con optimizacion del error (etiquetada como OBS por el autor). El resultado se publica con un checkpoint hermano de 8 bits para comparar el compromiso entre tamano y fidelidad numerica.

Del modelo base original (arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO) no se incluye informacion técnica en la model card de esta cuantizacion, por lo que no se dispone de esos datos. El autor acompaña los pesos con metricas de fidelidad frente a la referencia en BF16 sobre WikiText-2 y un conjunto de prosa reservada, cuantificadas como divergencia KL media y acuerdo top-1 por token.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas soportados por el modelo base (los idiomas concretos no estan documentados en esta ficha).
- Modelo base sin ajuste instruccional: responde a continuacion de texto, no a instrucciones conversacionales.
- Admite adaptacion mediante fine-tuning, pues los pesos son una cuantizacion fiel del checkpoint original.
- Ejecucion local en Apple Silicon a traves de MLX y mlx-lm.
- Inferencia con ventana de 32K tokens segun la tabla de hardware proporcionada.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto local en macOS: el modelo se invoca con `mlx_lm.generate` y puede usarse como base para completado de texto y experimentacion en portatiles Apple Silicon con 16 GB de memoria unificada.
- Prototipado de aplicaciones NLP en equipos sin GPU dedicada: permite probar pipelines de generacion completos en un MacBook Air o Mac mini antes de llevarlos a un clúster.
- Fine-tuning experimental: al ser un modelo base cuantizado a partir del checkpoint original de IBM, sirve para validar flujos de adaptacion en local bajo licencia Apache 2.0, aunque para entrenamiento en precision completa convendria partir del modelo original.
- Evaluacion del impacto de cuantizacion: con metricas KL y acuerdo top-1 publicadas frente a BF16, permite a investigadores medir la degradacion introducida por la cuantizacion mixta frente a la version de 8 bits del mismo autor.
- Procesamiento de documentos largos offline: los 32K tokens de contexto permiten tareas de resumen, extraccion o clasificacion sobre entradas extensas sin conexion a servicios externos.
- Generacion de texto sintetico para conjuntos de datos internos: el modelo base puede producir texto de dominio especifico para arrancar iteraciones de ajuste antes de invertir en infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, g=64) | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,000808832 | 98,28 % | 0,000947684 | 98,11 % |

## Requisitos de hardware

- Memoria unificada estimada: la tabla del autor indica que el modelo cabe en Mac con 16 GB (MacBook Air, Mac mini) con contexto de 32K, y es compatible con configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- Peso del modelo cuantizado: 5,99 GB en disco; el repositorio completo ocupa 6,0 GB.
- GPUs recomendadas: hardware Apple Silicon con memoria unificada, ya que los pesos estan en formato MLX orientado a Metal. No se documenta compatibilidad con GPU NVIDIA en esta model card.
- Cabe en GPU de consumo: si, en Apple Silicon de gama consumo con al menos 16 GB de memoria unificada (MacBook Air/Mac mini). No hay datos para RTX 4090 u otras GPU de consumo convencionales.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con guia de ejecucion del Model Zoo de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Metricas de fidelidad | Licencia | Formato |
|---|---:|---:|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 5,99 GB | 32K | KL 0,024944; top-1 92,05 % (WikiText-2) | Apache 2.0 | MLX safetensors |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8,68 GB | No disponible | KL 0,000809; top-1 98,28 % (WikiText-2) | Apache 2.0 | MLX safetensors |
| ibm-granite/granite-3.0-8b-base | No disponible | No disponible | Referencia BF16 | Apache 2.0 | safetensors (Hugging Face) |

No se dispone de datos en la informacion proporcionada para comparar contra otros modelos de la misma categoria (por ejemplo, cuantizaciones GGUF de Granite 3.0 o modelos base de tamano similar), por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Es un modelo base: no acepta instrucciones ni mantiene dialogos; requiere plantilla o adaptacion previa para tareas conversacionales.
- La cuantizacion introduce degradacion numerica: frente al 8-bit del mismo autor, la KL media es unas 30 veces mayor y el acuerdo top-1 cae de 98,28 % a 92,05 % en WikiText-2.
- Idiomas soportados no documentados en esta ficha: no hay garantias explicitas de calidad multilingue.
- No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks; solo metricas de fidelidad de cuantizacion.
- Formato MLX exclusivo para Apple Silicon: no es directamente desplegable en GPUs NVIDIA ni en servidores x86 estándar sin conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion y por la ausencia de ajuste instruccional.
- Sesgos conocidos no documentados en la informacion proporcionada; al derivar del modelo base de IBM, cualquier sesgo del dataset de entrenamiento original se hereda.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las notas del modelo base de IBM para conocer su informacion de entrenamiento y limitaciones originales.
- Los datos de rendimiento de esta ficha proceden unicamente de la documentacion del autor; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Checkpoint 8-bit relacionado: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
