# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su ejecucion en hardware Apple Silicon. El modelo base es un transformer causal de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal) y Gated Attention, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

La cuantizacion emplea OBS/GPTQ con group_size=64 y un promedio efectivo de 6,51 bits por peso, produciendo un checkpoint de 21,856 GB repartido en cinco ficheros safetensors. El encoder de vision y la cabeza MTP del modelo original quedan excluidos, por lo que esta variante es solo de texto. La relevancia actual reside en que permite ejecutar un modelo de 27B con contexto de cientos de miles de tokens en equipos Apple con memoria unificada moderada, manteniendo una fidelidad del 97,56 % de top-1 en WikiText-2 respecto a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 bloques de (3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base); tamano del repo cuantizado: 21,856 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6 bits MLX (OBS/GPTQ, group_size=64, 6,51 bits/peso efectivos); embed_tokens y lm_head en 8 bits affine g64; normas en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards: model-00001-of-00005 a model-00005-of-00005 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida con dimension oculta de 5120, embedding de 248.320 tokens (padded), 64 capas y FFN con dimension intermedia de 17408. El layout alterna capas Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) con capas Gated Attention clasica (24 cabezas Q, 4 KV, dimension 256, RoPE de 64). Incorpora una cabeza MTP entrenada con multi-step, aunque esta queda excluida en la cuantizacion de Xylolabs.

El modelo base ha pasado por pre-entrenamiento y post-entrenamiento, con enfasis declarado en codigo agentico y razonamiento a nivel de repositorio. La cuantizacion de Xylolabs aplica OBS/GPTQ sobre los pesos del checkpoint `1cda14dd71a3` con group_size=64, midiendo la degradacion frente a la referencia BF16 con step=1024. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y codigo agentico, con enfasis del modelo base en flujos frontend y razonamiento a nivel de repositorio.
- Contexto muy largo: 262.144 tokens nativos, extensible a 1.010.000.
- Thinking preservation: opcion del modelo base para retener contexto de razonamiento de mensajes historicos en desarrollo iterativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no disponible en esta variante (el encoder de vision fue excluido de la cuantizacion).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita, aunque el modelo base se presenta orientado a codigo agentico.

## Casos de uso

- Desarrollo de codigo agentico en local sobre Apple Silicon: el modelo puede ejecutarse con mlx-lm en un Mac con memoria unificada suficiente y aprovechar el contexto de 262.144 tokens para razonar sobre repositorios completos sin fragmentar el prompt.
- Asistente de programacion con contexto de repositorio: la ventana extensible hasta 1.010.000 tokens permite incluir arboles de ficheros, diffs y documentacion en una sola peticion para tareas de refactorizacion o revision.
- Generacion de texto y chat general en local: el checkpoint de 21,856 GB cabe en equipos Apple con 32 GB o mas de memoria unificada, ofreciendo una alternativa sin dependencia de la nube.
- Analisis de documentos largos: informes, libros tecnicos o expedientes de cientos de miles de tokens pueden procesarse en una unica pasada gracias al contexto nativo.
- Prototipado de agentes conversacionales multi-turno: la opcion de thinking preservation del modelo base facilita mantener el hilo de razonamiento entre turnos en sesiones de desarrollo iterativo.
- Evaluacion de cuantizaciones frente a BF16: el repo publica metricas KL y top-1 frente a la referencia, lo que permite usar este checkpoint como punto de comparacion en estudios de compresion de modelos.
- Despliegue en entornos con restricciones de memoria: al reducir el checkpoint a 21,856 GB frente a los ~54 GB de BF16, viabiliza la inferencia en estaciones de trabajo Apple sin GPU dedicada.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia Qwen/Qwen3.6-27B BF16 (step=1024), publicadas por el autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada. El modelo base remite a una figura de benchmarks en su blog, sin cifras textuales en la model card proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 21,856 GB en disco; en ejecucion hay que sumar el overhead de MLX y la cache KV, que crece con la longitud de contexto. Con 32 GB de memoria unificada es viable para contextos moderados; para contextos muy largos se recomienda 64 GB o mas.
- GPU recomendadas: hardware Apple Silicon (series M con memoria unificada). El formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; en Apple Silicon cabe en equipos de 32 GB o superiores.
- Opciones de despliegue: mlx-lm (libreria declarada en el repo); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta variante cuantizada en MLX esta orientada a mlx-lm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | 262.144 (ext. 1.010.000) | MLX 6-bit, 21,856 GB | Apache 2.0 | Hugging Face (249 descargas) |
| Xylolabs/Qwen3.6-27B-MLX-8-bit | 27B | 262.144 (ext. 1.010.000) | MLX 8-bit, 28,580 GB | Apache 2.0 | Mismo autor |
| Xylolabs/Qwen3.6-27B-MLX-4-bit | 27B | 262.144 (ext. 1.010.000) | MLX 4-bit, 15,495 GB | Apache 2.0 | Mismo autor |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 (ext. 1.010.000) | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (Gemma4-31B, Qwen3.5-27B, Claude 4.5 Opus) aparece en la figura de benchmarks del modelo base, pero sin cifras textuales en la informacion disponible; por tanto, no se incluyen valores numericos.

## Limitaciones y advertencias

- Esta variante excluye el encoder de vision y la cabeza MTP del modelo base: no soporta entrada de imagenes ni las ventajas de la cabeza MTP.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin conversion.
- La cuantizacion de 6 bits introduce una degradacion medible: KL de 0,005205 en WikiText-2 y top-1 del 97,56 % frente al BF16, aceptable pero no identica a la referencia.
- Los idiomas soportados no estan declarados en la informacion disponible; no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.6-27B y de la herramienta de cuantizacion empleada.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- No hay datos publicados de tool calling, function calling ni capacidades de agente para esta variante concreta.
- El numero de descargas (249) y likes (0) indica una adopcion limitada; no hay evidencia comunitaria extensa de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit/blob/main/BENCHMARKS.md
