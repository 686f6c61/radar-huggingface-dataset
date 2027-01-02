# Xylolabs/Qwen3.5-9B-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3.5-9B-EXL3-7.0bpw es una cuantizacion EXL3 de 7,0 bits por peso (bpw) del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs. El checkpoint esta pensado para inferencia con ExLlamaV3 y TabbyAPI, y se distribuye en formato safetensors con la libreria `exllamav3`. Su proposito es ofrecer una version de alta fidelidad numerica —la model card reporta una divergencia KL media de 0,00075 y una coincidencia top-1 del 98,76 % frente a BF16— ocupando un espacio manageable (9,55 GB en dos ficheros safetensors) en GPUs de alto rendimiento.

El modelo base, Qwen3.5-9B, es un transformer de aproximadamente 9.000 millones de parametros totales (los metadatos del Hub registran 4.776.971.648 parametros de pesos, cifra que no coincide con el "9B" del nombre; puede deberse a que el conteo excluye capas o a un redondeo de nomenclatura). La cuantizacion emplea 7 bpw para los pesos generales y 6 bpw para las capas de vision elegibles, segun indica la model card. La relevancia de este checkpoint radica en su combinacion de fidelidad y eficiencia: permite desplegar el modelo en GPUs H200 o A100 con una degradacion minima respecto a la version BF16.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni datos de entrenamiento mas alla de la relacion con el modelo base. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), cuantizado a EXL3 (7,0 bpw general; 6 bpw en capas de vision elegibles) |
| Parametros totales | ~9B segun el nombre del modelo base; 4.776.971.648 segun los metadatos de pesos del Hub (no disponible con mayor precision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 7,0 bpw (6 bpw en capas de vision elegibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 ficheros: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros. El checkpoint publicado no ha sido entrenado desde cero: es una cuantizacion post-entrenamiento (EXL3) del modelo base `Qwen/Qwen3.5-9B` en el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. La cuantizacion aplica 7,0 bits por peso en la mayoria de los tensores y 6 bpw en las capas de vision que resultan elegibles para este esquema.

La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens, ni si se emplearon tecnicas como RLHF, DPO o decodificacion especulativa. Tampoco se describen innovaciones tecnicas especificas de la arquitectura Qwen3.5. Lo unico verificable es la fidelidad de la cuantizacion: ExLlamaV3 1.7.5 sobre NVIDIA H200, evaluado sobre 80 ventanas de WikiText-2, 40 de chat y 40 de held-out, arroja una divergencia KL media de 0,000750702 y una coincidencia top-1 media del 98,7614 % frente a BF16. Desglose de KL: WikiText-2 0,000586636; chat 0,001147166; held-out 0,000518303.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags del Hub (`text-generation`, `conversational`).
- Cuantizacion orientada a inferencia de alta fidelidad: la model card reporta 98,76 % de coincidencia top-1 con BF16, lo que sugiere capacidad de razonamiento y generacion cercana al modelo completo.
- Presencia de capas de vision en el modelo base (la model card menciona "eligible vision layers" cuantizadas a 6 bpw), lo que implica soporte multmodal de imagen, aunque no se detallan tareas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub aparece vacio).
- Modo de pensamiento (etiquetas think) u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con TabbyAPI: la model card indica explicitamente que el checkpoint se descarga en el directorio `models` de TabbyAPI y se arranca con `./start.sh --model-name Qwen3.5-9B-EXL3-7.0bpw`. Es el caso de uso documentado por el autor y el mas directo para servidores de inferencia con API compatible OpenAI.
- Servicio de chat conversacional con fidelidad BF16: la evaluacion sobre 40 ventanas de chat muestra una KL de 0,001147166 y 98,76 % de coincidencia top-1, lo que hace viable usar este checkpoint como sustituto del modelo base en aplicaciones conversacionales donde la degradacion debe ser minima.
- Inferencia en GPU de datacenter con memoria limitada: al ocupar 9,55 GB en safetensors EXL3, cabe en una H200 (141 GB) o A100 (40/80 GB) con margen amplio para KV cache, permitiendo atender peticiones concurrentes sin recurrir al modelo BF16 completo.
- Evaluacion comparativa de cuantizaciones: la model card publica `accuracy-by-size.csv` y graficas de KL por tamano, lo que permite integrar este checkpoint en pipelines de evaluacion que midan la relacion entre tamano y fidelidad frente a otras cuantizaciones de Qwen3.5-9B.
- Fine-tuning ligero o adaptacion de prompts sobre un checkpoint ya cuantizado: al estar en formato EXL3 y no en pesos completos, este caso queda restringido a adaptadores compatibles con ExLlamaV3; se recomienda validar antes de usarlo como base de QLoRA.
- Tareas multimodales basicas sobre imagenes (si se confirma el soporte de vision del modelo base): las capas de vision se cuantizan a 6 bpw, lo que indica que el checkpoint conserva el modulo de vision; es adecuado para clasificacion o descripcion de imagenes en entornos con GPU suficiente.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo publica metricas de fidelidad de cuantizacion frente a BF16:

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 9,554196 GB |
| WikiText-2 KL | 0,000586636 |
| Chat KL | 0,001147166 |
| Held-out KL | 0,000518303 |
| Mean KL | 0,000750702 |
| Mean top-1 | 98,7614 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 9,55 GB en disco en dos ficheros safetensors; a esto hay que sumar KV cache y overhead de ExLlamaV3. Para contexto corto, se estima un consumo en torno a 10-12 GB de VRAM; con contextos largos, el KV cache crece de forma proporcional y no se dispone de cifras exactas.
- GPUs recomendadas: NVIDIA H200 (usada por el autor para las evaluaciones) y A100 (40/80 GB). Cualquier GPU con al menos ~12 GB de VRAM libre y soporte de ExLlamaV3 es candidata.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) para contextos cortos y cuantizacion ya aplicada. No se dispone de mediciones concretas.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son las opciones documentadas por el autor. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un formato EXL3, estas alternativas no son aplicables sin conversion.
- Latencia y throughput: no disponibles. La model card solo indica que las evaluaciones se ejecutaron con ExLlamaV3 1.7.5 sobre H200.

## Comparativa con modelos similares

No se dispone de informacion sobre cuantizaciones alternativas de Qwen3.5-9B (por ejemplo, EXL2, AWQ, GPTQ o GGUF) ni de modelos de la misma categoria con datos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-7.0bpw | ~9B (4.776.971.648 segun metadatos) | no disponible | EXL3 / safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | safetensors | no disponible en esta ficha | Hugging Face |
| Alternativas cuantizadas de Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible frente a BF16: KL media de 0,00075 y 1,24 % de discrepancias top-1. Aunque es pequena, puede acumularse en tareas de razonamiento largo o generacion de codigo sensible a tokens exactos.
- El checkpoint esta atado a ExLlamaV3 y TabbyAPI; no es portable a otros motores de inferencia sin conversion, lo que limita su uso en stacks basados en vLLM, llama.cpp u Ollama.
- No se dispone de informacion sobre el dataset de entrenamiento del modelo base, sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- Los idiomas soportados no estan documentados en el Hub; no se garantiza un comportamiento multilingue especifico.
- La longitud de contexto no esta indicada; el diseno de aplicaciones con ventanas largas debe validarse empiricamente.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero NOTICE y la licencia del modelo base Qwen3.5-9B, que no se detalla en esta ficha.
- Los conteos de descargas y likes son 0 en el momento de la consulta; el checkpoint es reciente (creado el 1 de enero de 2027) y no ha sido validado por la comunidad.
- La discrepancia entre el "9B" del nombre y los 4.776.971.648 parametros de pesos en los metadatos del Hub debe verificarse antes de dimensionar recursos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (referenciado en la model card): BENCHMARKS.md
- CSV de accuracy por tamano (referenciado en la model card): accuracy-by-size.csv
