# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es una version cuantizada en NVFP4 (FP4 E2M1 de 4 bits) del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo base es un transformer de arquitectura qwen3_5 con capacidad image-text-to-text (procesa imagenes y texto y genera texto), con 9.653.104.368 parametros totales. Esta variante reduce el peso de los pesos a 7,91 GB mediante cuantizacion de pesos y activaciones a 4 bits en las proyecciones del decodificador de texto, manteniendo en BF16 exacto el codificador visual y los embeddings.

El interes de esta ficha no esta en el modelo base (del que la informacion disponible es limitada) sino en la tecnica de cuantizacion: Xylolabs aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque, refit de escalas en FP8 E4M3 y descenso por coordenadas, consiguiendo una reduccion de la divergencia KL frente al BF16 de referencia muy superior a la cuantizacion RTN (round-to-nearest) del mismo tamano. Segun la model card, la variante W4A16 logra una KL media de 0,040541 frente a 0,090133 del RTN equivalente, y ademas es 0,91 GB mas pequena que la NVFP4 oficial de ornith-ai.

Es relevante ahora porque el formato NVFP4 esta ganando adopcion en GPUs Blackwell (serie RTX 50 y B200) y porque demuestra que una cuantizacion bien calibrada a 4 bits puede acercarse al BF16 en un modelo multimodal de ~9,6B, abriendo la puerta a desplegar modelos de esta clase en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5 |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) grupo 16, W4A16 y W4A4; decodificador de texto y lm_head en FP4, vision encoder, embed_tokens, linear_attn.in_proj_{a,b} y MTP en BF16 |
| Idiomas soportados | no disponible (calibracion bilingue, idiomas concretos no especificados) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 7,91 GB total) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3_5 con pipeline image-text-to-text, es decir, integra un codificador visual (333 tensores en model.visual) y un decodificador de texto con 200 proyecciones. Incluye atencion lineal (linear_attn.in_proj_{a,b}) y tensores MTP (multi-token prediction, 15 tensores), lo que sugiere tecnicas de decodificacion especulativa o prediccion multi-token. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta variante es puramente de cuantizacion post-entrenamiento: se aplica Full-Hessian Block-OBS con GPTQ intra-bloque ordenado por activaciones (16 columnas), refit de escalas FP8 E4M3 y descenso por coordenadas sobre 128 x 1024 tokens de calibracion bilingues limpios, sin solapamiento con los textos de evaluacion. Las 200 proyecciones del decodificador y lm_head se almacenan en ModelOpt group-16 NVFP4 (weight, weight_scale, weight_scale_2, input_scale), mientras que el codificador visual, embed_tokens, las proyecciones de atencion lineal y los tensores MTP se mantienen en BF16 bit-exacto. Segun la model card, esto produce una reduccion del error MSE del 72,28% en el decodificador y del 77,78% en lm_head frente a RTN.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text): el codificador visual se conserva en BF16, por lo que las capacidades de vision no se degradan por la cuantizacion.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base; no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la calibracion es bilingue, pero los idiomas concretos no se especifican.
- Prediccion multi-token (tensores MTP presentes en el checkpoint).
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Despliegue de un modelo multimodal de ~9,6B en GPUs Blackwell consumer: el formato NVFP4 esta pensado para RTX 50 y B200; con 7,91 GB de pesos, cabe en GPUs de 12-16 GB de VRAM, permitiendo inferencia local de un modelo de vision-lenguaje.
- Servicio de inferencia en produccion con vLLM: la model card indica el comando `vllm serve Xylolabs/Ornith-1.5-9B-NVFP4 --quantization modelopt_fp4`, lo que facilita su integracion en pipelines de serving existentes.
- Descripcion de imagenes y respuesta a preguntas visuales (VQA): el codificador visual en BF16 preserva la calidad de comprension de imagen mientras el decodificador se beneficia de la reduccion de memoria.
- Asistentes conversacionales multi-turno: la naturaleza conversational del pipeline y el contexto no especificado permiten su uso en atencion al cliente o asistentes, siempre que se valide la ventana de contexto real.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible para comparar tecnicas de cuantizacion NVFP4 (W4A16 vs W4A4 vs RTN) con metricas KL y top-1 publicadas.
- Despliegue en entornos con memoria limitada: al ser 0,91 GB mas pequeno que la NVFP4 oficial de ornith-ai, es preferible cuando el presupuesto de VRAM es ajustado.
- Evaluacion de robustez de cuantizacion en modelos multimodales: util para estudiar como afecta la cuantizacion del decodificador a tareas que combinan vision y texto.

## Benchmarks y rendimiento

Resultados de divergencia KL y acuerdo top-1 frente al checkpoint BF16 de referencia, medidos en tres textos de evaluacion (WikiText-2, Chat, Held-out; posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 7,91 GB | 0,054187 | 90,35% | 0,022467 | 94,34% | 0,044970 | 91,27% | 0,040541 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,91 GB | 0,124456 | 84,61% | 0,066961 | 90,33% | 0,110759 | 85,79% | 0,100726 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 7,91 GB | 0,114000 | 85,32% | 0,061199 | 90,49% | 0,095199 | 85,85% | 0,090133 | - |
| RTN NVFP4 mismo tamano (W4A4) | 7,91 GB | 0,181258 | 81,39% | 0,102968 | 87,05% | 0,166126 | 81,74% | 0,150117 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,91 GB solo de pesos; con overhead de activaciones y KV cache, se estima un minimo practico de 10-12 GB para W4A16 y algo mas para W4A4.
- GPU recomendadas: GPUs con soporte NVFP4 nativo, principalmente NVIDIA Blackwell (RTX 50xx, B200); el soporte en generaciones anteriores depende de la implementacion de vLLM/modelopt.
- Cabe en GPU consumer: si, en RTX 50xx de 12 GB o superior; en generaciones anteriores el soporte de NVFP4 puede requerir emulacion y perder ventaja.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (indicado en la model card); llama.cpp/Ollama no se mencionan para este formato (existe una variante GGUF separada del mismo autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-NVFP4 | 9,65B | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B-NVFP4 (oficial) | no disponible | no disponible | NVFP4 | MIT (heredada) | Hugging Face; 0,91 GB mas grande segun Xylolabs |
| ornith-ai/Ornith-1.5-9B (BF16 base) | 9,65B | no disponible | BF16 | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-GGUF | 9,65B | no disponible | GGUF (varias) | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-MLX-4bit | 9,65B | no disponible | MLX 4-bit | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce divergencia respecto al BF16: incluso la mejor variante (W4A16) tiene una KL media de 0,040541 y un acuerdo top-1 del ~90-94%, no es lossless.
- La variante W4A4 degrada notablemente mas (KL media 0,100726, top-1 ~84-90%); para produccion se recomienda W4A16 salvo que se necesite el ahorro de activaciones.
- El codificador visual se mantiene en BF16, pero el decodificador cuantizado puede afectar a tareas que requieren razonamiento fino sobre la imagen; no se han publicado benchmarks de vision.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican; la calibracion es bilingue pero no se detallan los idiomas.
- Licencia MIT: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base.
- Dependencia de hardware: el formato NVFP4 requiere soporte especifico (Blackwell o implementaciones compatibles); en hardware anterior puede no ser eficiente o no estar soportado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria; conviene verificar los hashes SHA-256 publicados antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revision upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Variante GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
