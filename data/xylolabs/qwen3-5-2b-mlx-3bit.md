# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen
Xylolabs/Qwen3.5-2B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El repositorio contiene los pesos cuantizados con el metodo OBS/GPTQ, con un tamano de 0,897 GB y una tasa media de 3,49 bits por peso (bpw). La cuantizacion emplea una precision mixta: las proyecciones MLP se almacenan a 3 bits, las capas de atencion y las capas sensibles iniciales y finales a 4/3 bits, y los token embeddings y la LM head (atados) a 6 bits.

El modelo base Qwen3.5-2B, desarrollado por Qwen, es un modelo causal de lenguaje de 2B parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention, entrenado con fusión temprana multimodal (texto y vision). Qwen indica que este modelo base esta pensado para prototipado, ajuste fino especifico de tareas y fines de investigacion o desarrollo.

La relevancia de esta variante reside en permitir la ejecucion de un modelo de 2B con contexto y capacidades multilingues en equipos Apple Silicon con RAM reducida, a cambio de una perdida notable de fidelidad respecto al modelo BF16: la divergencia KL en WikiText-2 pasa de 0,000400 en la variante de 8 bits a 0,202989 en la de 3 bits, y la coincidencia top-1 cae del 98,77 % al 75,69 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision en el modelo base (fusión temprana multimodal) |
| Parametros totales | 2B (modelo base, segun Qwen) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 3-bit con precision mixta: MLP a 3-bit (grupo 64), atencion y capas sensibles a 4/3-bit (grupo 64), embeddings/LM head a 6-bit (grupo 64), RMSNorms en BF16; metodo OBS/GPTQ |
| Idiomas soportados | no disponible en esta ficha; el modelo base Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 0,9 GB; 0,897 GB de pesos a 3,49 bpw |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B emplea una arquitectura causal hibrida con 24 capas y dimension oculta 2048. El layout se organiza en 6 bloques de (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV, con dimension de cabeza 256 y RoPE de dimension 64. El FFN tiene dimension intermedia 6144. El vocabulario es de 248.320 tokens (con padding) y la salida LM esta atada a los embeddings. Qwen describe el entrenamiento con fusión temprana sobre tokens multimodales, RL a gran escala en entornos multigente y una cobertura de 201 idiomas y dialectos; la model card no detalla el numero exacto de tokens de preentrenamiento ni si se empleo RLHF o DPO en la fase de postentrenamiento.

La cuantizacion de Xylolabs se aplica sobre el checkpoint BF16 del modelo base (commit fijado 15852e8c1636) mediante OBS/GPTQ. La asignacion de precision es mixta: las proyecciones gate_proj, up_proj y down_proj del MLP se cuantizan a 3 bits; las capas de atencion y las capas iniciales y finales sensibles se mantienen en 4/3 bits; los embeddings y la LM head atados se conservan a 6 bits; las RMSNorms permanecen en BF16. El autor ofrece variantes de 8, 6, 4 y 3 bits, con un grafico de divergencia KL frente a tamano y otro de coincidencia top-1.

## Capacidades
- Generacion de texto conversacional en el pipeline text-generation.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B.
- Capacidad multimodal (texto y vision) en el modelo base; no se confirma que la cuantizacion MLX conserve el codificador de vision en esta ficha.
- Soporte de tool calling y function calling por herencia del modelo base, no verificado en esta variante cuantizada.
- Capacidades de agente y razonamiento multi-paso segun Qwen para el modelo base.
- Multilingue: el modelo base declara 201 idiomas y dialectos; la model card de esta cuantizacion no lista idiomas.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1 (mtp_enabled = true).
- Ejecucion en Apple Silicon mediante mlx-lm y oMLX.

## Casos de uso
- Prototipado local en Mac: ejecutar un modelo de 2B en Apple Silicon con memoria reducida usando los 0,897 GB de pesos a 3 bits, adecuado para validar prompts y flujos antes de pasar a la variante de 6 u 8 bits o al modelo BF16.
- Asistente de codigo en el portatil: integracion con mlx_lm.generate para autocompletado y explicacion de fragmentos de codigo en entornos sin GPU dedicada, aprovechando el bajo peso en disco.
- Atencion al cliente y chat de bajo coste: despliegue en equipos de escritorio Apple Silicon con respuestas conversacionales y consumo minimo de memoria.
- Clasificacion y etiquetado de texto en lotes: generacion de resumenes o etiquetas sobre documentos en local cuando el presupuesto de RAM es inferior a 1 GB para pesos.
- Desarrollo de agentes con herramientas en prototipos: uso del soporte de tool calling del modelo base para pruebas de flujos multi-paso en estaciones de trabajo Mac.
- Investigacion sobre cuantizacion: comparacion de la degradacion KL y top-1 entre 8, 6, 4 y 3 bits para estudiar el impacto de la compresion en modelos hibridos.
- Generacion asistida con memoria limitada en portatiles: despliegue mediante oMLX con decodificacion especulativa MTP para reducir latencia en entornos restringidos.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad frente al modelo base Qwen/Qwen3.5-2B en BF16 (step=1024). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

Mapa de precision de la variante de 3 bits:

| Grupo de capas | Precision |
|---|---|
| Attention y capas sensibles iniciales/finales | Mixto 4-bit / 3-bit affine, grupo 64 (OBS/GPTQ) |
| Proyecciones MLP (gate/up/down_proj) | 3-bit affine, grupo 64 (OBS/GPTQ) |
| Token embeddings / LM head (atados) | 6-bit affine, grupo 64 |
| RMSNorms | BF16 |

## Requisitos de hardware
- VRAM/RAM para inferencia: pesos de 0,897 GB y repositorio de 0,9 GB en formato MLX; adicional para activaciones y KV cache no indicado.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; no esta disenado para CUDA.
- Consumer GPU: apto para equipos Mac con 8 GB de memoria unificada o superiores, dado el tamano de pesos inferior a 1 GB y siempre que el contexto elegido quepa en RAM.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), oMLX >= 0.8.6rc1 con decodificacion especulativa MTP (mtp_enabled = true); descarga con huggingface-cli o hf download.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Melhor formato |
|---|---:|---|---:|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B | MLX 3-bit (bpw 3,49) | 0,897 GB | Apache 2.0 | MLX Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | MLX 4-bit | 1,151 GB | Apache 2.0 | MLX Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | MLX 6-bit | 1,602 GB | Apache 2.0 | MLX Apple Silicon |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | MLX 8-bit | 2,073 GB | Apache 2.0 | MLX Apple Silicon |
| Qwen/Qwen3.5-2B (base) | 2B | BF16 | no disponible | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

La variante de 3 bits sacrifica fidelidad (KL 0,202989 en WikiText-2, top-1 75,69 %) frente a la de 4 bits (KL 0,044418, top-1 87,91 %) a cambio de reducir el tamano de 1,151 GB a 0,897 GB. El modelo base BF16 no declara contexto en la informacion disponible.

## Limitaciones y advertencias
- Degradacion significativa de calidad: en WikiText-2 la coincidencia top-1 cae al 75,69 % y la divergencia KL sube a 0,202989; el autor la califica como opcion "for memory-limited use", por debajo de 4,5 bits por peso.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva en las proyecciones MLP a 3 bits.
- El codificador de vision del modelo base no se confirma en la variante MLX 3-bit; la capacidad multimodal puede no estar operativa en esta cuantizacion.
- Idiomas de esta ficha: no disponibles; el modelo base declara 201 idiomas, pero no se verifica el comportamiento de la cuantizacion en todos ellos.
- Solo Apple Silicon: el formato MLX no es compatible con vLLM, TGI ni CUDA; no se puede desplegar directamente en servidores GPU convencionales.
- Longitud de contexto: no disponible en la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumpliendo las condiciones de la licencia; no obstante, la calidad reducida del modelo cuantizado hace recomendable validar resultados antes de usar en produccion.
- No se han publicado evaluaciones de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Los recuentos de descargas (663) y likes (0) indican baja adopcion; no hay garantia de mantenimiento continuado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
