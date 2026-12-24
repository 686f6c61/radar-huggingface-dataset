# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen
Qwen3-8B-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen/Qwen3-8B, publicada por Xylolabs en formato MLX affine para ejecucion en Apple Silicon. El modelo base es un transformer denso causal de 8.2B de parametros (6.95B sin embeddings) desarrollado por Qwen (Alibaba), con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana nativa de 32.768 tokens, ampliable a 131.072 con YaRN.

La version cuantizada ocupa 4.419 GB (4.32 bits por peso efectivos) y se ha generado con tecnicas OBS/GPTQ sobre el commit fijado b968826d9c46 del modelo original. Es relevante para desarrolladores que trabajan en Mac con memoria unificada limitada, ya que permite ejecutar un modelo de 8B en 3 bits sin salir del ecosistema MLX. La cuantizacion es mixta: MLP en 3 bits, embeddings y cabeza LM en 6 bits, capas sensibles de atencion en 4/3 bits y RMSNorms en BF16, lo que sacrifica algo de fidelidad (KL en WikiText-2 de 0.115 frente a 0.0006 del 8-bit) a cambio de reducir el peso a la mitad respecto a la version de 8 bits.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (GQA, 36 capas, 32 cabezas Q y 8 KV), cuantizado en MLX affine |
| Parametros totales | 8.2B en el modelo base (6.95B sin embeddings); repo cuantizado de 4.419 GB con 4.32 bpw |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine de 3 bits con grupo 64 (OBS/GPTQ), mapa mixto 3/4/6 bits y BF16 para RMSNorms |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun el modelo base; sin lista explicita en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), un unico `model.safetensors` |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal denso con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor) y 36 capas. El modelo base Qwen3-8B se entreno en dos fases (pretraining y post-training) por parte de Qwen; la model card no detalla el numero exacto de tokens ni la composicion del dataset. Qwen3 destaca por soportar conmutacion entre modo thinking y modo non-thinking dentro del mismo modelo, y por mejoras en razonamiento, seguimiento de instrucciones, codigo y capacidades de agente. La cuantizacion de Xylolabs aplica cuantizacion affine con optimizacion tipo GPTQ (OBS) y una precision diferenciada por grupo de capas: 3 bits en las proyecciones MLP (gate/up/down_proj), 4 o 3 bits en atencion y capas tempranas/tardias sensibles, 6 bits en embeddings y LM head, y BF16 en las RMSNorm. No se menciona entrenamiento adicional ni destilacion por parte de Xylolabs: se trata de una cuantizacion post-entrenamiento del modelo original.

## Capacidades
- Generacion de texto conversacional y seguimiento de instrucciones multi-turno.
- Razonamiento aritmetico y logico (modo thinking activable) y resolucion de problemas paso a paso.
- Generacion de codigo y comprension de lenguajes de programacion.
- Soporte de function calling / tool calling y uso de agentes con razonamiento multi-paso, segun el modelo base.
- Capacidad multilingue (mas de 100 idiomas y dialectos en el modelo base).
- Modo thinking y non-thinking conmutables dentro del mismo modelo (etiquetas think en el prompt).
- Vision y audio: no disponibles en esta version; el modelo es solo texto.

## Casos de uso
- Asistente de escritorio en macOS: ejecucion local mediante `mlx-lm` con 4.4 GB de peso, aprovechando la memoria unificada de Apple Silicon para conversaciones privadas sin conexion.
- Generacion de codigo en local: el modelo puede autocompletar funciones y explicar codigo en un editor integrado con `mlx_lm.generate` o scripts Python de MLX.
- Atencion al cliente offline o de bajo recurso: conversaciones multi-turno con contexto de 32.768 tokens y funcion de agente sobre herramientas locales.
- Prototipado de agentes en Mac: con soporte de tool calling y modo thinking, permite construir flujos multi-paso (busqueda, calculo, llamadas a API) antes de moverlos a produccion en servidor.
- Extraccion y resumen de documentos largos: gracias a la ventana de 32K nativa (ampliable con YaRN) se pueden resumir informes o contratos sin troceado agresivo.
- Traduccion y tareas multilingues en dispositivos: el modelo base cubre mas de 100 idiomas, util para herramientas internas de traduccion o asistencia en idiomas minoritarios.
- Evaluacion comparativa de cuantizaciones: con KL y top-1 agreement publicados, sirve como referencia para decidir entre 3, 4, 6 u 8 bits segun memoria disponible.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad del proceso de cuantizacion respecto a `Qwen/Qwen3-8B` en BF16 (step=1024), no benchmarks estandar de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El modelo base Qwen3-8B tiene resultados publicados en el blog y la documentacion de Qwen, pero no se reproducen aqui.

## Requisitos de hardware
- VRAM / memoria unificada estimada: alrededor de 4.4 GB solo para los pesos; con overhead de contexto y buffers, se recomienda disponer de 6-8 GB libres en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada; el modelo usa MLX, no CUDA). No esta pensado para GPUs NVIDIA.
- Cabe en equipos consumer: si, en MacBook Air/Pro y Mac mini con 8 GB o mas de memoria unificada, aunque 8 GB sera justo en contextos largos.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API Python de MLX). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan GGUF, safetensors PyTorch o formatos propios.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Libreria requerida: `pip install -U mlx-lm`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Libreria | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8.2B | 32K nativos (131K con YaRN) | 3-bit MLX mixto | MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32K nativos (131K con YaRN) | 4-bit MLX | MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-8bit | 8.2B | 32K nativos (131K con YaRN) | 8-bit MLX | MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32K nativos (131K con YaRN) | BF16 | transformers | Apache 2.0 | Hugging Face |

La alternativa directa son las otras cuantizaciones del propio autor (4, 6 y 8 bits) y el modelo original en BF16. No se dispone de datos de comparativas con cuantizaciones GGUF de terceros dentro de la informacion proporcionada, aunque el autor menciona que BENCHMARKS.md incluye una comparacion con competidores de la comunidad y baselines RTN.

## Limitaciones y advertencias
- Perdida de fidelidad notable: KL de 0.115 en WikiText-2 y 87.94% de acuerdo top-1 frente a BF16, muy superior a los 0.051 de la version 4-bit. Esperables errores en tareas que dependen de precision fina.
- Sesgos: no se documentan sesgos especificos del modelo cuantizado; hereda los del modelo base, no detallados en la model card.
- Riesgo de alucinacion: presente en el modelo base; la cuantizacion a 3 bits puede incrementarlo en tareas de razonamiento largo.
- Idiomas: la model card no incluye la lista exacta de idiomas soportados; el modelo base afirma mas de 100, pero no se garantiza que el rendimiento en idiomas poco representados sobreviva intacto a 3 bits.
- Compatibilidad de licencia: Apache 2.0 permite uso comercial; hay que respetar los terminos del modelo base Qwen3-8B, tambien Apache 2.0.
- Entorno: solo funciona con MLX en Apple Silicon; no se puede desplegar en servidores Linux con GPU NVIDIA sin reconvertir los pesos.
- La model card original de Qwen pide `transformers >= 4.51.0`; con versiones anteriores aparece un `KeyError: 'qwen3'`.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar; el tamano real del repo cuantizado es 4.4 GB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Versiones MLX alternativas:
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat web de Qwen: https://chat.qwen.ai/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers citados en las etiquetas: arxiv:2309.00071 y arxiv:2505.09388
