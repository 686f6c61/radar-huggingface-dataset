# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-8bit es una conversion cuantizada a 8 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con la libreria MLX de Apple (mlx-lm). Se trata de un modelo de generacion de texto y conversacion, de arquitectura Qwen3.5 segun las etiquetas del repositorio, con un tamano de repositorio de 28,6 GB, lo que corresponde a los pesos en formato safetensors cuantizados a 8 bits. La conversion es solo de texto: la model card indica explicitamente que se han omitido la torre de vision y la capa MTP del modelo base.

El modelo resulta relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan ejecutar un modelo de 27B de parametros con cuantizacion de alta fidelidad. Segun los datos de la model card, la version 8-bit mantiene una divergencia KL media de 0,000384 frente a los pesos BF16 del modelo original en WikiText-2, con una tasa de acuerdo top-1 del 99,186%, lo que la situa como la opcion de mayor precision dentro de la familia de cuantizaciones publicadas por Xylolabs.

La ficha se limita a los datos disponibles en el repositorio y la model card; no se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5), conversion MLX solo texto |
| Parametros totales | 27B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien 6-bit, 4-bit, 3-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, etiquetado en el repositorio con la arquitectura qwen3_5. La model card de esta conversion no describe la arquitectura interna ni los datos de entrenamiento del modelo original; unicamente indica que se ha convertido a MLX para mlx-lm y que se han omitido la torre de vision y la capa MTP (multi-token prediction) del modelo base, por lo que la variante resultante es exclusivamente de texto.

La conversion aplica cuantizacion a 8 bits sobre los pesos BF16 originales. Xylolabs publica una tabla comparativa de fidelidad frente a BF16 para cinco cuantizaciones; la 8-bit es la que menor divergencia KL presenta en las tres metricas evaluadas (WikiText-2, chat y held-out). No se dispone de informacion sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Modo de razonamiento activado por defecto: la model card indica que el modelo "piensa" por defecto y que puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate` para responder directamente.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision: no incluida; la torre de vision del modelo base se ha omitido en esta conversion.
- Prediccion multi-token (MTP): no incluida; la capa MTP del modelo base se ha omitido.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX y la libreria mlx-lm permiten cargar el modelo directamente en equipos con memoria unificada, sin necesidad de GPU dedicada, usando `mlx_lm.generate` o `mlx_lm.chat`.
- Asistente conversacional de alta fidelidad: la cuantizacion 8-bit mantiene un acuerdo top-1 del 99,294% con BF16 en el conjunto de chat, por lo que es adecuada para aplicaciones donde la calidad de respuesta prima sobre el ahorro de memoria.
- Razonamiento con modo thinking: el modelo activa por defecto el modo de razonamiento, util para tareas que requieren cadenas de pensamiento antes de responder; puede desactivarse cuando se prioriza la latencia.
- Prototipado e investigacion en entornos Apple: al ser una conversion MLX nativa, facilita experimentos con un modelo de 27B en portatiles y estaciones de trabajo Mac sin infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, lo que permite elegir el equilibrio entre tamano (28,6 GB en 8-bit frente a 15,1 GB en 4-bit) y fidelidad.
- Despliegue en pipelines de generacion de texto: compatible con la API de mlx-lm para generacion por lotes y scripts, adecuado para tareas de resumen, redaccion o extraccion sobre texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| Xylolabs MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Xylolabs MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| Xylolabs MLX 3-bit | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 28,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 8-bit, mas margen para la cache KV y el contexto.
- GPU recomendadas: al ser un formato MLX, esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 32 GB o superior). No esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con al menos 32 GB de memoria unificada. En GPUs NVIDIA consumer no es el formato adecuado (para ello el autor publica la variante GGUF Q4_K_M de 16,6 GB).
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B | no disponible | MLX safetensors | 28,6 GB | Apache 2.0 | 99,186% top-1 vs BF16 |
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B | no disponible | MLX safetensors | 21,9 GB | Apache 2.0 | 97,304% top-1 vs BF16 |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B | no disponible | MLX safetensors | 15,1 GB | Apache 2.0 | 92,245% top-1 vs BF16 |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B | no disponible | GGUF | 16,6 GB | Apache 2.0 | 96,123% top-1 vs BF16; para llama.cpp/Ollama |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | no disponible | Apache 2.0 | Modelo original con vision y MTP |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La conversion es solo texto: no incluye la torre de vision ni la capa MTP del modelo base, por lo que no puede procesar imagenes ni aprovechar la prediccion multi-token.
- El modelo piensa por defecto, lo que incrementa la latencia y el consumo de tokens de salida; es necesario desactivar el modo thinking explicitamente si se quiere respuesta directa.
- No hay informacion sobre idiomas soportados; no se puede asumir un rendimiento multilingue concreto.
- No hay resultados de benchmarks estandar publicados, solo metricas de fidelidad de cuantizacion frente a BF16.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los riesgos habituales de un modelo de lenguaje de 27B.
- Requiere hardware Apple Silicon con al menos 32 GB de memoria unificada para la variante 8-bit; en equipos con menos memoria habria que usar las variantes 6-bit, 4-bit o 3-bit.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE que menciona el autor.
- El recuento de parametros (27B) procede del nombre del modelo base y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
