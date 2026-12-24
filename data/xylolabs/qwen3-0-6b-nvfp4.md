# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3-0.6B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 0,6B parametros en formato NVFP4 (grupo-16 FP4 E2M1, W4A16) obtenido mediante cuantizacion OBS/GPTQ sobre las 28 capas del decoder, manteniendo embeddings, normas y `lm_head` en BF16. El resultado ocupa 0,56 GB y esta pensado para servirse en vLLM con el backend `modelopt_fp4`.

Su relevancia actual reside en que permite ejecutar un modelo de la familia Qwen3 (con modo razonamiento) en hardware NVIDIA Blackwell/Hopper con un consumo de memoria muy reducido y una perdida de calidad medida y documentada: divergencia KL media de 0,0910 frente al BF16 y una coincidencia top-1 del 85,10% sobre ventanas de 512 tokens. El autor publica curvas de precision frente a tamano de archivo, lo que facilita elegir el compromiso entre rendimiento y memoria en despliegues de borde o en GPU de consumo con soporte FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas; pesos cuantizados en NVFP4 (W4A16) con embeddings, normas y `lm_head` en BF16 |
| Parametros totales | Modelo base Qwen3-0.6B (0,6B); recuento de parametros del checkpoint cuantizado no disponible (el recuento de Hugging Face no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (group-16 FP4 E2M1, W4A16) mediante ModelOpt; el autor menciona tambien variantes con activaciones de 4 bits y otros cuants en BENCHMARKS.md |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,6 GB de repo; archivo de pesos de 0,56 GB); compatible con `transformers` y `text-generation-inference` segun tags |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-0.6B en la revision `c1899de289a04d12100db370d81485cdf75e47ca`. La cuantizacion se aplica a las 28 capas del decoder con NVFP4 en formato group-16 FP4 E2M1 (pesos de 4 bits, activaciones en 16 bits, W4A16) usando OBS/GPTQ implementado con ModelOpt. Las capas de embedding, las normalizaciones y la `lm_head` se mantienen en BF16 para no degradar la entrada y la proyeccion de salida. El autor indica que la version del 22 de diciembre de 2026 comparte una unica escala entre las capas que vLLM fusiona y que los archivos no incluyen escalas de activacion.

No hay informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada; se remite a la model card de Qwen/Qwen3-0.6B. La innovacion tecnica principal de este checkpoint es la propia cuantizacion FP4 de grano fino (grupo de 16) orientada al kernel `modelopt_fp4` de vLLM en GPUs NVIDIA con soporte NVFP4, junto con la publicacion de metricas de fidelidad (KL y acuerdo top-1) para distintas variantes de precision y tamano.

## Capacidades

- Generacion de texto conversacional en `pipeline: text-generation` (tags `conversational`, `text-generation`).
- Razonamiento con modo "thinking": las pruebas del autor en preguntas de cultura y aritmetica se realizan con thinking desactivado, lo que implica que el modelo base habilita un modo de razonamiento con etiquetas think.
- Respuesta a preguntas factuales y aritmetica basica: 50 respuestas correctas de 60 preguntas cortas, tanto en NVFP4 como en BF16.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` segun los tags de Hugging Face.
- Soporte de tool calling / function calling y capacidades de agente: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Despliegue en vLLM de bajo consumo: con `vllm serve Xylolabs/Qwen3-0.6B-NVFP4 --quantization modelopt_fp4` se obtiene un endpoint OpenAI-compatible de 0,56 GB de pesos, util para servir respuestas cortas en entornos con memoria limitada.
- Prototipado de agentes y pipelines de razonamiento ligero: el modelo base Qwen3-0.6B incluye modo thinking, por lo que puede usarse para tareas cortas de planificacion o clasificacion antes de escalar a modelos mayores, verificando antes si el tool calling del modelo base es suficiente para el caso.
- Evaluacion comparativa de cuantizacion: al publicar KL y acuerdo top-1 frente a BF16, el checkpoint sirve como referencia para validar el impacto de FP4 en otros modelos de la misma familia Qwen3.
- Clasificacion, extraccion y resumen de textos cortos en backend: tareas de baja latencia y poca memoria donde la perdida de calidad medida (KL medio 0,0910, top-1 85,10%) es aceptable.
- Demos educativas y notebooks en GPU de consumo o workstation: al ocupar 0,56 GB, el modelo cabe junto a otros procesos en GPUs NVIDIA modernas, aunque el kernel `modelopt_fp4` de vLLM exige hardware con soporte NVFP4 (H200, DGX Spark en las pruebas del autor).
- Servicios de generacion masiva con requisitos de latencia: el formato W4A16 reduce el ancho de banda de lectura de pesos, aunque el usuario debe medir throughput real en su GPU objetivo, ya que no hay cifras publicadas.

## Benchmarks y rendimiento

Tabla de fidelidad respecto a BF16 publicada por el autor (80 ventanas WikiText-2, 39 de chat y 40 de held-out, 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,56 GB | 0,08205 | 0,09193 | 0,09897 | 0,09098 | 85,10% | 6/7 (BF16: 6/7) |

Perplejidad servida en vLLM:

| Configuracion | GPU | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | solo pesos | 34,5 | 26,8 |
| BF16 | NVIDIA H200 | - | 32,8 | 25,6 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | solo pesos | 34,5 | 26,7 |
| BF16 | NVIDIA DGX Spark | - | 32,7 | 25,6 |

Notas del autor: con activaciones en 4 bits ademas de pesos, la perplejidad en DGX Spark sube a 38,5 y 30,5 en lugar de 34,5 y 26,7. En un conjunto de 60 preguntas cortas de cultura y aritmetica, el checkpoint NVFP4 acierta 50 y el BF16 tambien 50 (DGX Spark, decodificacion greedy, thinking desactivado). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: pesos de 0,56 GB mas activaciones KV y overhead de ejecucion; con contexto largo el consumo de KV cache crece de forma proporcional (longitud de contexto del base no disponible). En BF16 el base pesa aproximadamente el doble.
- GPU probadas por el autor: NVIDIA H200 (servido con vLLM 0.35.0) y NVIDIA DGX Spark para las mediciones de perplejidad.
- Kernel NVFP4: el backend `modelopt_fp4` de vLLM requiere hardware NVIDIA con soporte NVFP4 (Blackwell y posteriores en la practica); en GPU Ampere o Ada no hay kernel nativo, por lo que habria que recurrir a otras variantes de cuantizacion.
- GPU de consumo: al ocupar 0,56 GB cabe en cualquier GPU de consumo NVIDIA en terminos de memoria, pero la ejecucion en FP4 depende del soporte del kernel; en RTX 40/30 el uso de este checkpoint concreto no es el camino recomendado.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`) y `text-generation-inference` segun los tags; tambien es cargable con `transformers` si el runtime soporta NVFP4. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que con activaciones de 4 bits adicionales la perplejidad empeora, lo que sugiere que la ganancia de velocidad viene a costa de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | 0,6B (base) | NVFP4 W4A16 (group-16) | 0,56 GB | Apache 2.0 | Hugging Face, vLLM con `modelopt_fp4` |
| Qwen/Qwen3-0.6B (base) | 0,6B | BF16 | aproximadamente 1,2 GB | Apache 2.0 | Hugging Face, ampliamente soportado |
| Otras variantes cuantizadas de Qwen3-0.6B (por ejemplo 8 bits) | 0,6B | 8-bit (tags de la ficha) | inferior a BF16 | segun autor | segun autor |

No se dispone en la informacion proporcionada de resultados comparativos contra modelos alternativos de la misma categoria (por ejemplo Llama o Gemma de tamano similar); comparativa no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 0,6B parametros, por lo que su fiabilidad en hechos y matematicas es limitada (50/60 en preguntas cortas segun el autor), y la cuantizacion a 4 bits anade una perdida medida (KL medio 0,0910, top-1 85,10%).
- Requisito de hardware: el formato NVFP4/ModelOpt solo se ejecuta de forma nativa en GPUs NVIDIA con soporte NVFP4 y vLLM con backend `modelopt_fp4`; fuera de ese entorno el checkpoint no es utilizable directamente.
- Precision con activaciones en 4 bits: el autor advierte de que usar activaciones de 4 bits aumenta la perplejidad (38,5 y 30,5 en DGX Spark frente a 34,5 y 26,7 con W4A16); no se recomienda esa configuracion si se busca fidelidad.
- Versionado de pesos: la version del 22 de diciembre de 2026 sustituyo los pesos y hace que las capas fusionadas por vLLM compartan escala, sin escalas de activacion en los archivos; versiones anteriores no son equivalentes.
- Licencia: Apache 2.0, sin restricciones conocidas de uso comercial, pero hereda las condiciones y avisos del modelo base Qwen/Qwen3-0.6B.
- Idiomas: no se documenta la cobertura idiomatica; no asumir soporte multilingue en produccion sin validacion previa.
- Contexto: la longitud de contexto no esta indicada en la ficha; verificar en la model card de Qwen3-0.6B antes de disenar casos con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamano: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/accuracy-by-size.csv
