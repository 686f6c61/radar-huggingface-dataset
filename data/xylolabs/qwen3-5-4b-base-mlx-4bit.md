# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

Qwen3.5-4B-Base-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada a reducir el espacio en disco y la memoria necesaria para inferencia manteniendo la mayor fidelidad posible respecto al modelo original en bfloat16.

El modelo conserva la arquitectura y el conocimiento del Qwen3.5-4B-Base original, con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), y se distribuye bajo licencia Apache-2.0, la misma que el modelo base. El repositorio ocupa 2,4 GB, lo que permite ejecutarlo en equipos con memoria unificada relativamente modesta, como portatiles Mac con 8 o 16 GB.

La relevancia de esta ficha radica en que ejemplifica el flujo de cuantizacion de alta calidad para el ecosistema MLX: emplea cuantizacion afin de 4 bits con grupo 64, escalas y normas en bfloat16, y una optimizacion basada en el metodo OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas, ademas de un reajuste de escalas y sesgos. El autor reporta mejoras medibles de divergencia KL frente a la cuantizacion round-to-nearest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B-Base; detalles finos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64, escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3.5-4B-Base, un transformer decoder-only de aproximadamente 4,2 mil millones de parametros. Esta publicacion no aporta detalles adicionales sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion; esa informacion deberia consultarse en la model card del modelo original.

La innovacion tecnica de esta version reside exclusivamente en el proceso de cuantizacion. Se aplica cuantizacion afin de 4 bits con tamano de grupo 64 sobre todas las proyecciones lineales del modelo de lenguaje y sobre los embeddings atados (tied embeddings), manteniendo escalas y normas en bfloat16. El procedimiento de cuantizacion utiliza el metodo OBS con Hessiano completo en dos pasadas y un reajuste posterior de escalas y sesgos. Segun el autor, este enfoque reduce la divergencia KL en WikiText-2 un 46,2 % y en el conjunto held-out un 49,3 % respecto a la cuantizacion round-to-nearest de 4 bits al mismo tamano.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.5-4B-Base.
- Modelo base (no instruido ni alineado para chat), por lo que su comportamiento por defecto es de continuacion de texto y no de dialogo asistencial.
- Capacidades de razonamiento, codigo y matematicas dependen del modelo base; no se documentan explicitamente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).
- Capacidad especial de thinking mode, vision o audio: no disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx-lm` en un portatil Apple Silicon para experimentar con generacion de texto sin depender de servicios en la nube, gracias a sus 2,4 GB de pesos cuantizados.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo como motor de continuacion o redaccion asistida dentro de una app macOS nativa que use MLX como backend de inferencia.
- Investigacion sobre cuantizacion: servir como referencia para estudiar el impacto de la cuantizacion OBS de 4 bits frente a round-to-nearest, comparando las metricas de divergencia KL y acuerdo top-1 publicadas.
- Fine-tuning ligero sobre el modelo base: al ser un modelo base cuantizado, puede emplearse como punto de partida para evaluar tecnicas de adaptacion (LoRA, QLoRA) en entornos con recursos limitados, aunque la cuantizacion MLX puede limitar ciertos flujos de entrenamiento.
- Evaluacion comparativa de fidelidad: usar el modelo para medir la degradacion de calidad en tareas downstream respecto a la version bfloat16, con el CSV de exactitud incluido en el repositorio.
- Despliegue en entornos con memoria unificada limitada: ejecutar inferencia en equipos con 8-16 GB de memoria unificada donde un modelo de 4 bits encaja con holgura.
- Educacion y demos: mostrar en talleres o clases como funciona el pipeline de cuantizacion MLX con un modelo de tamano manejable.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en bfloat16 (Qwen/Qwen3.5-4B-Base@1001bb4d), no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000775 | 97,77 % | 0,000784 | 98,19 % |
| MLX 4-bit | 2,37 GB | 0,029900 | 90,35 % | 0,033316 | 90,46 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,37 GB; con overhead de inferencia (KV cache, buffers) se recomienda al menos 4-6 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB o superior; no esta pensado para GPUs NVIDIA/AMD convencionales al usar el formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos es especifico de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4,2 B | no disponible | MLX safetensors 4-bit | Apache-2.0 | Cuantizacion OBS 4-bit para Apple Silicon |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4,2 B | no disponible | MLX safetensors 8-bit | Apache-2.0 | Misma familia, mayor fidelidad (KL 0,000775) y mayor tamano (4,47 GB) |
| Qwen/Qwen3.5-4B-Base | 4,2 B | no disponible | safetensors bfloat16 | Apache-2.0 | Modelo original sin cuantizar; referencia de calidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no esta alineado para seguir instrucciones ni para conversacion asistencial; requiere prompting cuidadoso o fine-tuning para tareas de chat.
- Degradacion por cuantizacion: el acuerdo top-1 frente a bfloat16 es del 90,35 % en WikiText-2, lo que implica una perdida de fidelidad no despreciable en tareas sensibles a la precision.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue concreto sin consultar el modelo base.
- Longitud de contexto no disponible en esta ficha: debe consultarse en la model card de Qwen3.5-4B-Base.
- Sesgos y alucinaciones: al heredar el comportamiento del modelo base, puede reproducir sesgos de sus datos de entrenamiento y generar contenido facticamente incorrecto; no se documentan mitigaciones especificas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos incluidos en el fichero NOTICE del repositorio.
- Dependencia de MLX: el formato de pesos no es portable a otros runtimes sin conversion adicional, lo que limita su uso fuera del ecosistema Apple.
- Modelo con muy pocas descargas (35) y sin likes: no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Version 8-bit de la misma familia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Libreria MLX: https://github.com/ml-explore/mlx
- CSV de exactitud (referenciado en la model card): ./accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
