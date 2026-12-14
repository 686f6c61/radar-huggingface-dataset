# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3-8B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. La ficha corresponde a una conversion realizada por Xylolabs mediante tecnicas OBS/GPTQ, orientada a la ejecucion eficiente en hardware Apple Silicon a traves de la libreria mlx-lm. El modelo base es un transformer causal denso de 8.200 millones de parametros (6.950 millones sin contar embeddings), con 36 capas y una longitud de contexto de 32.768 tokens.

El modelo resuelve el problema de desplegar un LLM de 8B en equipos con memoria unificada limitada: el repositorio ocupa 3,5 GB, lo que permite cargarlo en Macs con 8-16 GB de RAM unificada. La cuantizacion emplea una asignacion de precision mixta: embeddings y lm_head en 4 bits con group_size 128, proyecciones de atencion en 3 bits con group_size 64, proyecciones MLP en 3 bits con group_size 128, y pesos de normalizacion en BF16.

Es relevante porque demuestra que es posible mantener una calidad aceptable (82,96 % de acuerdo top-1 frente a BF16 en WikiText-2) con menos de 4,5 bits por peso, a costa de una divergencia KL notablemente mayor que las variantes de 4, 6 y 8 bits del mismo autor. El modelo base Qwen3-8B-Base se entreno sobre 36 billones de tokens en 119 idiomas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 8,2 mil millones (6,95 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits con precision mixta: atencion 3-bit group_size 64, MLP 3-bit group_size 128, embeddings y lm_head 4-bit group_size 128, RMSNorm en BF16 |
| Idiomas soportados | No disponible en la model card de la cuantizacion; el modelo base declara 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base: un transformer causal denso con 36 capas, atencion con query-key normalization (qk layernorm) y Grouped Query Attention con 32 cabezas de consulta y 8 de clave-valor. El modelo base se entreno en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera orientada a modelado de lenguaje general, la segunda a razonamiento STEM y codigo, y la tercera a comprension de contexto largo mediante la extension de la longitud de secuencia hasta 32k tokens. No se especifica en la informacion disponible si el modelo base incorporo RLHF o DPO; al tratarse de una variante Base (no Instruct), lo habitual es que no incluya ajuste por preferencias.

La cuantizacion de Xylolabs aplica OBS/GPTQ con una mapa de precision por grupos de capas. Segun las metricas del autor, la variante de 3 bits alcanza una divergencia KL de 0,140719 en WikiText-2 (80x512) y 0,101262 en prosa reservada (40x512), con un acuerdo top-1 del 82,96 % y 85,29 % respectivamente. Estas cifras son notablemente peores que las de las variantes de 4 bits (KL 0,028978, top-1 92,09 %), 6 bits (KL 0,004402, top-1 96,67 %) y 8 bits (KL 0,003066, top-1 95,96 %). La comprobacion de completado con decodificacion greedy en mlx-lm pasa 7 de 7 casos.

## Capacidades

- Generacion de texto autoregresiva en modo completado, al ser un modelo Base sin ajuste de instrucciones.
- Razonamiento STEM y matematicas, potenciado por la segunda etapa de preentrenamiento del modelo base.
- Generacion de codigo, gracias a la mezcla de datos de programacion del corpus de Qwen3.
- Comprension de contexto largo de hasta 32.768 tokens.
- Capacidades multilingues heredadas del modelo base (119 idiomas declarados), aunque la cuantizacion no documenta evaluacion por idioma.
- No dispone de tool calling ni function calling nativo, al no ser una variante Instruct.
- No dispone de modo thinking explicito ni de capacidades de vision o audio.
- No soporta agentes ni razonamiento multi-paso de forma nativa; requeriria prompting o fine-tuning adicional.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran probar un LLM de 8B en un MacBook con memoria unificada limitada pueden cargar los 3,5 GB del repositorio con mlx_lm y ejecutar generaciones sin GPU dedicada.
- Generacion de texto en aplicaciones de escritorio: integracion en herramientas macOS que necesiten completado de texto o resumen sin conexion, aprovechando el backend MLX.
- Fine-tuning ligero sobre el modelo cuantizado: servir como punto de partida para adaptaciones LoRA en entornos Apple Silicon donde el presupuesto de memoria es restrictivo.
- Experimentacion academica con cuantizacion extrema: util para estudiar el impacto de menos de 4,5 bits por peso en la calidad de un modelo de 8B, comparando con las variantes de 4, 6 y 8 bits del mismo autor.
- Generacion de codigo en local para entornos sin conectividad: el modelo base conserva capacidad de completado de codigo, adecuado para asistentes de editor offline en equipos con poca memoria.
- Evaluacion de pipelines MLX: servir como banco de pruebas para medir latencia y throughput de mlx-lm en hardware Apple antes de escalar a variantes de mayor precision.
- Completado de texto en herramientas de documentacion: generacion de borradores o continuaciones en flujos de trabajo donde la calidad no es critica y prima el ahorro de memoria.

## Benchmarks y rendimiento

La model card solo proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,531 | 0,140719 | 82,96 % | 0,101262 | 85,29 % | 7/7 |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09 % | 0,018921 | 93,77 % | 7/7 |
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67 % | 0,002395 | 97,52 % | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96 % | 0,001345 | 97,83 % | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 3,5 GB para los pesos mas overhead de ejecucion; en la practica requiere unos 5-6 GB de memoria unificada para contexto moderado.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada de 8 GB o superior; el backend es MLX, no CUDA.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de RAM unificada; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx_lm (libreria oficial), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-3bit --prompt "Hello"`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Backend |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-3bit | 8,2B | 32.768 | 3,531 GB | Apache 2.0 | MLX |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,2B | 32.768 | 4,997 GB | Apache 2.0 | MLX |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,2B | 32.768 | 8,703 GB | Apache 2.0 | MLX |
| Qwen/Qwen3-8B-Base (BF16) | 8,2B | 32.768 | No disponible | Apache 2.0 | transformers |

La comparativa directa mas relevante es con las otras cuantizaciones del mismo autor: la variante de 3 bits sacrifica aproximadamente 9 puntos de acuerdo top-1 frente a la de 4 bits a cambio de 1,47 GB menos de disco. Frente al modelo base en BF16, la perdida de fidelidad es considerable (KL 0,14 frente a valores cercanos a cero), por lo que solo es recomendable cuando la memoria es el factor limitante.

## Limitaciones y advertencias

- Perdida de calidad significativa: la divergencia KL de 0,140719 en WikiText-2 es entre 4 y 46 veces mayor que las variantes de 4, 6 y 8 bits del mismo autor.
- Al ser un modelo Base, no sigue instrucciones ni mantiene dialogos multi-turno de forma fiable sin tecnicas de prompting o fine-tuning.
- Riesgo elevado de alucinacion y degradacion en tareas de razonamiento complejo por la cuantizacion agresiva a 3 bits.
- No dispone de evaluacion por idioma en la cuantizacion; el rendimiento multilingue puede degradarse de forma desigual.
- Compatibilidad limitada al ecosistema MLX y hardware Apple Silicon; no es portable a CUDA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo cuantizado en produccion.
- El recuento de parametros del repositorio esta marcado como no verificado; no debe inferirse el tamano del modelo a partir de los pesos.
- Fecha de creacion del repositorio (2026-12-11) posterior a la publicacion del modelo base; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit/blob/main/BENCHMARKS.md
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
