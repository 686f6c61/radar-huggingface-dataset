# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. Se trata de un modelo de lenguaje causal con arquitectura MoE (Mixture of Experts) de 35B parametros totales y 3B activos por token, orientado a generacion de texto y conversacion, con soporte nativo de contexto largo (262.144 tokens, extensible hasta 1.010.000).

La cuantizacion emplea calibracion OBS, GPTQ y reconstruccion por bloques con `group_size=64`, logrando 6,65 bits efectivos por peso y un tamano de 28,795 GB en seis ficheros safetensors. El encoder de vision y la cabeza MTP del modelo base quedan excluidos, por lo que esta version es exclusivamente de texto.

Es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon (MLX) y necesitan desplegar un modelo MoE de gran tamano con una perdida de precision reducida: segun la model card, la cuantizacion de 6 bits mantiene un 97,17 % de top-1 en WikiText-2 y un 98,02 % en chat frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Gated Attention) |
| Parametros totales | 35B (modelo base); recuento sin verificar |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6-bit afín (g64), 6,65 bits efectivos por peso; calibracion OBS + GPTQ + reconstruccion por bloques |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 ficheros, 28,795 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con encoder de vision (aunque este checkpoint lo omite) y una disposicion hibrida de 40 capas: 10 bloques compuestos por 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Gated Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimension 256 y RoPE de 64. La capa MoE tiene 256 expertos con 8 enrutados y 1 compartido, con dimension intermedia de 512. La dimension oculta es 2048 y el vocabulario de embeddings es 248.320 (con padding). El modelo base se entrena en dos etapas (pre-entrenamiento y post-entrenamiento) e incluye una cabeza MTP (multi-token prediction) entrenada en varios pasos.

La cuantizacion de Xylolabs aplica precision diferenciada: `embed_tokens` y `lm_head` en 8-bit afín (g64); `linear_attn`, `self_attn`, `shared_expert` y el `switch_mlp` enrutado de las 40 capas en 6-bit afín (g64, OBS MoE en dos pasadas); y normas y puertas del router MoE en bfloat16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y codigo, con mejoras declaradas en "agentic coding" (flujos de frontend y razonamiento a nivel de repositorio).
- Modo de pensamiento con "thinking preservation": opcion para retener el contexto de razonamiento de mensajes historicos y reducir sobrecarga en desarrollo iterativo (etiquetas think).
- Contexto muy largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Capacidades multilingues: no disponible (no se declaran idiomas en la ficha).
- Vision: no disponible en este checkpoint (el encoder de vision fue excluido de la cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado indirectamente via "agentic coding", sin detalles tecnicos.

## Casos de uso

- Razonamiento sobre repositorios de codigo: con 262.144 tokens de contexto nativo y mejoras en razonamiento a nivel de repositorio, el modelo puede analizar ficheros multiples y proponer cambios coherentes en un unico prompt.
- Desarrollo iterativo con contexto de razonamiento persistente: la opcion de "thinking preservation" permite mantener el hilo de razonamiento entre turnos, reduciendo la repeticion de contexto en sesiones largas de depuracion.
- Asistentes de codigo en local sobre Apple Silicon: al estar en formato MLX y ocupar 28,795 GB, puede ejecutarse en equipos con memoria unificada suficiente sin depender de la nube.
- Procesamiento de documentos extensos: la ventana de hasta 1.010.000 tokens permite resumir, extraer informacion o responder preguntas sobre libros, contratos o bases de codigo completas.
- Generacion de codigo de frontend: el modelo declara mejoras especificas en flujos de frontend, adecuado para generar componentes y maquetacion.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite elegir el equilibrio tamano/precision en funcion del hardware disponible.
- Chat conversacional de proposito general: pipeline de text-generation con soporte conversacional, apto para prototipos de atencion al cliente o asistentes internos.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para Qwen3.6-35B-A3B; la model card del modelo base incluye una imagen de resultados comparativos con Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B, pero los valores numericos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 28,795 GB de pesos en 6 bits, mas overhead de contexto KV y runtime. Con contexto largo, la memoria adicional crece de forma significativa.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (memoria unificada); la model card indica que las metricas se midieron en NVIDIA H200 con `mlx-lm`, pero el despliegue tipico es en Mac con chip M-series.
- Cabe en GPU consumer: en Apple Silicon, depende de la memoria unificada disponible; se necesita al menos ~32 GB de memoria unificada para los pesos, con margen para contexto y overhead.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MLX-6bit (este) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 6-bit | Solo texto; sin encoder de vision ni MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Transformers safetensors | Incluye encoder de vision y MTP; mayor tamano |
| Xylolabs MLX 8-bit (misma familia) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 8-bit | 36,828 GB; mayor fidelidad, mayor tamano |
| Xylolabs MLX 4-bit (misma familia) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 4-bit | 20,722 GB; menor fidelidad (94,53 % top-1 WikiText-2) |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Comparado en la model card del base |
| Gemma4-31B | 31B | no disponible | no disponible | no disponible | Comparado en la model card del base |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | no disponible | no disponible | Comparado en la model card del base |

## Limitaciones y advertencias

- Este checkpoint excluye el encoder de vision y la cabeza MTP: no admite entrada de imagenes ni prediccion multi-token.
- No se declaran idiomas soportados en la ficha; el rendimiento multilingue no esta verificado.
- La cuantizacion de 6 bits introduce una perdida de fidelidad medible (KL de 0,005390 en WikiText-2 frente a BF16), aceptable pero no nula; para tareas sensibles a precision puede requerirse la version 8-bit.
- El recuento de parametros figura como "sin verificar" en los metadatos de Hugging Face; el tamano de pesos (28,795 GB) procede de la model card.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B.
- El despliegue esta orientado a MLX (Apple Silicon); no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama para este checkpoint.
- El contexto extendido hasta 1.010.000 tokens no esta cuantificado en cuanto a degradacion de calidad; el contexto nativo es de 262.144 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
