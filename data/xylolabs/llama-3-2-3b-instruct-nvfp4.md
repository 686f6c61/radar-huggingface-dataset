# Xylolabs/Llama-3.2-3B-Instruct-NVFP4

## Resumen
Llama-3.2-3B-Instruct-NVFP4 es una conversion cuantizada en NVFP4 de meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs para su despliegue en vLLM. Se trata de un modelo de generacion de texto conversacional e instructivo, de 3.21B parametros, derivado del modelo base de Meta con ventana de contexto de 128k tokens. La cuantizacion NVFP4 (descripcion NVIDIA de 4 bits en punto flotante) reduce los pesos a 2.37 GB con un formato optimizado para hardware NVIDIA Blackwell.

El modelo resuelve el problema de servir en produccion un modelo instructivo de 3B parametros en una GPU de 12 GB, manteniendo la fidelidad respecto al modelo BF16 original (KL media de 0.03374 y 91.37% de top-1 agreement). Todas las 196 capas de attention y MLP tienen pesos de 4 bits; las embeddings (que son tambien la capa de salida) permanecen en BF16. Solo la cuantizacion de pesos esta aplicada (W4A16), sin cuantizar activaciones.

Es relevante ahora porque permite ejecutar Llama 3.2 3B en hardware consumer NVIDIA con vLLM, con un formato de pesos preparado para la generacion de tensor cores FP4 de las arquitecturas Blackwell. La model card incluye un quickstart para vLLM, validado en una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.2) con GQA |
| Parametros totales | 3.21B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens (modelo base); cuantizado oficial de Meta: 8k |
| Tipos de cuantizacion | NVFP4 (W4A16): 4 bits en pesos, BF16 en embeddings y capa de salida |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (soportados oficialmente por Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers, vLLM con `--quantization modelopt_fp4`) |

## Arquitectura y entrenamiento
El modelo es una conversion cuantizada del modelo instructivo oficial de Meta, Llama-3.2-3B-Instruct. La arquitectura subyacente es un transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos, entrenado sobre una mezcla de datos publicos online de hasta 9T tokens con corte de conocimiento en diciembre de 2023. El ajuste instructivo original emplea supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF).

La cuantizacion de Xylolabs aplica NVFP4 a las 196 capas de atencion y MLP (pesos de 4 bits), dejando las embeddings y la capa de salida en BF16. El fichero solo redondea los pesos; no hay cuantizacion de activaciones. Segun la model card, con activaciones de 4 bits adicionales la perplejidad en DGX Spark empeoraba de 16.3/27.2 a 16.9/29.5 (WikiText-2/held-out).

## Capacidades
- Generacion de texto en conversacion multi-turno con tono instructivo.
- Razonamiento general y tareas de resumen, preguntas y respuestas.
- Generacion de codigo (el modelo base cubre texto y codigo).
- Capacidades multilingues en los 8 idiomas oficiales de Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y thai.
- Optimizado para casos de dialogo multilingue, incluyendo recuperacion agentica y resumen (segun la model card del modelo base).
- No soporta vision, audio ni tool calling explicitamente documentados en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio (hasta 128k en el modelo base, con limitaciones por memoria de cache) y responder preguntas frecuentes en varios idiomas oficiales.
- Asistentes locales en portatil o workstation: al ocupar 2.37 GB en pesos, puede desplegarse con vLLM en GPUs NVIDIA de 12 GB, sirviendo como asistente personal sin dependencia de la nube.
- Generacion y resumen de texto en produccion: validado en WikiText-2 y ventanas held-out, es adecuado para resumen de documentos largos o generacion de borradores en pipelines off-line.
- Clasificacion y extraccion de informacion estructurada: el comportamiento instructivo de Llama 3.2 3B permite formatear salidas (JSON, listas) para extraccion de entidades o categorizacion.
- Prototipado de agentes y RAG: el modelo base esta orientado a recuperacion agentica y resumen; sirve como modelo ligero para demos de pipelines RAG con contexto de hasta decenas de miles de tokens.
- Generacion de codigo asistida en entornos de desarrollo: util para autocompletar y sugerir snippets en entornos con recursos limitados, siempre que el hardware NVIDIA soporte NVFP4 y vLLM.
- Traduccion y atencion multilingue en comercio electronico: cubre los 8 idiomas oficiales con soporte de conversacion, adecuado para respuestas automatizadas en portales europeos.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad respecto al modelo BF16 (no benchmarks de tarea como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2.37 GB | 0.02592 | 0.03742 | 0.03789 | 0.03374 | 91.37% |

| Motor | Reconstruccion | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 en NVIDIA DGX Spark | solo pesos | 16.3 | 27.2 |
| BF16 en NVIDIA DGX Spark | - | 16.0 | 26.3 |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 2.4 GB; la cache KV para 32K contexto 3.8 GB; los buffers de vLLM se suman aparte. La model card recomienda planificar 12 GB de GPU.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor, vLLM 0.34.0). El formato NVFP4 esta orientado a GPUs NVIDIA Blackwell; no se indica compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, siempre que la GPU NVIDIA soporte NVFP4 y la ejecucion en vLLM; con 12 GB de VRAM es suficiente para 32K de contexto.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --gpu-memory-utilization 0.8`. No se documenta llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-NVFP4 | 3.21B | 128k (base) | NVFP4 W4A16 (2.37 GB) | Llama 3.2 Community | Hugging Face + vLLM |
| meta-llama/Llama-3.2-3B-Instruct | 3.21B | 128k | BF16 safetensors | Llama 3.2 Community | Hugging Face |
| Llama 3.2 Quantized (oficial Meta) | 1B/3B | 8k | cuantizado oficial | Llama 3.2 Community | Hugging Face |

## Limitaciones y advertencias
- Es una cuantizacion derivada; la fidelidad respecto a BF16 no es perfecta (91.37% top-1 agreement, KL media 0.03374). Puede degradar tareas sensibles a precision numerica.
- El fichero solo redondea pesos; con activaciones de 4 bits adicionales la perplejidad empeora (16.9/29.5 frente a 16.3/27.2). Verificar el modo de ejecucion en produccion.
- Requiere hardware NVIDIA compatible con NVFP4 y una version reciente de vLLM (0.34.0 segun la model card). No hay soporte documentado para llama.cpp, Ollama o TGI.
- Riesgo de alucinacion inherente a modelos de 3B; adecuado para tareas asistidas, no para decisiones autonomo-criticas sin revision.
- Licencia Llama 3.2 Community License: no es una licencia permisiva. El uso comercial esta permitido bajo condiciones especificas y Realiza verificacion de cumplimiento de la Acceptable Use Policy y del umbral de usuarios.
- Idiomas: los 8 oficiales tienen soporte declarado; otros idiomas pueden degradar con mayor severidad tras la cuantizacion.
- El contexto real de trabajo con 12 GB de VRAM queda limitado por la cache KV (3.8 GB para 32K), no por la ventana maxima nominal del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- README de Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers citados en tags: arxiv:2204.05149, arxiv:2405.16406
