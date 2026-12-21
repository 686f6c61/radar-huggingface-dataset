# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-4bit es una cuantizacion en 4/6 bits mixtos del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada para el framework MLX de Apple (libreria `mlx-lm`). El modelo base es un transformer decoder-only de 7.240 millones de parametros con 32.768 tokens de contexto, pensado para generacion de texto y conversacion, y esta cuantizado para ejecutarse de forma eficiente en hardware Apple Silicon.

La relevancia de esta ficha radica en que demuestra una cuantizacion de precision mixta: 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`, y 4 bits en el resto de capas lineales, embeddings y `lm_head`, con escalas, sesgos y normas en `bfloat16`. La optimizacion se realizo con un metodo de segundo orden por capas (OBS) en dos pasadas sobre 192 secuencias de texto de longitud 1024, incluyendo `lm_head`. El resultado ocupa 4,20 GB y mantiene un 93,50 % de acuerdo top-1 con el modelo BF16 de referencia en WikiText-2.

El modelo conserva el tokenizer y la plantilla de chat originales de Mistral, por lo que es directamente compatible con el ecosistema de generacion de Mistral AI y con el pipeline `text-generation` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral, atencion con ventana deslizante y GQA) |
| Parametros totales | 7.240 millones (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 4/6 bits mixtos: 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`; 4 bits en el resto de lineales, embeddings y `lm_head`; escalas, sesgos y normas en `bfloat16`; group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), tamano del repo 4,2 GB |
| Libreria | `mlx-lm` |
| Modelo base | `mistralai/Mistral-7B-Instruct-v0.3` |
| Descargas / likes | 473 descargas, 2 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo base, Mistral-7B-Instruct-v0.3, es un transformer decoder-only de 7.240 millones de parametros con atencion de ventana deslizante, grouped-query attention (GQA) y una ventana de contexto de 32.768 tokens. La model card de esta ficha no detalla los datos de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la documentacion original de Mistral AI, no a esta cuantizacion.

La innovacion tecnica de esta publicacion es la cuantizacion mixta 4/6 bits con optimizacion de segundo orden por capas (OBS, Optimal Brain Surgeon) en dos pasadas, aplicada sobre 192 secuencias de texto de 1024 tokens e incluyendo `lm_head`. Se usan escalas, sesgos y normas en `bfloat16` y un group size de 64. El proceso retiene el tokenizer y la plantilla de chat originales, de modo que el comportamiento conversacional del modelo base se preserva en la medida en que lo permite la cuantizacion. La comparativa de precision frente al BF16 de referencia se presenta en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat de Mistral.
- Razonamiento y generacion de codigo, heredados del modelo base Instruct v0.3.
- Capacidades matematicas y de resolucion de problemas de nivel medio, propias del modelo base.
- Soporte de tool calling / function calling: no detallado en la model card de esta cuantizacion; depende del modelo base y del template de chat.
- Soporte de agentes y razonamiento multi-paso: no detallado en la model card; depende del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada (el modelo base soporta varios idiomas, pero esta ficha no lo documenta).
- Capacidad especial: cuantizacion mixta 4/6 bits optimizada para MLX en Apple Silicon, con precision medida frente al BF16 de referencia.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx-lm` en un equipo Apple Silicon para conversaciones multi-turno con la plantilla de chat original, aprovechando los 32.768 tokens de contexto del modelo base.
- Generacion de codigo en local: usar el modelo como asistente de programacion en un flujo de desarrollo sobre macOS, sin depender de la nube, gracias a su tamano de 4,20 GB.
- Prototipado de aplicaciones NLP en Apple Silicon: validar pipelines de generacion de texto y chat antes de pasar a un modelo mayor o a un despliegue en servidor.
- Educacion e investigacion: experimentar con cuantizacion mixta y comparar la fidelidad de la cuantizacion frente al BF16 de referencia usando los datos de KL y top-1 publicados.
- Procesamiento de documentos con contexto largo: resumir o extraer informacion de documentos de hasta 32.768 tokens en un portatil con Apple Silicon.
- Evaluacion de calidad de cuantizaciones: usar el modelo como caso de estudio para medir el impacto de la cuantizacion 4/6 bits en tareas de generacion, comparando con las variantes 3, 6 y 8 bits del mismo autor.
- Despliegue en entornos con recursos limitados: servir el modelo en un Mac mini o MacBook para tareas de generacion de texto de baja concurrencia.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad frente al modelo BF16 de referencia (`mistralai/Mistral-7B-Instruct-v0.3@c170c708`), medida con WikiText-2 (80 chunks de 512 tokens) y texto held-out (40 chunks de 512 tokens), con BOS token 1 por chunk. Se muestran las variantes del mismo autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 4,20 GB | 0,021049 | 93,50 % | 0,025143 | 93,57 % |
| Xylolabs MLX 8-bit | 7,701360 GB | 0,000540 | 98,603 % | 0,000732 | 98,647 % |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90 % | 0,002579 | 97,77 % |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45 % | 0,133357 | 84,07 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla anterior mide fidelidad de la cuantizacion, no rendimiento en tareas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 4,20 GB; se necesita memoria adicional para el contexto y el runtime de MLX (estimacion orientativa de 5-6 GB en total para contexto moderado).
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada; el modelo esta disenado para el framework MLX de Apple.
- GPU consumer: no es un modelo para GPU NVIDIA/AMD en su formato actual; para esas plataformas existe la variante GGUF del mismo autor.
- Opciones de despliegue: `mlx-lm` (requiere `mlx-lm==0.32.2` segun la model card), con el comando `mlx_lm.generate --model Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit --prompt "..."`. Para otras plataformas, la variante GGUF (llama.cpp, Ollama, etc.).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7,24 B | 32.768 | 4,20 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7,24 B | 32.768 | 7,70 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 7,24 B | 32.768 | 5,96 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,24 B | 32.768 | no disponible | Apache 2.0 | GGUF (llama.cpp, Ollama) |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16 original) | 7,24 B | 32.768 | no disponible | Apache 2.0 | Transformers, safetensors |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de terceros. La variante 4-bit ofrece el mejor compromiso entre tamano (4,20 GB) y fidelidad (93,50 % top-1 en WikiText-2) dentro de la familia Xylolabs, con una perdida de fidelidad notablemente menor que la 3-bit y un tamano muy inferior a la 8-bit.

## Limitaciones y advertencias

- La cuantizacion 4/6 bits introduce degradacion medible: el acuerdo top-1 con el BF16 de referencia es del 93,50 % en WikiText-2 y del 93,57 % en held-out, con KL de 0,021 y 0,025 respectivamente. No es equivalente al modelo original.
- Riesgo de alucinacion: inherente al modelo base Mistral-7B-Instruct-v0.3; la cuantizacion puede amplificarlo en tareas sensibles a la precision.
- Idiomas soportados: no documentados en esta ficha; no se garantiza el rendimiento multilingue del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar `LICENSE` y `NOTICE` del repositorio.
- Compatibilidad: el formato MLX solo es utilizable en Apple Silicon con `mlx-lm`; para otras plataformas hay que usar la variante GGUF del mismo autor.
- Tool calling y comportamiento de agentes: no verificados en esta cuantizacion; conviene validarlos antes de usarlos en produccion.
- El recuento de parametros del modelo base (7,24 B) procede de la documentacion de Mistral AI, no de la model card de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
