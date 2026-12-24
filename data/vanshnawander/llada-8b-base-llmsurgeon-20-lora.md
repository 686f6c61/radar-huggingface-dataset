# vanshnawander/LLaDA-8B-Base-LLMSurgeon-20-LoRA

## Resumen

LLaDA-8B-Base-LLMSurgeon-20-LoRA es un checkpoint derivado del modelo de difusion para lenguaje LLaDA de 8.000 millones de parametros, publicado por el usuario vanshnawander. Sobre el checkpoint base ya podado con la tecnica LLM Surgeon se ha entrenado un adaptador LoRA secuencial, primero con WikiText-2 y despues con C4, que posteriormente se ha fusionado en los pesos del modelo. El resultado es un modelo de difusion de tipo masked diffusion apto para generacion de texto, no un transformer autorregresivo convencional, por lo que requiere `trust_remote_code=True` para cargarse con `transformers`.

El objetivo del proyecto es evaluar como afecta la combinacion de poda estructurada (LLM Surgeon) y ajuste LoRA a un modelo de difusion de 8B, manteniendo las entradas y salidas de rango podadas exactamente a cero tras la fusion del adaptador. La model card publica resultados de evaluacion completos en perplejidad (C4 y WikiText-2) y en tareas de conocimiento y razonamiento (ARC, BoolQ, OpenBookQA, PIQA, Winogrande y tinyGSM8k), lo que permite medir el coste de la poda y el ajuste frente a LLaDA-8B-Base.

Es relevante para quienes investigan modelos de difusion para lenguaje, compresion de modelos y tecnicas de fine-tuning eficiente, aunque no existe informacion publicada sobre licencia, idiomas, longitud de contexto ni parametros activos, y el autor advierte de que el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para lenguaje enmascarada (LLaDA), transformer con codigo personalizado (`custom_code`); se carga con `trust_remote_code=True` |
| Parametros totales | No disponible de forma verificada; el identificador y el checkpoint base apuntan a 8B, pero el recuento no esta confirmado |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el formato safetensors permite cuantizacion posterior con herramientas habituales (BF16 en evaluacion) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repo: 16,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA-8B-Base, un modelo de difusion para lenguaje que genera texto mediante desenmascaramiento iterativo en lugar de prediccion autorregresiva token a token. El checkpoint original se ha reducido con LLM Surgeon, una tecnica de poda estructurada, y el checkpoint resultante (`LLaDA-8B-Base-LLMSurgeon-20`) es la base sobre la que se ha aplicado el ajuste. Sobre ese checkpoint se ha entrenado un adaptador LoRA secuencial: primero en el split de entrenamiento de WikiText-2 y despues en C4. El adaptador final se ha fusionado en los pesos, y las matrices LoRA se enmascararon para que las filas y columnas podadas permanezcan exactamente en cero, manteniendo la estructura dispersa que introduce LLM Surgeon.

La evaluacion publicada se ha realizado en BF16 con semilla 42, MC=128 (numero de muestras Monte Carlo para la difusion), batch size 32 y configuracion zero-shot excepto en tinyGSM8k, que usa 5-shot integrado. Para HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de desenmascaramiento, equivalentes a un bloque unico de 512 tokens en LLaDA. Los JSON crudos de evaluacion estan en el repositorio junto con el manifiesto de entrenamiento (`finetune_manifest.json`) y los adaptadores intermedios en `adapters/`. No se especifican en la model card el numero de tokens de entrenamiento ni la composicion detallada del dataset, mas alla de la mencion a WikiText-2 y C4.

## Capacidades

- Generacion de texto mediante difusion enmascarada, con control del numero de pasos de desenmascaramiento (por ejemplo, 512 pasos para 512 tokens).
- Resolucion de tareas de conocimiento general y comprension lectora evaluadas en ARC Easy, ARC Challenge, BoolQ, OpenBookQA, PIQA, Winogrande y tinyGSM8k.
- Razonamiento aritmetico basico (tinyGSM8k con 5-shot).
- Base de experimentacion en poda estructurada y LoRA sobre modelos de difusion de 8B.
- Capacidad de cargarse desde `transformers` con codigo personalizado (`AutoModel.from_pretrained(repo_id, trust_remote_code=True)`).
- Tool calling, soporte de agentes, vision, audio y modo de razonamiento extendido: no disponibles.
- Multiidioma: no disponible; no hay informacion sobre idiomas soportados.

## Casos de uso

- Investigacion en compresion de modelos: este checkpoint sirve como referencia para medir el impacto de LLM Surgeon mas LoRA sobre la calidad de un modelo de difusion de 8B, usando las perplejidades de C4 (18,94) y WikiText-2 (9,60) como indicadores reproducibles de degradacion.
- Evaluacion comparativa de metodos de poda: permite contrastar resultados con el checkpoint base `LLaDA-8B-Base-LLMSurgeon-20` y con LLaDA-8B-Base original, gracias a que los JSON de evaluacion y las revisiones de pesos estan fijados en el repositorio.
- Reproduccion de experimentos academicos: la configuracion BF16, seed 42, MC=128 y batch 32 en el repositorio facilita replicar las cifras publicadas en un entorno de investigacion controlado.
- Ajuste de modelos de difusion con LoRA: el flujo seguido (LoRA secuencial sobre WikiText-2 y luego C4, con enmascarado de filas y columnas podadas) sirve como plantilla para otros modelos LLaDA o diffusion LLM.
- Prototipado de generacion de texto por difusion: util para estudiar el coste computacional y la calidad de la generacion con un bloque de 512 tokens y 512 pasos de desenmascaramiento.
- Analisis de sesgo y tareas de razonamiento en modelos base: las metricas en ARC, BoolQ, PIQA, Winogrande y OpenBookQA permiten caracterizar el rendimiento residual tras la poda antes de decidir un ajuste adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch 32, zero-shot salvo tinyGSM8k 5-shot, revision de pesos 8a08eaccdbac):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | Perplejidad | 18,939861 |
| ppl:wikitext2 | Perplejidad | 9,600889 |
| arc_challenge | acc | 0,391638 |
| arc_challenge | acc_norm | 0,439420 |
| arc_easy | acc | 0,719276 |
| arc_easy | acc_norm | 0,716330 |
| boolq | acc | 0,622018 |
| openbookqa | acc | 0,288000 |
| openbookqa | acc_norm | 0,420000 |
| piqa | acc | 0,730686 |
| piqa | acc_norm | 0,732862 |
| tinyGSM8k | exact_match (strict) | 0,308528 |
| tinyGSM8k | exact_match (flexible) | 0,308528 |
| winogrande | acc | 0,692186 |

Los autores indican que las puntuaciones de HumanEval se publicaran por separado y que los benchmarks ausentes estan pendientes, no son cero. En la informacion disponible no se ofrecen cifras comparativas de LLaDA-8B-Base ni de otros modelos, por lo que no se puede valorar el delta de rendimiento frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,2 GB en safetensors. En BF16 son necesarios aproximadamente 16-18 GB de VRAM mas la cache de activaciones y el estado de difusion; en cuantizacion de 8 bits se podria reducir a 8-10 GB y en 4 bits a 5-6 GB, aunque el modelo no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion completa; L40S o RTX 6000 Ada para cargas de produccion; RTX 4090 (24 GB) como minimo para BF16 con margen ajustado.
- Consumidor: cabe en consumer GPU de 24 GB (RTX 4090, RTX 3090) en BF16, y en GPUs de 12 GB solo con cuantizacion agresiva. No es viable en GPU integrada ni en memoria de sistema sin cuantizacion.
- Opciones de despliegue: carga con `transformers` y `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la model card, y al ser un modelo de difusion no convencional es probable que esos motores no lo soporten de forma directa.
- Latencia y throughput: no disponibles. El coste de generacion crece con el numero de pasos de desenmascaramiento; la evaluacion usa 512 pasos para 512 tokens, lo que implica bastante mas computo que una inferencia autorregresiva equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LLaDA-8B-Base-LLMSurgeon-20-LoRA (este) | 8B (no verificado) | no disponible | no disponible | Hugging Face, 59 descargas | Checkpoint podado con LLM Surgeon y ajustado con LoRA |
| LLaDA-8B-Base-LLMSurgeon-20 | no disponible | no disponible | no disponible | Hugging Face | Commit de 5 pasos frente al que se ha ajustado el LoRA |
| LLaDA-8B-Base | 8B | no disponible | no disponible | Hugging Face | Modelo de difusion original de referencia |

No se dispone de una comparativa cuantitativa publicada (MMLU, HumanEval, GSM8K) entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso de uso comercial ni condiciones de redistribucion.
- Idiomas no disponibles: no hay confirmacion de multilingue; el ajuste se ha hecho solo con WikiText-2 y C4, ambos en ingles, por lo que el comportamiento en castellano es incierto.
- Longitud de contexto no disponible: los experimentos usan bloques de 512 tokens, lo que sugiere un limite operativo bajo en evaluacion.
- Riesgo de alucinacion: al ser un modelo base (no instruct) y con difusion enmascarada, la coherencia entre tokens puede degradarse, especialmente tras la poda.
- No es un modelo instruct: no hay datos de RLHF, DPO ni ajuste de instrucciones; no se recomienda uso conversacional sin fine-tuning adicional.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento.
- Dispersidad estructural: las filas y columnas podadas estan a cero, por lo que las herramientas de despliegue estandar pueden no aprovechar esa sparsity y consumir la VRAM nominal completa.
- Codigo personalizado: requiere `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- El recuento de parametros no esta verificado por el autor y no debe usarse para estimar VRAM de forma fiable.
- Advertencia sobre los resultados: las cifras son de una revision concreta del checkpoint (8a08eaccdbac) y no deben extrapolarse a futuros cambios del modelo.
- Estado de proyecto personal: 59 descargas y 0 likes; sin revision por parte de terceros ni versiones oficiales publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-20-LoRA
- Modelo base del adaptador: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-20
- Repositorio del modelo original LLaDA (referencia): no disponible en la busqueda proporcionada
- Paper de LLM Surgeon (referencia): no disponible en la busqueda proporcionada
- Archivos de evaluacion y manifiesto: disponibles dentro del propio repositorio Hugging Face (carpeta `eval/`, `adapters/` y `finetune_manifest.json`)
