# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Qwen/Qwen3.6-35B-A3B, un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). El modelo original combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que permite una inferencia mucho mas eficiente que un modelo denso de tamano equivalente. La version cuantizada ocupa 17,435 GB y esta calibrada con OBS, GPTQ y reconstruccion por bloques (group_size=64, 3,82 bits efectivos por peso).

El modelo base integra una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion con compuerta (Gated Attention), junto con 256 expertos por capa (8 enrutados + 1 compartido) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Esta orientado a tareas de codigo agentico, razonamiento en repositorios y conversacion multiturno.

Esta ficha describe la cuantizacion de Xylolabs, pensada para entornos con memoria limitada (Apple Silicon via MLX) donde interesa reducir el peso del modelo a costa de una pequena perdida de precision frente a BF16. Incluye soporte para decodificacion especulativa MTP en oMLX >= 0.8.6rc1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM MoE hibrido (Gated DeltaNet + Gated Attention), 40 capas, hidden dim 2048 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit MLX (3,82 bits efectivos/peso, group_size=64); mapa mixto: embeddings/lm_head 8-bit, atencion/GDN/shared expert 6-bit, expertos enrutados 3-bit, normas y router bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 17,435 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con capas hibridas: 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)`. La Gated DeltaNet emplea atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128; la Gated Attention usa 16 cabezas Q y 2 KV con dimension 256 y RoPE de 64. El bloque MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El vocabulario esta paddeado a 248.320 tokens. El modelo se entreno con MTP (multi-token prediction) en varios pasos, lo que habilita decodificacion especulativa.

La cuantizacion de Xylolabs aplica un esquema de precision mixta: las proyecciones sensibles (atencion, GDN, expertos compartidos, embeddings y lm_head) se mantienen en 6 u 8 bits, mientras que los expertos enrutados del switch_mlp se cuantizan a 3 bits mediante OBS de dos pasadas y reconstruccion por bloques con group_size=64. Las normas y las compuertas del router permanecen en bfloat16. Segun la model card, la cuantizacion se calibro y evaluo en una NVIDIA H200 con mlx-lm frente a BF16 sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto y conversacion multiturno con contexto muy largo (hasta 262K nativos, 1M extendido).
- Razonamiento y codigo agentico, con mejoras declaradas en flujos de frontend y razonamiento a nivel de repositorio.
- Modo de pensamiento con preservacion de contexto de razonamiento historico ("thinking preservation") segun la model card del modelo base.
- Soporte de decodificacion especulativa MTP en oMLX >= 0.8.6rc1.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: el modelo base se describe como "Causal Language Model with Vision Encoder", pero esta cuantizacion es text-only segun la model card.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: con 17,4 GB de pesos en MLX 3-bit, el modelo cabe en Macs con 32 GB de memoria unificada y permite autocompletado y refactorizacion sin depender de la nube.
- Razonamiento sobre repositorios completos: la ventana de 262K tokens permite cargar varios ficheros y contexto de proyecto para tareas de navegacion y edicion de codigo.
- Agentes de desarrollo iterativo: la preservacion de contexto de razonamiento entre turnos reduce el coste de reenviar el historial en bucles de depuracion.
- Atencion al cliente automatizada: la ventana larga y el modo conversacional permiten gestionar hilos multiturno con historial extenso.
- Generacion de documentacion tecnica y resumenes de codigo: el modelo puede procesar ficheros largos y producir resumenes estructurados en una sola pasada.
- Despliegue en entornos con memoria limitada: al ser una cuantizacion de 3 bits, es adecuado para prototipado y evaluacion en portatiles donde la version 4-bit (21,6 GB) o 8-bit (37,7 GB) no caben.
- Decodificacion especulativa en produccion local: con MTP habilitado en oMLX se reduce la latencia de generacion en flujos interactivos.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

Medido en NVIDIA H200 con mlx-lm. La cuantizacion 3-bit reduce el tamano un 53,8 % respecto a la 8-bit, con una caida de top-1 de aproximadamente 6,5 puntos en WikiText-2 y 4,8 puntos en chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,435 GB de pesos en 3-bit; con overhead de contexto y KV cache, se recomienda al menos 24 GB de memoria unificada o VRAM para contextos moderados.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); la evaluacion de precision se realizo en NVIDIA H200 con mlx-lm.
- Cabe en GPU de consumo: en Apple Silicon con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es el formato nativo (requiere conversion a GGUF o uso de vLLM/SGLang con los pesos del modelo base).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1 con `mtp_enabled = true` para decodificacion especulativa; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit | 35B totales / 3B activos | 262K (1M extendido) | apache-2.0 | MLX safetensors, 17,4 GB | Cuantizacion 3-bit para memoria limitada |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B / 3B activos | 262K (1M extendido) | apache-2.0 | MLX safetensors, 21,6 GB | Mejor fidelidad (top-1 94,53 en WikiText-2) |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B / 3B activos | 262K (1M extendido) | apache-2.0 | Transformers safetensors | Modelo base sin cuantizar, mayor requisito de memoria |
| Qwen3.5-35BA3B | 35B / 3B activos | no disponible | no disponible | no disponible | Generacion anterior citada en la model card |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida medible de fidelidad: KL de 0,049861 en WikiText-2 frente a 0,004650 en 8-bit, y top-1 de 90,91 % frente a 97,48 %. No es recomendable para tareas que requieran maxima precision.
- El modelo es text-only en esta cuantizacion, aunque el modelo base incluye un codificador de vision.
- Los idiomas soportados no estan declarados en la informacion disponible; no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen/Qwen3.6-35B-A3B.
- El formato MLX limita el despliegue a entornos Apple Silicon o a herramientas que soporten MLX; para GPUs NVIDIA conviene usar los pesos del modelo base o una conversion a GGUF.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no estara disponible.
- El recuento de parametros del repositorio no esta verificado; el tamano real de pesos es 17,5 GB segun el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
