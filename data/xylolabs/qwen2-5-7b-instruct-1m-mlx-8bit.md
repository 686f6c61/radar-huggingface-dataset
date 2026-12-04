# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen2.5-7B-Instruct-1M, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 7.615.616.512 parametros (7,6 mil millones) afinado para instrucciones y con una ventana de contexto extendida hasta 1 millon de tokens. Esta version concreta no altera la arquitectura ni el entrenamiento: solo reduce la precision de los pesos a 8 bits afines con grupos de 64, manteniendo normas, escalas y sesgos en BF16.

El problema que resuelve esta ficha es el despliegue local eficiente en hardware Apple. Frente al checkpoint original en BF16 (que rondaria los 15 GB), esta cuantizacion ocupa 8,09 GB en disco y permite ejecutar el modelo en equipos con 16 GB de memoria unificada, aunque con la ventana de contexto recortada a 8K. Es relevante para desarrolladores que quieren probar un modelo de contexto largo en un MacBook sin depender de GPUs dedicadas ni de servicios en la nube.

La relevancia practica esta en el equilibrio entre fidelidad y tamano: segun la model card, la divergencia KL media frente a la referencia BF16 es de 0,001335 en WikiText-2 y 0,001089 en prosa reservada, con una coincidencia top-1 del 97,58% y 98,08% respectivamente. Son cifras que indican una degradacion muy baja para una cuantizacion de 8 bits, lo que lo hace util para tareas de generacion y conversacion donde no se requiere precision numerica absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en MLX |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens en el modelo base; limitado a 8K-32K segun memoria unificada en esta cuantizacion |
| Tipos de cuantizacion | 8 bits afines (affine) con grupo de 64; normas, escalas y sesgos en BF16. Existe variante 4-bit OBS mixta (4/6/8 bits) del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero la ficha no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos. La variante 1M extiende la ventana de contexto del Qwen2.5-7B-Instruct original (que era de 32K) hasta 1 millon de tokens mediante entrenamiento adicional de extension de contexto. El checkpoint base esta afinado para instrucciones (instruction tuning) y conversacion, con soporte para tool calling en el ecosistema Qwen2.5. Los detalles exactos de composicion del dataset, numero de tokens de entrenamiento y si se uso RLHF o DPO no estan disponibles en la informacion proporcionada.

Esta publicacion concreta de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en 8 bits con esquema affine y grupo de 64, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. La model card menciona que la variante 4-bit del mismo autor usa calibracion Hessian OBS (4/6/8 bits mixtos), pero la 8-bit aqui descrita emplea cuantizacion affine uniforme. La evaluacion de fidelidad se hizo midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada, una metodologia mas informativa que el simple perplexity para cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del ajuste de instrucciones del modelo base.
- Razonamiento y matematicas de nivel medio, propio de un modelo de 7B afinado.
- Generacion de codigo y soporte de tool calling / function calling (capacidad del Qwen2.5-Instruct base; no verificada de forma independiente en esta cuantizacion).
- Manejo de contexto muy largo en el modelo base (hasta 1M tokens), aunque en esta cuantizacion el contexto efectivo queda limitado por la memoria unificada del equipo (8K en 16 GB, 32K en 24 GB o mas).
- Capacidades multilingues del modelo base Qwen2.5 (no detalladas en la informacion disponible para esta ficha).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en esta publicacion.

## Casos de uso

- Prototipado local en MacBook: ejecutar un modelo de 7B afinado para instrucciones directamente en Apple Silicon con `mlx_lm.generate`, sin GPU dedicada, gracias a los 8,09 GB de pesos y la integracion con MLX.
- Asistente de documentacion tecnica: con 32K de contexto en equipos de 24 GB o mas, se puede cargar un repositorio o manual extenso y responder preguntas sobre el, aprovechando la baja degradacion top-1 (98,08% en prosa reservada).
- Generacion de codigo en entornos de desarrollo locales: el modelo base soporta tool calling y generacion de codigo; en esta cuantizacion se puede integrar en editores o scripts de CLI para autocompletado y explicacion de fragmentos.
- Analisis de conversaciones largas: resumen y extraccion de informacion de hilos de correo o transcripciones que caben en la ventana de 32K, con fidelidad cercana al BF16.
- Evaluacion comparativa de cuantizaciones: util como referencia 8-bit frente a la variante 4-bit OBS del mismo autor para medir el impacto de la cuantizacion en tareas concretas antes de elegir una en produccion.
- Educacion e investigacion: reproducir experimentos de contexto largo y de cuantizacion en hardware de consumo, sin necesidad de clústeres, dado el bajo coste de despliegue y la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano en disco | 8,09 GB | 4,39 GB |
| WikiText-2 KL media | 0,001335 | 0,028371 |
| WikiText-2 top-1 | 97,58% | 91,71% |
| Prosa reservada KL media | 0,001089 | 0,021682 |
| Prosa reservada top-1 | 98,08% | 93,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 8,09 GB de pesos; con overhead de ejecucion conviene reservar al menos 10-12 GB.
- MacBook Air / Mac mini con 16 GB: cabe la version 8-bit con contexto de 8K.
- MacBook Pro / Mac mini con 24 GB o mas: contexto de 32K.
- Mac Studio con 128 GB o 256 GB: contexto de 32K segun la tabla del autor (no se documenta contexto mayor en esta cuantizacion).
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX y esta pensado para Apple Silicon. Para CUDA habria que usar el checkpoint original o una cuantizacion GGUF/AWQ equivalente.
- Opciones de despliegue: `mlx_lm` (libreria oficial MLX-LM) mediante `mlx_lm.generate`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7,6B | 1M en base; 8K-32K efectivo | MLX safetensors, Apple Silicon | Apache 2.0 | Cuantizacion 8-bit, KL 0,0013 en WikiText-2 |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7,6B | 1M en base; limitado por memoria | MLX safetensors, Apple Silicon | Apache 2.0 | 4,39 GB, KL 0,0284, top-1 91,71% |
| Qwen/Qwen2.5-7B-Instruct-1M (original) | 7,6B | 1M | safetensors BF16, multiplataforma | Apache 2.0 | Referencia de fidelidad; requiere ~15 GB |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K | safetensors BF16, multiplataforma | Apache 2.0 | Version sin extension de contexto a 1M |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion pequena pero no nula: KL de 0,001335 y top-1 del 97,58% en WikiText-2 implican que aproximadamente 1 de cada 40 tokens predichos difiere del modelo BF16.
- El contexto efectivo en esta cuantizacion queda muy por debajo del 1M del modelo base: la tabla del autor limita a 8K en 16 GB y a 32K en el resto de configuraciones. No debe asumirse contexto de 1M al usar esta version.
- Solo funciona de forma nativa en Apple Silicon con MLX; no es directamente portable a CUDA, ROCm ni CPU convencional sin conversion.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; hereda los del modelo base Qwen2.5.
- Idiomas: la ficha no detalla la cobertura linguistica de esta cuantizacion; conviene validar el rendimiento en castellano antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5 por si hubiera condiciones adicionales.
- El repositorio tiene muy pocas descargas (2) y ningun like en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
