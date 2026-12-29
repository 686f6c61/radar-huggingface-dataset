# Xylolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en pesos con activaciones de 16 bits, W4A16) del modelo Qwen3.6-35B-A3B de Qwen. La ficha corresponde al checkpoint cuantizado publicado por Xylolabs, orientado a inferencia con vLLM, y conserva la arquitectura MoE del modelo original, con un pipeline declarado de image-text-to-text.

El principal atractivo del checkpoint es el equilibrio entre tamano y fidelidad numerica: ocupa 23.424 GB en disco y reporta una divergencia KL media de 0.0366 frente a los 0.0456 de la publicacion de NVIDIA al mismo tamano, segun los datos de la model card. Esto permite servir un modelo MoE multimodal en una unica GPU H200 o, con margen, en una GPU de 32 GB para contextos de 32K.

Su relevancia actual radica en la eficiencia de despliegue: es un checkpoint listo para vLLM con configuracion recomendada de W4A16, pensado para entornos donde el presupuesto de VRAM es restrictivo pero se requiere una ventana de contexto amplia y capacidades multimodales. El modelo base declara licencia Apache 2.0 y el checkpoint mantiene la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag de arquitectura `qwen3_5_moe` en la model card; no se detalla el numero de capas ni de expertos) |
| Parametros totales | No disponible en la model card (el identificador indica 35B; el recuento de parametros del repo es sin verificar) |
| Parametros activos | No disponible en la model card (el identificador indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | 32768 tokens en la configuracion de ejemplo de vLLM (`--max-model-len 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16), con tags fp8 y modelopt; formato 8-bit/4-bit segun el fabricante |
| Idiomas soportados | No disponible en la model card (la evaluacion de fidelidad menciona texto multilingue y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen3.6 con capacidades de vision y texto (pipeline image-text-to-text). El proceso de cuantizacion emplea NVFP4 con esquema W4A16: los pesos se almacenan en 4 bits con escalas de bloque en formato FP8 (tag modelopt), mientras que las activaciones se ejecutan en 16 bits. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la model card del checkpoint; esos detalles corresponderian al modelo base, que no se incluye en la informacion proporcionada.

La innovacion tecnica destacable es el metodo de cuantizacion de Xylolabs, que reduce la divergencia KL media hasta 0.0366 (frente a 0.0456 de NVIDIA a igual tamano de 23.424 GB) y mantiene un acuerdo top-1 del 92.6% en WikiText-2, 93.7% en chat y 92.7% en un conjunto reservado multilingue y de codigo. El ejemplo de servicio se valida con vLLM 0.35.0 sobre una unica GPU NVIDIA H200.

## Capacidades

- Generacion de texto conversacional, con soporte multilingue segun las evaluaciones de fidelidad del fabricante.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text): el modelo acepta imagenes como entrada, aunque no se detallan tareas concretas de vision en la ficha.
- Razonamiento y codigo: los benchmarks de fidelidad incluyen codigo y texto multilingue, lo que sugiere capacidad de generacion de codigo, aunque no se publican puntuaciones de HumanEval ni similares.
- No se confirma en la informacion disponible si el checkpoint conserva tool calling, function calling, modo thinking o capacidades de agente; el tag `conversational` indica uso conversacional.
- Compatibilidad con endpoints y despliegue en vLLM (tag `endpoints_compatible`).

## Casos de uso

- Servicio de inferencia en produccion con vLLM: el checkpoint esta empaquetado para vLLM y la configuracion recomendada (`--max-model-len 32768 --max-num-seqs 64`) permite atender hasta 64 secuencias concurrentes con 32K de contexto sobre una unica GPU.
- Despliegue en GPU de 32 GB: al ocupar 23.424 GB en pesos y aproximadamente 0.7 GB de cache para un contexto de 32K, el modelo cabe con margen en GPUs de 32 GB, lo que reduce el coste frente a alternativas de mayor tamano en BF16.
- Asistente de codigo en entornos multi-turno: el modelo conserva la calidad de probabilidades del base con un acuerdo top-1 del 93.7% en chat, adecuado para asistentes de programacion con conversaciones largas al amparo de la ventana de 32K.
- Aplicaciones de analisis de imagen y texto: el pipeline image-text-to-text permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o preguntas sobre imagenes, sin necesidad de un modelo de vision separado.
- RAG de gran contexto: la combinacion de 32K tokens, cuantizacion de 4 bits y un MoE con apenas activaciones parciales permite indexar documentos extensos y generar respuestas en una unica pasada.
- Evaluacion e investigacion en cuantizacion: el checkpoint es util como referencia reproducible del metodo de cuantizacion de Xylolabs, con metricas de KL y top-1 publicadas y comparables frente a otros publicadores.
- Entornos con presupuesto de memoria restringido y GPU consumer de gama alta: con 23.4 GB de pesos, cabe en tarjetas de 32 GB como la RTX 5090 (si se dispone de CUDA y soporte NVFP4 en la pila de software).

## Benchmarks y rendimiento

| Checkpoint | Tamano | Mean KL | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 23.424 GB | 0.0366 | 0.0261 | 92.6% | 0.0403 | 93.7% | 0.0433 | 92.7% |

La comparacion con NVIDIA al mismo tamano (0.0456 de KL media) se cita en la model card, pero los datos completos de otros publicadores remiten a BENCHMARKS.md. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 23.424 GB de pesos mas 0.7 GB de cache para un contexto de 32K; con buffers de vLLM, planificar como minimo una GPU de 32 GB.
- GPU recomendadas: una unica NVIDIA H200 para la configuracion de ejemplo (vLLM 0.35.0); validado por el fabricante, no se han publicado pruebas en otras GPU.
- GPU consumer: cabe en tarjetas de 32 GB (por ejemplo, RTX 5090) siempre que la pila de software soporte NVFP4; no se confirma funcionamiento en GPUs de 24 GB.
- Opciones de despliegue: vLLM (recomendado, con `vllm serve` y modo W4A16); no se menciona soporte de llama.cpp, Ollama ni TGI en la ficha.
- Latencia y throughput: no disponibles; solo se indica la configuracion de referencia `--max-num-seqs 64` sobre H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NVFP4 | 35B totales (A3B) segun el nombre; no verificado | 32768 en la config de ejemplo | NVFP4 (W4A16) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales (A3B) segun el nombre; no verificado | No disponible | BF16 y otras del repositorio base | Apache 2.0 | Hugging Face |
| Publicacion NVFP4 de NVIDIA (referencia citada) | 35B totales (A3B) | No disponible | NVFP4 | No disponible en la informacion | No disponible |

No hay informacion suficiente para comparar con alternativas de otras familias (por ejemplo, Llama o Mistral cuantizados): no disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion numerica inherente: la fidelidad top-1 del 92.6% en WikiText-2 implica que aproximadamente un 7.4% de predicciones de token difieren del modelo BF16, lo que puede afectar a tareas sensibles a la precision.
- No se han publicado evaluaciones de sesgos, seguridad ni razonamiento en tareas estandar; el riesgo de alucinacion del modelo cuantizado no esta cuantificado.
- El modelo solo se ha validado en una unica GPU H200 con vLLM 0.35.0; no hay confirmacion de estabilidad en otras GPU ni en otros motores de inferencia.
- El recuento de parametros, el numero de expertos activos y la ventana de contexto nativa no estan documentados en la model card; los datos del nombre (35B-A3B) no deben considerarse verificados.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de la model card remite a un NOTICE adicional que conviene revisar antes de produccion.
- Los datos de comparacion frente a NVIDIA son afirmaciones del publicador del checkpoint y remiten a un archivo externo no incluido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de fidelidad (Mean KL): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de fidelidad (Top-1): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/resolve/main/accuracy-top1-dark.png
- Archivo BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/NOTICE
