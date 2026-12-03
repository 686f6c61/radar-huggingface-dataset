# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Qwen3-4B-MLX-8bit es una cuantización de 8 bits del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base Qwen3-4B es un transformer denso de 4.022 millones de parametros con modo de razonamiento ("thinking") activado por defecto, orientado a generacion de texto, conversacion, codigo y matematicas. Esta version cuantizada reduce el peso de los pesos originales en bfloat16 a precision afin de 8 bits con grupo de cuantizacion de 64, manteniendo escalas y normas en bfloat16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con calidad practicamente indistinguible del original en hardware Apple Silicon (Macs con chip M-series), algo especialmente util para desarrolladores que trabajan en local sin GPU dedicada. Segun la model card, la divergencia KL frente al modelo BF16 es de 0,001937 en WikiText-2 y el acuerdo top-1 es del 97,88%, lo que indica una degradacion muy baja respecto al original.

El repositorio ocupa 4,3 GB y esta publicado bajo licencia Apache 2.0, la misma que el modelo base. Es una opcion interesante para prototipado, inferencia local en Mac y despliegues de bajo coste donde no se dispone de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con MLX |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine, grupo 64, escalas y normas en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3. Esta publicacion concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento (PTQ) con el formato affine de MLX a 8 bits, con tamano de grupo 64 y escalas/normas en bfloat16. El resultado se distribuye en safetensors listos para `mlx-lm`. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base Qwen/Qwen3-4B y no se incluye aqui.

La innovacion tecnica de esta publicacion es la propia cuantizacion: segun la tabla de precision incluida, el modelo conserva un acuerdo top-1 del 97,88% en WikiText-2, 98,56% en el conjunto de chat y 97,89% en held-out, con divergencias KL en torno a 0,0012-0,0019. Para comparar, la variante MLX 4-bit del mismo autor baja a un acuerdo top-1 del 89,18% en WikiText-2, lo que situa a la version 8-bit como la opcion de mayor fidelidad dentro de la familia publicada por Xylolabs.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" activado por defecto (se puede desactivar con `enable_thinking: false` en la configuracion de plantilla de chat).
- Generacion de codigo y resolucion de problemas matematicos (capacidades heredadas de Qwen3-4B).
- Soporte de tool calling y function calling (heredado del modelo base Qwen3).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingues: no confirmadas en la informacion proporcionada para esta variante.
- Inferencia local en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: usar `mlx_lm.chat` para conversar con el modelo en un Mac con chip M-series sin GPU dedicada, aprovechando el formato MLX nativo.
- Asistente de codigo en el editor: integrar el modelo via `mlx-lm` en un plugin local para autocompletado y explicacion de codigo, con la ventaja de no enviar datos a la nube.
- Razonamiento paso a paso en local: activar el modo thinking para tareas de matematicas o logica donde se necesita una cadena de razonamiento explicita antes de la respuesta.
- Generacion de documentacion tecnica: procesar descripciones de APIs o fragmentos de codigo y generar documentacion estructurada, con contexto suficiente para ficheros de tamano medio.
- Chatbot de soporte en prototipos: desplegar un asistente conversacional en un Mac de desarrollo para validar flujos antes de migrar a produccion con el modelo BF16.
- Evaluacion de calidad de cuantizaciones: usar esta variante 8-bit como referencia de alta fidelidad frente a la 4-bit para decidir el compromiso tamano/calidad en un pipeline MLX.
- Educacion e investigacion: ejecutar experimentos con un modelo de 4B en portatiles Apple para docencia o pruebas de concepto sin infraestructura GPU.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,27 GB | 0,001937 | 97,88% | 0,001214 | 98,56% | 0,001736 | 97,89% |
| MLX 4-bit | 2,32 GB | 0,060429 | 89,18% | 0,047676 | 92,04% | 0,067858 | 88,93% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 4,3-5 GB para los pesos en 8 bits, mas overhead de contexto y KV cache.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- Cabe en Macs consumer con 8 GB de memoria unificada en adelante; 16 GB recomendable para contextos largos.
- No esta pensado para GPU NVIDIA/AMD: el formato MLX no es compatible con CUDA ni con llama.cpp directamente.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | 4,02B | no disponible | safetensors MLX 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,02B | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (BF16) | 4,02B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan comparar con otras familias (Llama, Gemma, Phi). La diferencia clave entre las tres opciones es el compromiso tamano/fidelidad: la 8-bit ocupa 4,27 GB y retiene ~98% de acuerdo top-1, mientras la 4-bit ocupa 2,32 GB con ~89-92% de acuerdo.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una degradacion pequena pero medible respecto al BF16 (KL ~0,0019 en WikiText-2). Para tareas de altisima precision puede ser preferible el modelo original.
- Formato exclusivo MLX: no se puede cargar en CUDA, llama.cpp, vLLM ni Ollama sin conversion adicional.
- Requiere hardware Apple Silicon; en otros entornos no es utilizable directamente.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en esta model card; conviene consultar la del modelo original.
- Idiomas soportados no confirmados para esta variante.
- Longitud de contexto no indicada en la informacion proporcionada; verificar en la model card de Qwen/Qwen3-4B antes de usarla en produccion.
- El modo thinking esta activado por defecto, lo que incrementa latencia y tokens generados; desactivarlo explicitamente si no se necesita.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio por los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante MLX 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
