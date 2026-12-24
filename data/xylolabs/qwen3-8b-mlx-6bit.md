# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3-8B de Alibaba, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer denso causal de 8.2B parametros (6.95B sin embeddings), 36 capas y atencion con GQA (32 cabezas Q, 8 KV), con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La relevancia de esta version cuantizada radica en su equilibrio entre precision y tamano: ocupa 6.655 GB con 6.50 bits por peso, manteniendo una divergencia KL de 0.002370 frente al BF16 en WikiText-2 y un 97.91% de acuerdo top-1, lo que la situa muy cerca del original con un coste de memoria sensiblemente menor. La cuantizacion se ha realizado con OBS/GPTQ sobre los pesos del checkpoint fijado en el commit b968826d9c46, con atencion y MLP en 6 bits y embeddings/LM head en 8 bits.

El modelo conserva las capacidades del Qwen3-8B original: modo de razonamiento con etiquetas think conmutable con modo no-thinking, soporte de mas de 100 idiomas, tool calling y uso en tareas de agente. La licencia Apache 2.0 facilita su integracion comercial en productos para macOS y dispositivos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA: 32 cabezas Q, 8 cabezas KV, 36 capas |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64, OBS/GPTQ) en atencion y MLP; 8-bit en embeddings y LM head; RMSNorms en BF16 |
| Idiomas soportados | No disponibles en la ficha de la cuantizacion; el modelo base Qwen3-8B declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2 shards, 6.655 GB, 6.50 bpw), libreria MLX |
| Tamano del repositorio | 6.7 GB |
| Modelo base | Qwen/Qwen3-8B (commit b968826d9c46) |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas, 32 cabezas de atencion para queries y 8 para claves y valores (GQA), normalizacion RMSNorm, y un vocabulario compatible con su familia. En esta variante de Xylolabs, la arquitectura es identica a la del modelo base, pero las proyecciones de atencion y de MLP (gate, up y down) se almacenan en cuantizacion MLX affine de 6 bits con tamano de grupo 64, aplicada mediante OBS/GPTQ; las proyecciones de embeddings y el LM head quedan en 8 bits, y las RMSNorm en BF16. El entrenamiento del modelo base combina pretraining y post-entrenamiento (instruction tuning y alineamiento de preferencias), con soporte nativo para conmutar entre modo de razonamiento y modo directo mediante etiquetas think en la plantilla de chat.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el procedimiento de RLHF/DPO en la documentacion proporcionada. La cuantizacion se ha realizado sobre un commit fijado del modelo base, y el autor publica variantes de 8, 6, 4 y 3 bits para distintos presupuestos de memoria.

## Capacidades

- Generacion de texto conversacional y multi-turno con la plantilla de chat de Qwen3.
- Modo de razonamiento (thinking) con etiquetas think, conmutable con modo no-thinking en el mismo modelo.
- Razonamiento matematico, logico y generacion de codigo, con mejoras declaradas frente a QwQ y Qwen2.5 instruct.
- Tool calling y function calling para integracion con herramientas externas, tanto en modo thinking como no-thinking.
- Capacidades de agente y razonamiento multi-paso.
- Seguimiento de instrucciones y traduccion multilingue (mas de 100 idiomas y dialectos segun el modelo base).
- Escritura creativa, role-play y dialogos prolongados con ventana de contexto extendida.

## Casos de uso

- Aplicaciones de chat en Mac: el modelo se ejecuta con mlx-lm sobre Apple Silicon, ocupando 6.655 GB de peso, lo que permite un asistente local de conversacion multi-turno con un contexto efectivo de hasta 131.072 tokens con YaRN.
- Generacion de codigo asistida en el portatil: las proyecciones en 6 bits mantienen un 97.91% de acuerdo top-1 con BF16 y el modelo soporta tool calling, lo que resulta adecuado para un copiloto de codigo local sin conexion.
- Tareas de razonamiento con paso iterativo: activando el modo thinking, el modelo resuelve problemas matematicos y logicos; conmutar al modo no-thinking reduce la latencia en consultas triviales.
- Agentes locales con llamadas a APIs: el modelo puede orquestar herramientas mediante function calling, ejecutando el bucle de agente en hardware Apple sin GPU dedicada.
- Traduccion y localizacion multilingue en lote: el soporte de mas de 100 idiomas del modelo base y una ventana de 32K-128K permiten traducir documentos completos por lotes.
- Resumen y analisis de documentos extensos en aplicacion de escritorio: el contexto de 32K nativo (131K con YaRN) cubre contratos, informes o transcripciones largas en una sola pasada.
- Prototipado de investigacion en MLX: el formato affine de 6 bits y las variantes 3/4/8 bits publicadas por el mismo autor facilitan experimentos de precision versus memoria en un portatil.

## Benchmarks y rendimiento

La ficha del autor publica metricas de fidelidad de cuantizacion frente a Qwen/Qwen3-8B en BF16 (step=1024). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

## Requisitos de hardware

- El repositorio ocupa 6.655 GB en formato MLX 6-bit; la VRAM equivalente es la memoria unificada de Apple Silicon, y se necesita cabida para pesos mas cache KV y overhead de ejecucion.
- Recomendado en Mac con 16 GB o mas de memoria unificada (por ejemplo, M1/M2/M3/M4 de 16 GB y superiores); con 8 GB no es viable cargar el modelo y contexto apreciable a la vez.
- En chips Apple de 32 GB o mas puede usarse contexto extendido con YaRN (131K tokens) con holgura, aunque el consumo del cache KV crece con la longitud de contexto.
- No esta pensado para GPUs CUDA con vLLM, llama.cpp o TGI: utiliza la libreria MLX (mlx-lm) y no hay variantes GGUF publicadas por este autor.
- Latencia y throughput no disponibles en la informacion proporcionada; dependen del chip concreto y de la longitud de contexto.
- Comando de ejemplo de inferencia: `mlx_lm.generate --model Xylolabs/Qwen3-8B-MLX-6bit --prompt "..."`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Precisión respecto a BF16 | Licencia | Ecosistema |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B (6-bit affine) | 32K / 131K YaRN | MLX affine 6-bit OBS/GPTQ | KL 0.002370, top-1 97.91% | Apache 2.0 | Apple MLX |
| Xylolabs/Qwen3-8B-MLX-8bit | 8.2B (8-bit affine) | 32K / 131K YaRN | MLX affine 8-bit | KL 0.000602, top-1 98.82% | Apache 2.0 | Apple MLX |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B (4-bit affine) | 32K / 131K YaRN | MLX affine 4-bit | KL 0.051408, top-1 89.49% | Apache 2.0 | Apple MLX |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32K / 131K YaRN | BF16 | Referencia | Apache 2.0 | Transformers |

Otros modelos comparables de 7-8B como Llama 3.1 8B o Mistral 7B no aparecen en la informacion proporcionada, por lo que no se incluyen datos comparativos.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion pequeña pero medible (KL 0.002370, top-1 97.91%) frente a BF16; en tareas sensibles puede ser preferible la variante de 8 bits.
- El modelo es de generacion de texto: no soporta vision, audio ni multimodalidad.
- No hay informacion publicada sobre sesgos del modelo en esta ficha; se recomienda evaluar en dominios sensibles.
- Riesgo de alucinacion propio de los modelos de 8B; en tareas factuales o de codigo conviene verificar las salidas.
- El soporte de idiomas de la cuantizacion no esta documentado en la ficha, aunque el modelo base declara mas de 100 idiomas; el rendimiento en idiomas minoritarios puede ser inferior.
- Restriccion de plataforma: es un formato MLX, solo ejecutable en Apple Silicon con mlx-lm; no es utilizable en GPUs NVIDIA/AMD sin reconvertir.
- Licencia Apache 2.0 permite uso comercial con atribucion y avisos de licencia conforme a los terminos.
- Contexto nativo de 32K; el modo 131K requiere activar YaRN y consume mas memoria y computo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variantes MLX del autor: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit , https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Papers citados: https://arxiv.org/abs/2309.00071 , https://arxiv.org/abs/2505.09388
