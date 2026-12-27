# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen

Xylolabs/Qwen3-8B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Qwen/Qwen3-8B (commit pinneado `b968826d9c46`), realizada por Xylolabs mediante tecnicas OBS/GPTQ. El modelo base es un transformer causal denso de 8.2B parametros (6.95B no-embedding) con 36 capas y atencion GQA (32 cabezas Q, 8 KV), desarrollado por el equipo Qwen (Alibaba). Esta version cuantizada ocupa 4.419 GB con 4.32 bits por peso, disenada para entornos Apple Silicon con memoria limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parametros en Macs con 8-16 GB de memoria unificada usando `mlx-lm`, manteniendo una fidelidad razonable frente al BF16 original (KL de 0.115 en WikiText-2, 86.42% de top-1 agreement). Frente a la cuantizacion 4-bit del mismo autor (4.717 GB), la 3-bit sacrifica algo de precision a cambio de un ahorro marginal de 0.3 GB, por lo que su utilidad principal es en configuraciones muy ajustadas de memoria.

El modelo conserva las capacidades del Qwen3-8B original: modo thinking y non-thinking conmutables, soporte de 100+ idiomas, tool calling, agentes y contexto nativo de 32,768 tokens (ampliable a 131,072 con YaRN). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA |
| Parametros totales | 8.2B (modelo base); 6.95B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32,768 tokens nativos; 131,072 con YaRN |
| Tipos de cuantizacion | MLX affine 3-bit (grupo 64, OBS/GPTQ) con precision mixta: atencion y capas sensibles en 4-bit/3-bit, MLP en 3-bit, embeddings/LM head en 6-bit, RMSNorms en BF16 |
| Idiomas soportados | 100+ idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); archivo `model.safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con 36 capas, atencion de queries agrupadas (GQA) con 32 cabezas Q y 8 KV, y 8.2B parametros totales. El modelo base fue entrenado por el equipo Qwen en dos fases (pretraining y post-training), con soporte nativo de modo thinking (etiquetas think) y modo non-thinking en un unico modelo, y con datos que cubren 100+ idiomas. Los detalles concretos del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta version concreta es el proceso de cuantizacion: Xylolabs aplica OBS/GPTQ con un mapa de precision mixta. Las proyecciones MLP (gate/up/down_proj) se cuantizan a 3-bit affine con grupo de 64; las capas de atencion y las capas tempranas/tardias sensibles se mantienen en 4-bit/3-bit mixto; los token embeddings y el LM head se conservan en 6-bit; y los RMSNorms permanecen en BF16. El resultado son 4.32 bits por peso efectivos y un tamano de 4.419 GB. El autor menciona que la cuantizacion se realizo con OBS/GPTQ, una tecnica de cuantizacion post-entrenamiento basada en reconstruccion de la salida por capas.

## Capacidades

- Generacion de texto, razonamiento, matematicas y generacion de codigo (hereda las capacidades del Qwen3-8B base).
- Modo thinking (etiquetas think) y modo non-thinking conmutables dentro del mismo modelo: razonamiento complejo versus dialogo eficiente.
- Soporte de tool calling / function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso para integracion con herramientas externas.
- Multilingue: 100+ idiomas y dialectos, con instrucciones y traduccion.
- Alineacion de preferencias humanas: escritura creativa, role-playing, dialogos multi-turno e instruction following.
- Contexto largo nativo de 32,768 tokens, ampliable a 131,072 con YaRN.
- No dispone de capacidades de vision ni audio (el modelo base es solo texto).

## Casos de uso

- Asistente local en Mac con memoria limitada: ejecutar Qwen3-8B en Apple Silicon con 8-16 GB de memoria unificada mediante `mlx-lm`, aprovechando el formato 3-bit de 4.419 GB para dejar espacio al sistema operativo y al contexto.
- Generacion de codigo en local para desarrolladores: el modelo soporta tool calling y modo thinking, lo que permite integrarlo en flujos de edicion de codigo asistida sin enviar datos a la nube.
- Atencion al cliente multilingue: con 100+ idiomas y 32K de contexto, puede gestionar conversaciones multi-turno con historial extenso en modo non-thinking para reducir latencia.
- Agentes automatizados con herramientas: el soporte de function calling en modo thinking permite construir pipelines de agentes que razonan antes de invocar herramientas externas.
- Razonamiento matematico y logico en entornos educativos o de analisis: el modo thinking del Qwen3-8B supera a QwQ en matematicas y logica segun la model card del base, lo que lo hace adecuado para asistencia en problemas paso a paso.
- Procesamiento de documentos largos en local: la extension de contexto a 131,072 tokens con YaRN permite resumir o analizar contratos, informes o articulos largos sin salir del dispositivo.
- Prototipado de investigacion sobre cuantizacion: util para evaluar el impacto de 3-bit MLX frente a 4/6/8-bit con las metricas de KL y top-1 agreement publicadas por el autor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al Qwen/Qwen3-8B BF16 (step=1024). No hay benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4.419 GB de pesos; con overhead de contexto (32K tokens) y activaciones, se recomienda un minimo de 8 GB de memoria unificada en Apple Silicon, y 16 GB para uso comodo con contexto extendido.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no es compatible con GPU NVIDIA, AMD ni CUDA.
- Cabe en GPU consumer: si, en Macs con 8 GB o mas de memoria unificada. No aplica a GPUs consumer NVIDIA (formato incompatible).
- Opciones de despliegue: `mlx-lm` (libreria oficial de Apple). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma MLX nativa (habria que reconvertir a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8.2B | 32K (131K con YaRN) | 4.419 GB | Apache 2.0 | HF (mlx-lm) |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32K (131K con YaRN) | 4.717 GB | Apache 2.0 | HF (mlx-lm) |
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B | 32K (131K con YaRN) | 6.655 GB | Apache 2.0 | HF (mlx-lm) |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32K (131K con YaRN) | no disponible (aprox. 16 GB) | Apache 2.0 | HF (transformers) |

La 3-bit ofrece un ahorro de 0.3 GB frente a la 4-bit a costa de una caida notable de fidelidad (KL 0.115 frente a 0.051). Para la mayoria de casos, la 4-bit es una mejor relacion calidad/tamano; la 3-bit solo tiene sentido en configuraciones donde esos 0.3 GB son criticos.

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada la precision: KL de 0.115 frente a 0.0006 en 8-bit y 0.051 en 4-bit, con top-1 agreement del 86.42% (frente a 89.49% en 4-bit). Puede producir mas alucinaciones o errores en tareas sensibles.
- El modo thinking consume mas tokens y latencia; en memoria muy limitada puede agotar el contexto disponible.
- Solo funciona en Apple Silicon con `mlx-lm`; no es portable a CUDA, ROCm ni CPU generica sin reconversion.
- Los riesgos de sesgo y alucinacion heredados del Qwen3-8B base no estan documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero se recomienda revisar los terminos del modelo base por si hay condiciones adicionales no listadas.
- Las metricas publicadas son de fidelidad frente al BF16, no de rendimiento en tareas concretas; no hay evaluacion en MMLU, HumanEval o GSM8K para esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proceso de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Variantes MLX del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit, https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Papers referenciados en tags: arxiv:2309.00071, arxiv:2505.09388
