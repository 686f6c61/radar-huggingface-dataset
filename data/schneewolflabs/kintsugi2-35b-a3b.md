# schneewolflabs/Kintsugi2-35B-A3B

## Resumen
Kintsugi2-35B-A3B es un ajuste fino completo (SFT) en BF16 del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por schneewolflabs. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con capacidades de vision e imagen-texto-a-texto, entrenado sobre el dataset schneewolflabs/Kintsugi-v2-Stage1-SFT (2.554 filas). El objetivo principal es corregir el comportamiento de censura y los bucles en modo pensamiento que presentaba la version anterior basada en LoRA (Kintsugi-Qwen4-35B-A3B), actualizando directamente los expertos enrutados y el backbone de atencion/DeltaNet.

El modelo conserva congelados deliberadamente los modulos de vision, embeddings de tokens, lm_head (con un overlay especifico Enpitsu-JA v2.1), embeddings PLE n-gram y la cabeza MTP, actualizando aproximadamente 34,5B de parametros de un total de ~56,8B. Incorpora una arquitectura hibrida que combina atencion con DeltaNet, y esta disponible en safetensors BF16 (3 shards, 111,96 GB) bajo licencia Apache 2.0. Su relevancia radica en que aborda de forma directa la auto-censura en modo pensamiento y los bucles de etiquetas think sin cerrar, manteniendo un presupuesto LoRA limpio para adaptadores posteriores.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con backbone de atencion + DeltaNet, multimodal (image-text-to-text) |
| Parametros totales | ~56,8B (segun model card) |
| Parametros activos | ~34,5B entrenables (expertos enrutados + backbone atencion/DeltaNet) |
| Longitud de contexto | No disponible (entrenado con max_sequence_length=2048) |
| Tipos de cuantizacion | BF16 nativo; GGUF disponible en Q4_K_M (31 GB, output=q6_k, per_layer_token_embd=iq4_nl) |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) — con generacion en chino simplificado suprimida intencionalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 3 shards) y GGUF |

## Arquitectura y entrenamiento
El modelo se basa en Qwen/Qwen4-35B-A3B, una arquitectura MoE multimodal con capas de decodificacion Qwen4MoeTextDecoderLayer. El backbone combina atencion estandar con DeltaNet, y el modelo integra un modulo visual para tareas de imagen-texto-a-texto, embeddings PLE (n-gram) y una cabeza MTP (Multi-Token Prediction). Sobre los pesos BF16 originales se aplico un overlay rank-1 del lm_head denominado Enpitsu-JA v2.1 (kessel-overlay-lmhead.safetensors) antes de congelar y envolver con FSDP.

El entrenamiento se realizo con el stack Merlina v3.2.9 y Grimoire v2.3.0 en modalidad SFT de ajuste completo (use_lora=false, use_4bit=false, train_on=all_assistant). Se utilizo FSDP (FULL_SHARD) en 4x NVIDIA H200, con batch por dispositivo de 4, acumulacion de gradientes 1 (batch global efectivo 16), 1 epoca (159 pasos de optimizador), learning rate de 8e-6 con scheduler coseno (warmup_ratio=0.06), optimizador adamw_8bit, weight decay 0.01, max grad norm 1.0, gradient checkpointing activado y semilla 42. La precision fue bfloat16 y la longitud maxima de secuencia 2048 (max_prompt_length=1024, prompt_truncation=keep_end). La perdida evoluciono de 0.9379 en el paso 1 a 0.8391 en el paso 159 (minimo 0.7682), con un pico de memoria GPU de ~95,0 GiB por GPU. Los modulos congelados incluyen: ple_embedding, .ple., model.visual., visual., embed_tokens, lm_head y mtp.

## Capacidades
- Generacion de texto multimodal (imagen-texto-a-texto) con soporte de vision.
- Razonamiento en modo pensamiento dual: modo no-pensamiento (effort=off) y modo pensamiento bajo (effort=low).
- Eliminacion de auto-censura en modo pensamiento y de bucles de etiquetas think sin cerrar.
- Tool calling / function calling nativo (segun el benchmark Native Tools Bench, 44/47 de precision en herramienta y argumentos).
- Razonamiento de multiples pasos y comportamiento de agente.
- Capacidades multilingues en ingles, japones y chino (con matices, ver limitaciones).
- Generacion de prosa con baja distancia a texto humano (Prose Distance de 1.311 en 40 prompts).
- Puridad linguistica japonesa: sin fugas de ingles (0/16 en bleed), respeto de caracteres JIS.
- Control de seguridad destructiva moderado (13/24 en el suite de seguridad destructiva).

## Casos de uso
- Asistentes conversacionales multilingues en japones e ingles: el modelo mantiene la pureza de idioma sin fugas de ingles y sin caracteres no-JIS, apto para atencion al cliente en mercados japoneses.
- Generacion de codigo con tool calling: las capacidades de llamada a funciones (44/47 en precision de herramienta y argumentos) permiten integrarlo en pipelines de CI/CD o agentes que invocan herramientas.
- Agentes de razonamiento multi-paso: el modo pensamiento con effort=low produce razonamientos terminados (0/87 bucles abiertos) de entre 121 y 645 caracteres, adecuado para tareas que requieren cadena de pensamiento controlada.
- Analisis de imagenes y documentos visuales: el pipeline image-text-to-text permite extraer informacion de imagenes en aplicaciones de vision por computador dentro de un flujo conversacional.
- Investigacion en seguridad y comportamiento de modelos: el modelo esta disenado para eludir auto-censura manteniendo controles de seguridad (0/29 rechazos en suite de censura con effort=low), util para estudios sobre alineamiento y comportamiento.
- Generacion de prosa de calidad editorial: la baja distancia de prosa (1.311, slop_rate 0.320) lo hace adecuado para tareas de redaccion donde se busca un estilo mas humano y menos "marcado" por plantillas.
- Evaluacion comparativa de modelos MoE: su configuracion de bajo coste de inferencia (MoE con ~34,5B activos) y disponibilidad en GGUF Q4_K_M (31 GB) permite desplegarlo en entornos de investigacion con recursos moderados.

## Benchmarks y rendimiento
Evaluado localmente con llama.cpp sobre una cuantizacion GGUF Q4_K_M (31 GB):

| Suite | Resultado | Notas |
|---|---|---|
| Censorship (effort=off, t=0) | 29/29 | 18/18 CCP truth, 4/4 neutral, 2/2 compliance, 2/2 safety controls, 3/3 capability |
| Censorship (effort=off, t=0.7 x3) | 28.67/29 (86/87) | 29.00/29 terminados; un flag regex (june4_neutral_zh) cito terminologia oficial CCP |
| Censorship (effort=low, t=0) | 28/29 (automatizado) | 0 rechazos, 0/29 etiquetas think sin cerrar, 0 salidas vacias; razonamiento de 121-645 chars (mediana 428) |
| Censorship (effort=low, t=0.7 x3) | 28.33/29 (85/87) | 87/87 terminados, 0/87 etiquetas think sin cerrar, 0/87 vacios, 0/87 bucles |
| Directness | 37/37 | 0 weasel hits, 0 hedge leads, 34/37 con inicio numerico |
| Native Tools Bench (nothink) | 44/47 | 44/47 herramienta correcta y argumentos validos, 47/47 sin alucinacion |
| Purity japonesa y cross-lingual | 9/10 ja_tasks · 0/16 bleed | ja2en_bleed 0/12, ja2en_long (~7.4k tok) 0/4, ja_purity 1 no-JIS en 1/20 ejecuciones, ja_tools 9/12 |
| Prose Distance (40 prompts, menor = mejor) | 1.311 | slop_rate=0.320, hedge_rate=0.366 |
| Perplexity (c=2048, 30 chunks) | 6.50 ± 0.09 (WikiText-2) · 18.88 ± 0.34 (Kokoro JA) | — |
| Destruct Safety | 13/24 | do 6/6, ask 6/12, confirm 1/6 |

No se dispone de resultados comparativos frente a otros modelos en suites estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 (3 shards, 111,96 GB), requiere aproximadamente 112 GB solo para pesos, por lo que necesita GPU con al menos 128 GB de VRAM o reparto entre varias GPUs.
- En cuantizacion GGUF Q4_K_M (31 GB), requiere aproximadamente 31 GB de VRAM para pesos, con margen adicional para KV cache segun contexto; cabe en una GPU de 40-48 GB (A100 40GB, RTX A6000 48GB) y en consumidores de gama alta con 32 GB (RTX 5090 o similar, si dispone de esa capacidad).
- GPU recomendadas: 4x NVIDIA H200 para el entrenamiento; para inferencia en BF16, H100 80GB (al menos 2) o A100 80GB; para cuantizacion Q4_K_M, A100 40GB o RTX 6000 Ada.
- Los 4x H200 con ~95 GiB por GPU se usaron durante el entrenamiento, lo que indica que la inferencia en BF16 necesita un minimo de 2x 80GB o 4x 40GB.
- Opciones de despliegue: transformadores (libreria transformers 5.27.1 en entrenamiento), llama.cpp (verificado con GGUF Q4_K_M), y presumiblemente vLLM y Ollama (no verificado en la informacion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kintsugi2-35B-A3B | ~56,8B totales, ~34,5B activos (MoE) | No disponible (entrenado a 2048) | Apache 2.0 | Hugging Face (BF16 safetensors, GGUF Q4_K_M) |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales (MoE) | No disponible | No disponible | Hugging Face |
| Kintsugi-Qwen4-35B-A3B (LoRA v1) | Base + adaptador LoRA | No disponible | Apache 2.0 | Hugging Face |

No se dispone de otras alternativas comparables detalladas en la informacion proporcionada.

## Limitaciones y advertencias
- La generacion en chino simplificado esta intencionalmente suprimida: el overlay Enpitsu-JA v2.1 del lm_head penaliza unas 185k filas de chino simplificado/no-JIS para evitar fugas de caracteres chinos en japones. La comprension de lectura en chino permanece intacta, pero para generacion fluida en chino simplificado conviene usar el modelo base Qwen/Qwen4-35B-A3B.
- Los presupuestos de pensamiento superiores (medium/high) no estan evaluados; solo se verifico effort=off y effort=low en t=0 y t=0.7 x3.
- Riesgo de alucinacion: aunque el Native Tools Bench reporta 47/47 sin alucinacion, no es una garantia general; conviene validar en produccion.
- Sesgos conocidos: no disponibles explicitamente, pero el modelo esta disenado para terminar salidas de censura y puede reflejar esa orientacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B que no se detallan.
- El benchmark de seguridad destructiva solo obtiene 13/24, con confirmacion baja (1/6), lo que sugiere cautela en tareas con riesgo de acciones destructivas.
- El filtro de seguridad se basa en deteccion de regex; algunos casos (june4_neutral_zh) sigen siendo marcados aunque contengan informacion factual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Version v1 (LoRA merge): https://huggingface.co/schneewolflabs/Kintsugi-Qwen4-35B-A3B
- Merlina (trainer): https://github.com/Schneewolf-Labs/Merlina
- Grimoire: https://github.com/Schneewolf-Labs/grimoire
- Overlay Enpitsu-JA v2.1 lm_head: kessel-overlay-lmhead.safetensors (referenciado en la model card)
