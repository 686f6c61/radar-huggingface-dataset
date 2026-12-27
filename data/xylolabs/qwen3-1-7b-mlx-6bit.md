# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen/Qwen3-1.7B, desarrollado por Xylolabs a partir del modelo base de Qwen (Alibaba). Su proposito es ofrecer una inferencia mas ligera en hardware Apple Silicon mediante el framework MLX, manteniendo una fidelidad alta respecto a la referencia en BF16: el repo ocupa 1,5 GB frente a los pesos originales sin cuantizar.

El modelo base Qwen3-1.7B es un transformer causal denso de 1,7 mil millones de parametros (1,4B sin embeddings), 28 capas y una ventana de contexto de 32.768 tokens. Qwen3 destaca por soportar de forma integrada un modo de razonamiento ("thinking") y un modo no thinking conmutable, capacidades de agente, tool calling y soporte declarado de mas de 100 idiomas.

Su relevancia actual es practica: permite ejecutar un modelo conversacional de la familia Qwen3 en portatiles Apple con mlx-lm, con perdidas de fidelidad medidas frente a BF16 (KL de 0,005406 en WikiText-2 y acuerdo top-1 del 96,82%), lo que lo convierte en una opcion razonable para prototipado local y despliegue en dispositivos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el mismo autor publica variantes de 4 y 8 bits |
| Idiomas soportados | No disponible en el repo de esta cuantizacion; el modelo base declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors cuantizados para MLX |
| Capas | 28 |
| Atencion | GQA con 16 cabezas de query y 8 de key/value |
| Tamano del repo | 1,5 GB |
| Libreria | mlx / mlx-lm |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-1.7B: un transformer causal denso con 28 capas y atencion por grupos de consultas (GQA, 16 cabezas para Q y 8 para KV), con una longitud de contexto nativa de 32.768 tokens. El modelo original fue entrenado en dos fases (pretraining y post-training) por el equipo de Qwen; la model card del repo cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas concretas de alineacion como RLHF o DPO.

Xylolabs realiza la conversion y cuantizacion a 6 bits con su herramienta tensix-bfp-gptq, y publica metricas de fidelidad frente a la referencia en BF16: divergencia KL de 0,005406 en WikiText-2 (top-1 del 96,82%), 0,006347 en Chat KL (top-1 del 96,69%) y 0,005015 en un conjunto held-out (top-1 del 95,92%), con un "answer check" de 6/7. Para comparar, la variante de 8 bits del mismo autor empeora el tamano a 1,83 GB con KL de 0,003834, mientras que la de 4 bits baja a 0,99 GB pero degrada notablemente la fidelidad (KL de 0,096942, top-1 del 86,67%). Esta es una innovacion destacable: cuantizaciones calibradas y verificadas con metricas exactas de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional y completado de instrucciones en modo chat.
- Modo de razonamiento ("thinking") y modo no thinking conmutables dentro del mismo modelo, segun la model card de Qwen3.
- Razonamiento matematico, generacion de codigo y razonamiento logico de sentido comun, con mejoras declaradas frente a modelos previos de Qwen en ambos modos.
- Capacidades de agente: integracion con herramientas externas y soporte de tool calling en modo thinking y no thinking.
- Razonamiento multi-paso y cumplimiento de instrucciones para tareas agenticas.
- Multilingue: el modelo base declara soporte de mas de 100 idiomas y dialectos, con instrucciones y traduccion; los idiomas concretos de esta cuantizacion no estan listados en su repo.
- Escritura creativa, role-playing y dialogos multi-turno.

## Casos de uso

- Asistentes conversacionales en Mac con Apple Silicon: la cuantizacion de 6 bits en MLX ocupa 1,5 GB y permite ejecutar el modelo en portatiles con memoria unificada, ideal para prototipos y pruebas de chatbots locales sin GPU dedicada.
- Herramientas de linea de comandos con mlx-lm: el quickstart del autor (`mlx_lm.generate --model ... --prompt "Hello"`) permite integrar el modelo en scripts de generacion de texto y tareas batch de poca latencia.
- Razonamiento matemático y logico asistido: activando el modo thinking se pueden resolver problemas paso a paso, verificar calculos y explicar derivaciones en entornos educativos.
- Asistencia de programacion ligera: generacion de fragmentos de codigo, explicaciones y reescritura de funciones en editores locales, con la ventaja de no depender de la nube.
- Agentes con tool calling: el modelo base soporta integracion con herramientas externas, por lo que puede actuar como planificador de acciones en flujos automatizados sencillos (busqueda, consultas a API, resumen de resultados).
- Traduccion y procesamiento multilingue en local: para tareas de traduccion y comprehension en varios idiomas sin enviar datos a terceros, aprovechando el soporte multilingue declarado del modelo base.
- Clasificacion y extraccion de informacion en lotes: dado su tamano reducido y los 32.768 tokens de contexto, puede procesar documentos moderados para extraer entidades o resumir comunicaciones internas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en el repositorio. Para referencia, el modelo base Qwen3-1.7B remite a su blog y documentacion para resultados completos, pero esos numeros no estan incluidos en la informacion proporcionada.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 1,50 GB | 0,005406 | 96,82% | 0,006347 | 96,69% | 0,005015 | 95,92% | 6/7 |
| Xylolabs MLX 8-bit | 1,83 GB | 0,003834 | 97,25% | 0,004314 | 97,22% | 0,004460 | 96,55% | No disponible |
| Xylolabs MLX 4-bit | 0,99 GB | 0,096942 | 86,67% | 0,104359 | 87,96% | 0,095403 | 85,04% | No disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 1,5 GB para los pesos en 6 bits, mas la memoria de activaciones; en Apple Silicon se comparte con la memoria unificada del sistema.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante el framework MLX; el formato no es utilizable directamente en GPUs NVIDIA/AMD sin conversion.
- Capacidad de ejecucion en hardware de consumo: si, un Mac con 8 GB de memoria unificada puede cargarlo; se recomienda 16 GB para contexto largo (hasta 32.768 tokens) y generacion concurrente.
- Opciones de despliegue: mlx-lm (quickstart oficial del autor), infraestructura propia de MLX; las variantes para vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no se publican datos de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B | 32.768 | MLX safetensors / Apache-2.0 | Hugging Face y Model Zoo de Xylolabs |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | MLX safetensors / Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | MLX safetensors / Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | 32.768 | safetensors BF16 / Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes del mismo tamano o del mismo entorno de ejecucion MLX.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible (top-1 del 96,82% en WikiText-2, 6/7 en answer check), por lo que no es equivalente a los pesos BF16 originales en tareas sensibles.
- La model card del modelo base advierte de repeticiones interminables si no se ajustan los parametros de muestreo; recomienda fijar presence_penalty en 1,5.
- El formato MLX esta restringido a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA, AMD ni en servidores Linux con aceleradores dedicados sin conversion previa.
- Los riesgos de alucinacion y sesgos del modelo base constan como desconocidos en la informacion de este repo; un modelo de 1,7B es mas propenso a errores que modelos mayores en razonamiento complejo y tareas agenticas.
- La licencia Apache-2.0 permite uso comercial, pero se conservan las obligaciones de atribucion y distribucion de la licencia del modelo base.
- El recuento de parametros del repo figura sin verificar en la plataforma, y el idioma o los idiomas efectivamente validados en esta cuantizacion no estan declarados.
- No hay datos publicados de latencia, throughput ni consumo de memoria en produccion para esta variante concreta.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
