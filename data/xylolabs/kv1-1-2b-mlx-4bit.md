# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo KV1-1.2B de klein-ml, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. Lo publica Xylolabs y esta pensado para ejecutar inferencia de texto conversacional en Apple Silicon y, con la extension CUDA de MLX, en GPUs con 2 GB o mas de memoria. El repositorio pesa 0.7 GB y el checkpoint cuantizado ocupa 0.659 GB segun la propia model card.

La relevancia de esta version es practica: reduce el modelo base a un formato de 4 bits manejable en portatiles y equipos de escritorio con memoria unificada, manteniendo un 82,4 % de acuerdo top-1 con el modelo BF16 en WikiText-2 y un 88,0 % en datos de chat, con divergencia KL media de 0,1047 y 0,0674 respectivamente. La arquitectura declarada en las etiquetas es LFM2 y el pipeline es text-generation.

No hay informacion publicada sobre el numero de parametros activos, la longitud de contexto oficial del checkpoint original ni los idiomas soportados; la model card cita 32K de contexto como capacidad de ejecucion en 2 GB de memoria. La licencia es LFM Open License v1.0, con uso comercial sujeto a un umbral de facturacion anual inferior a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (etiqueta del autor); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 1.2B; el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K en ejecucion segun la model card; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 4 bits MLX; existe tambien una version 8 bits de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm >= 0.32.2 |

## Arquitectura y entrenamiento

La model card identifica el modelo como una cuantizacion MLX en 4 bits de klein-ml/KV1-1.2B, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. La etiqueta de arquitectura es lfm2. El checkpoint incluye una cache KV propia de 2 bits, aunque la model card advierte de que mlx-lm estandar utiliza su propia cache KV en lugar de la del checkpoint.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base. La informacion cuantitativa disponible se limita a las metricas de fidelidad respecto al BF16: divergencia KL media y acuerdo top-1 sobre fragmentos de 512 tokens de WikiText-2, chat y texto reservado. El resultado de la cuantizacion 4 bits es 0,104739 KL y 82,402 % top-1 en WikiText-2, 0,067397 KL y 88,000 % en chat, y 0,099935 KL y 82,941 % en texto reservado.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no documentados.
- Razonamiento y respuesta a instrucciones por herencia del modelo Instruct base.
- Inferencia local en Apple Silicon mediante MLX y en CUDA 12 con la variante mlx-lm[cuda12].
- Ejecucion con cuantizacion de 4 bits y 32K de contexto en 2 GB de memoria.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: un desarrollador puede lanzar mlx_lm.generate con el checkpoint y obtener respuestas en un equipo de 8 GB o menos, aprovechando el tamano de 0.659 GB y el contexto de 32K para conversaciones largas.
- Prototipado rapido de chatbots en Apple Silicon: integrable en scripts Python con mlx-lm para validar prompts y flujos conversacionales antes de pasar a modelos mayores.
- Clasificacion y resumen de documentos: el contexto de 32K permite procesar articulos o informes completos en una sola pasada, con calidad top-1 del 82,9 % respecto al BF16 en texto reservado.
- Generacion de texto en entornos con memoria limitada: utilizable en portatiles y equipos de escritorio con GPU de 2 GB o mas, donde modelos de 7B o superiores no caben.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de versiones 4 y 8 bits de Xylolabs, junto con builds GGUF, facilita medir el compromiso entre tamano y fidelidad en un pipeline concreto.
- Aplicaciones educativas y demos offline: el modelo puede distribuirse como parte de un repositorio de 0.7 GB para talleres o pruebas sin conexion en equipos Apple.
- Generacion de codigo o matematicas: no hay benchmarks publicados que respalden un rendimiento especifico en estas tareas, por lo que solo es recomendable tras validacion propia.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | MLX 4-bit (0.659 GB) | MLX 8-bit (1.243646 GB) |
|---|---:|---:|
| WikiText-2 KL | 0.104739 | 0.001219 |
| WikiText-2 top-1 | 82.402 % | 98.020 % |
| Chat KL | 0.067397 | 0.000999 |
| Chat top-1 | 88.000 % | 98.618 % |
| Texto reservado KL | 0.099935 | 0.001056 |
| Texto reservado top-1 | 82.941 % | 98.137 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card indica que cabe en cualquier Mac Apple Silicon o GPU con 2 GB o mas de memoria a 32K de contexto.
- Tamano del checkpoint: 0.659 GB en 4 bits; el repositorio completo pesa 0.7 GB.
- GPU recomendadas: no se especifican modelos concretos; el soporte principal es Apple Silicon mediante MLX, con opcion CUDA 12 mediante mlx-lm[cuda12].
- Cabe en GPUs de consumo: si, segun la model card, en cualquier GPU con 2 GB o mas de memoria (no se enumeran modelos verificados).
- Despliegue: mlx-lm >= 0.32.2; tambien existen builds GGUF en Xylolabs/KV1-1.2B-GGUF, aunque la model card no detalla su despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/KV1-1.2B-MLX-4bit | 1.2B (no verificado) | 32K en ejecucion | MLX safetensors 4 bits | LFM Open License v1.0 | 0.659 GB, top-1 82,4 % frente a BF16 en WikiText-2 |
| Xylolabs/KV1-1.2B-MLX-8bit | 1.2B (no verificado) | 32K en ejecucion | MLX safetensors 8 bits | LFM Open License v1.0 | 1.243646 GB, top-1 98,0 % en WikiText-2 |
| klein-ml/KV1-1.2B | No disponible | No disponible | No disponible | No disponible | Modelo base del checkpoint |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B por nombre | No disponible | BF16 original | LFM Open License v1.0 | Modelo Instruct del que deriva KV1 |

No hay comparativas con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce una degradacion notable: el acuerdo top-1 con BF16 baja al 82,4 % en WikiText-2 y al 82,9 % en texto reservado, frente al 98 % de la version 8 bits.
- Riesgo de alucinacion propio de un modelo de 1.2B en 4 bits; no hay evaluaciones publicadas de tasas de error factico.
- La model card advierte de que mlx-lm estandar usa su propia cache KV en lugar de la cache de 2 bits incluida en el checkpoint, lo que puede alterar el comportamiento respecto al diseno previsto.
- No hay informacion sobre sesgos, idiomas soportados ni cobertura multilingue.
- Licencia LFM Open License v1.0: el uso comercial exige una facturacion anual inferior a 10 millones de dolares; revisar LICENSE y NOTICE antes de desplegar.
- Requiere mlx-lm >= 0.32.2; versiones anteriores pueden no cargar el checkpoint.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.
- El numero de parametros no esta verificado y el nombre del modelo no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo Instruct de origen: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Version 8 bits: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisa por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/accuracy-by-size.csv
