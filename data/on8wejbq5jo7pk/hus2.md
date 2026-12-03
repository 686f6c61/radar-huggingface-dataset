# oN8WeJbq5Jo7Pk/hus2

## Resumen

hus2 es una conversión experimental de tipo Mixture-of-Experts (MoE) de grano fino del modelo denso Nanbeige4.3-33B, publicada por el usuario oN8WeJbq5Jo7Pk en Hugging Face. El autor no es el desarrollador original del modelo base (Nanbeige Team, vinculado a BOSS Zhipin / Kanzhun), sino un tercero que aplica una metodología de "carving" (CMoE) para transformar cada capa FFN densa en 86 expertos de 256 neuronas, exportando el resultado con arquitectura Qwen2-MoE y cuantizándolo a GGUF Q4_K_M.

El modelo mantiene 33.145.920.512 parámetros totales (33,15 B), 52 capas, hidden_size de 7168, GQA con 56 cabezas Q y 8 KV, y un vocabulario de 166.912 tokens. La ventana de contexto declarada es de 524.288 tokens con rope_theta de 120.000.000. Por token se activan 24 de los 86 expertos (27,9 % del FFN): 16 compartidos siempre activos (4096 neuronas) más top-8 de 70 enrutados.

Es relevante ahora como pieza de experimentación arquitectónica: demuestra que es posible reescribir un transformer denso como MoE de grano fino y ejecutarlo nativamente en llama.cpp sobre una única GPU de 24 GB, pero el propio autor advierte de regresiones cualitativas notables (bucles de repetición en código y chat, caída de precisión matemática) y de que el 58,1 % de los expertos enrutados quedó colapsado. No es un modelo para producción general; sí para benchmarking local, pruebas de tool calling XML y estudio de metodologías CMoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only convertido a MoE de grano fino (Qwen2MoeForCausalLM), base LlamaForCausalLM |
| Parametros totales | 33.145.920.512 (33,15 B) |
| Parametros activos | 24 de 86 expertos por token (27,9 % del FFN): 16 compartidos + top-8 de 70 enrutados |
| Longitud de contexto | 524.288 tokens (rope_theta = 120.000.000) |
| Tipos de cuantizacion | Q4_K_M (publicada); el autor sugiere -ctk q4_0 -ctv q4_0 para contextos largos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF V3 (hus2-Q4_K_M.gguf, 20.159.296.352 bytes, 4,8646 BPW) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-33B en bf16, un transformer denso con 52 capas, hidden_size 7168, GQA con 56 cabezas Q y 8 KV, y vocabulario de 166.912 tokens. Cada FFN SwiGLU denso (22.016 neuronas) se divide en 86 slices iguales de 256 neuronas mediante clustering basado en activaciones (metodología CMoE), lo que encaja con el tamaño de bloque de las K-quants de llama.cpp. El resultado se exporta a la arquitectura qwen2moe y se repara con LoRA más ajuste del router durante 800 pasos, antes de cuantizar a Q4_K_M. La cuantización no aplica fallback: 443 tensores Q4_K, 79 Q6_K y 365 F32, con los tensores de experto de 256 anchos en Q4_K íntegros.

El entrenamiento de reparación es puramente SFT con entropía cruzada, sin RLHF ni DPO. El autor identifica la causa raíz del colapso de expertos: la pérdida auxiliar estándar de Switch promedia sobre las 52 capas en lugar de por capa, lo que llevó a que 2.114 de 3.640 expertos enrutados (58,1 %) quedaran por debajo del 0,1 % de carga de tokens (máximo 12,44 %). A esto se suma la poda del 72,1 % de la capacidad FFN. La perplejidad en held-out (264.731 tokens) pasó de 5,4760 en el denso a 10,2041 tras el carving sin entrenamiento, y bajó a 2,1063 tras la reparación, aunque con degradación cualitativa en generación greedy.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Emisión nativa de tool calling en formato XML (`<tool_call>`) con prompts estándar de function calling.
- Carga nativa en llama.cpp con arquitectura qwen2moe y soporte de plantilla de chat Jinja.
- Razonamiento con etiquetas think (el template añade un bloque de pensamiento inicial).
- Procesamiento de contexto largo declarado (hasta 524.288 tokens), aunque en la práctica limitado por VRAM.
- Tokenización multilingüe, de código, XML y emojis con paridad exacta 100/100 frente a transformers.
- Capacidad de servir una API compatible con OpenAI mediante llama-server.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Benchmarking local de velocidad en una única GPU de consumo: el modelo está pensado para medir throughput de prompt processing y generación en llama.cpp sobre una RTX 3090 con offload completo (-ngl 99), con cifras publicadas de 1.090,70 tok/s en pp512 y 38,63 tok/s en tg128.
- Pruebas de tool calling XML: sirve para validar pipelines de function calling que esperan etiquetas `<tool_call>` en la salida, ya que el autor reporta emisión limpia en prompts estándar.
- Experimentación arquitectónica con CMoE: útil para investigadores que quieran reproducir o estudiar el carving de FFN densos a MoE de grano fino y el efecto del colapso de expertos.
- Servidor compatible con OpenAI para pruebas de integración: llama-server con --jinja expone un endpoint de chat en el puerto 8080 que permite conectar clientes existentes sin cambios.
- Validación de cuantización Q4_K_M: permite comparar paridad de next-token top-1 frente a referencias HF (16/20 en Q4_K_M y 19/20 en f16 según el autor) para estudiar el impacto de la cuantización en modelos MoE.
- Estudio de contextos largos con KV cache cuantizada: el modelo admite -ctk q8_0 -ctv q8_0 o q4_0 para mantener 8k de contexto en VRAM, útil para medir degradación de throughput a distintas profundidades (d512, d8192).
- Docencia y divulgación sobre MoE: por su licencia Apache 2.0 y su formato GGUF, se puede distribuir y ejecutar en entornos educativos sin restricciones comerciales.

## Benchmarks y rendimiento

Rendimiento en RTX 3090 con llama-bench (CUDA sm_86, -ngl 99 -fa 1 -ctk q8_0 -ctv q8_0 -r 3):

| Test | Throughput (tok/s) | Notas |
|---|---:|---|
| Prompt processing (pp512) | 1.090,70 ± 232,01 | Offload completo en GPU |
| Generación (tg128, d=0) | 38,63 ± 0,82 | Offload completo en GPU |
| Generación (tg128 @ d512) | 52,22 ± 0,73 | Offload completo en GPU |
| Generación (tg128 @ d8192) | 2,86 ± 0,02 | Derrame a memoria compartida WDDM con ~3,9 GiB de VRAM ocupada por apps de escritorio |

Perplejidad en held-out (264.731 tokens):

| Etapa | PPL global | coding | math | tool | chat |
|---|---:|---:|---:|---:|---:|
| Denso Nanbeige4.3-33B (bf16) | 5,4760 | 6,89 | 1,88 | 8,64 | 8,36 |
| MoE carved sin entrenamiento (bf16) | 10,2041 | no disponible | no disponible | no disponible | no disponible |
| MoE reparado (LoRA + router, bf16) | 2,1063 | 1,81 | 1,84 | 1,79 | 7,28 |

Verificación de fidelidad: paridad de tokenizer 100/100; paridad top-1 next-token en f16 19/20 estricto (20/20 contando un empate exacto de logits bf16); paridad top-1 en Q4_K_M 16/20 (difieren code_5, tool_1, tool_3 y tool_4).

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 18,77 GiB (19.221,56 MiB), por lo que requiere una GPU de 24 GB para offload completo con contexto moderado.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090, A100 40/80 GB, H100. En GPUs de 16 GB o menos habrá que reducir capas offloaded (-ngl) o usar cuantizaciones más agresivas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con -ngl 99 y KV cache cuantizada (-ctk q8_0 -ctv q8_0). Con 8k de contexto y apps de escritorio consumiendo VRAM, el autor observó derrame a memoria compartida y caída a 2,86 tok/s; recomienda -ctk q4_0 -ctv q4_0 o una GPU dedicada.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion, llama-bench) de forma nativa; también debería funcionar en cualquier frontend basado en llama.cpp (Ollama, LM Studio) siempre que soporte la arquitectura qwen2moe.
- Latencia y throughput: 1.090,70 tok/s de prompt processing y 38,63 tok/s de generación en RTX 3090 con offload completo; a profundidad 512 sube a 52,22 tok/s; a 8192 cae drásticamente por derrame de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hus2 (este modelo) | 33,15 B totales, 24/86 expertos activos | 524.288 | Apache 2.0 | GGUF Q4_K_M | Experimental, con regresiones cualitativas reportadas |
| Nanbeige4.3-33B (base) | 33 B densos | no disponible en la información | Apache 2.0 | bf16 (safetensors) | Modelo original denso; PPL held-out 5,4760 |
| Qwen2-MoE (referencia arquitectónica) | no disponible | no disponible | no disponible | no disponible | Arquitectura de exportación, no modelo comparable directo |

No se dispone en la información proporcionada de benchmarks frente a alternativas MoE de tamaño similar, por lo que la comparación cuantitativa de rendimiento queda limitada a la tabla anterior.

## Limitaciones y advertencias

- Estado experimental v1: el autor lo recomienda solo para experimentación arquitectónica, benchmarking local y pruebas de tool calling XML, no para despliegue general.
- Regresiones cualitativas: varios prompts de código y chat entran en bucles de repetición, y la precisión matemática cae de forma significativa frente al denso Nanbeige4.3-33B.
- Colapso de expertos: 2.114 de 3.640 expertos enrutados (58,1 %) quedaron por debajo del 0,1 % de carga de tokens (máximo 12,44 %), por la pérdida auxiliar promediada sobre capas y la poda del 72,1 % de capacidad FFN.
- Riesgo de alucinación: no cuantificado en la información disponible, pero la degradación en generación greedy sugiere mayor probabilidad de salidas incoherentes que el modelo base.
- Idiomas: solo inglés y chino declarados; no hay soporte verificado de castellano ni de otras lenguas.
- Contexto: aunque se declaran 524.288 tokens, en la práctica la VRAM limita el contexto útil a unos pocos miles de tokens con KV cache cuantizada; a 8192 tokens el rendimiento se desploma por derrame de memoria.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental y las regresiones hacen desaconsejable su uso en producción sin evaluación previa.
- Mantenimiento: el autor anuncia una futura versión hus3 para corregir los problemas; no hay garantía de soporte continuado de esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oN8WeJbq5Jo7Pk/hus2
- Modelo base Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Metodología CMoE (repositorio referenciado): https://github.com/JarvisPei/CMoE
- Sitio del autor: https://dgresesjr.com/
- Donaciones del autor: https://buymeacoffee.com/dgresesjr
