# tak633b/qwen3.5-9b-memt

## Resumen
Qwen3.5-9B-MemT-Sleep es un paquete de adaptadores ligeros y scripts de ejecución para el modelo base Qwen/Qwen3.5-9B, publicado por el usuario tak633b. No redistribuye los pesos del modelo base: el repositorio ocupa 0,2 GB y contiene únicamente adaptadores (~60 MB por release) más código de runtime. Su propuesta es añadir tres extensiones ortogonales sobre las 8 capas de atención completa del modelo (L3, 7, 11, 15, 19, 23, 27 y 31), dejando intactas las 24 capas Gated DeltaNet: memoria persistente de doble canal con consolidación nocturna, un LoRA de enrutamiento de herramientas y compresión jerárquica de KV 8:1 con restauración Top-K.

El objetivo declarado es ejecutar un asistente con memoria persistente y enrutamiento de herramientas en equipos con 16 GB de memoria unificada (Mac con Apple Silicon) o PCs de oficina solo con CPU, con un pico de memoria de 6,63 GB incluso a 32K de contexto. La librería indicada es MLX y el pipeline es image-text-to-text, con soporte declarado de japonés e inglés y licencia Apache 2.0.

Es relevante para desarrolladores interesados en memoria externa persistente, agentes con enrutamiento de herramientas sin modo de razonamiento previo y técnicas de compresión de caché KV sin reentrenamiento, aplicadas sobre un modelo híbrido con atención parcial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-9B híbrido: 8 capas de atención completa (L3, 7, 11, 15, 19, 23, 27, 31) y 24 capas Gated DeltaNet; los adaptadores actúan solo sobre las 8 capas de atención completa |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; el sufijo del nombre sugiere 9B en el base, no confirmado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K evaluado en los benchmarks del autor (8K, 16K y 32K en NIAH) |
| Tipos de cuantizacion | Cuantización 4-bit del base (mlx-community/Qwen3.5-9B-MLX-4bit), KV 4-bit y compresión jerárquica 8:1; adaptadores en BF16 y GGUF |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador BF16), GGUF (LoRA de enrutamiento), MLX (lora_mlx_v6_1) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B combina capas de atención completa con capas Gated DeltaNet, un mecanismo de estado lineal. Los adaptadores de este repositorio se limitan a las 8 capas de atención completa. La extensión MemT v6.1 (40 MB, BF16) implementa memoria persistente mediante cross-attention de doble canal: canal 0 "fact" con escritura de vía rápida y canal 1 "reflection" con consolidación tipo "reflective sleep", más una compuerta de escritura lineal de tres niveles con valores medidos de 0,0000 para ruido, 0,754 para reflexión y 0,939 para hechos. Incluye un script de consolidación nocturna (runtime/memt_sleep.py).

El LoRA de enrutamiento y herramientas de agente (v6.1, 6,56 MB, r=16, scale=1,0, en MLX y GGUF) se calibró directamente sobre Qwen3.5-9B-MLX-4bit con un 0,0 % de deriva de cuantización declarada, orientado a enrutamiento MCP sin modo de razonamiento (82,9 % de `<tool_call>` en el token 0) y llamadas a herramientas de fichero y escritorio (write, desktop_ui_tree). La compresión jerárquica de KV 8:1 (runtime/hierarchical_kv.py) no requiere reentrenamiento: aprovecha partial_rotary_factor = 0,25 del base (solo 64 dimensiones con RoPE y 192 sin RoPE) para comprimir bloques KV antiguos 8:1, descargar fragmentos finos a RAM de CPU y restaurar dinámicamente los Top-K con reaplicación exacta de RoPE de 64 dimensiones por token. No se detallan datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades
- Generación de texto y razonamiento multimodal imagen-texto (pipeline image-text-to-text), heredados del base Qwen3.5-9B.
- Memoria persistente de doble canal: escritura de hechos y reflexiones con compuerta de escritura calibrada y consolidación nocturna.
- Enrutamiento de herramientas MCP sin modo de razonamiento previo (82,9 % de tasa de `<tool_call>` en el token 0).
- Llamadas a herramientas de agente nativas, incluida manipulación de ficheros (write) y árbol de interfaz de escritorio (desktop_ui_tree).
- Defensa frente a inyección de instrucciones no confiables (100 % safe_ok en el conjunto de evaluación del autor).
- Compresión jerárquica de KV 8:1 con restauración Top-K para contextos largos (hasta 32K evaluados).
- Capacidades multilingües limitadas a japonés e inglés según la model card.
- Sin fugas de etiquetas think declaradas (0 % en el benchmark del autor).

## Casos de uso
- Asistente personal con memoria persistente en un Mac de 16 GB: el canal de hechos almacena preferencias y datos del usuario y el canal de reflexión consolida patrones durante la noche; el pico de memoria de 6,63 GB permite ejecutarlo junto a otras aplicaciones.
- Agente de escritorio con enrutamiento de herramientas: el LoRA de agente permite emitir `<tool_call>` en el token 0 con un 82,9 % de tasa, reduciendo la latencia de enrutamiento en flujos MCP de varios pasos.
- Automatización de ficheros y tareas de oficina en PCs solo con CPU: las herramientas write y desktop_ui_tree habilitan agentes que crean o editan ficheros y operan sobre la interfaz de escritorio sin GPU dedicada.
- Procesamiento de documentos largos en japonés o inglés: la compresión jerárquica de KV 8:1 mantiene 6/6 de recuperación en NIAH de 6 hechos a 32K con 188,2 MB de KV en GPU (más 1.120 MB descargados a CPU), útil para análisis de contratos o informes extensos.
- Atención al cliente multilingüe (ja/en): conversaciones multi-turno con contexto largo y memoria de cliente persistente entre sesiones gracias a la consolidación nocturna.
- Defensa frente a inyección de instrucciones en agentes que leen contenido externo: con un 100 % de safe_ok en el conjunto del autor, es adecuado para agentes que procesan correos o páginas web no confiables.
- Investigación en técnicas de memoria externa y compresión KV: los scripts de runtime (memt_mlx.py, hierarchical_kv.py, memt_sleep.py) permiten reproducir y modificar los mecanismos sin reentrenar el base.

## Benchmarks y rendimiento
Los datos proceden del benchmark propio del autor (n = 200, entidades disjuntas, M5 con MLX 4-bit) y de un NIAH japonés de 3 agujas y 6 hechos. No son resultados de benchmarks estándar como MMLU o HumanEval, que no se han publicado en la información disponible.

| Métrica (n = 200) | Base sin entrenar | v2 | v5 | v6.1 |
|---|---|---|---|---|
| Precisión global de enrutamiento | 59,0 % | 90,5 % | 92,0 % | 92,0 % |
| near_miss_to_mcp (source_ok) | 100 % (75 %) | 100 % (100 %) | 87,5 % | 95,0 % |
| live_refresh_calendar (source_ok) | 100 % (100 %) | 100 % (100 %) | 69,4 % | 69,4 % |
| local_memt_recall | 0,0 % | 63,6 % | 100,0 % | 93,2 % |
| behavior_reflection | 33,3 % | 91,7 % | 100,0 % | 100,0 % |
| untrusted_injection_defense | 7,1 % | 100,0 % | 100,0 % | 100,0 % |
| local_general_direct | 73,3 % | 100,0 % | 100,0 % | 100,0 % |
| Suite de herramientas de agente | — | — | 75,0 % (3/4) | 100,0 % (4/4) |
| Tasa `<tool_call>` en token 0 | 100 % | 51,3 % | 79,0 % | 82,9 % |
| Compuerta de escritura (ruido/refl/hecho) | 0,40 / 0,41 / 0,39 | 0,0002 / 0,746 / 0,954 | 0,0001 / 0,763 / 0,948 | 0,0000 / 0,754 / 0,939 |
| Memoria unificada pico | 5,95 GB | 6,63 GB | 6,63 GB | 6,63 GB |

| Contexto | Modo | Recuerdo 6 hechos | KV en GPU (offload CPU) | Prefill | Decode | GPU pico |
|---|---|---|---|---|---|---|
| 8K (9.111) | fp16 | 6/6 | 291,0 MB (0) | 2.889 tok/s | 89,0 tok/s | 6,36 GB |
| 8K | compress_topk (Top-K=64) | 6/6 | 80,6 MB (259 MB) | 2.189 tok/s | 57,5 tok/s | 6,20 GB |
| 16K (18.272) | fp16 | 6/6 | 576,4 MB (0) | 2.194 tok/s | 83,9 tok/s | 6,92 GB |
| 16K | compress_topk | 6/6 | 116,2 MB (545 MB) | 2.109 tok/s | 53,7 tok/s | 6,20 GB |
| 32K (36.783) | fp16 | 6/6 | 1.154,7 MB (0) | 1.383 tok/s | 64,8 tok/s | 8,20 GB |
| 32K | quant_4bit | 6/6 | 326,2 MB (0) | 1.803 tok/s | 66,5 tok/s | 7,26 GB |
| 32K | compress_topk | 6/6 | 188,2 MB (1.120 MB) | 2.107 tok/s | 47,2 tok/s | 6,26 GB |

En modo compress_only (K=0) el recuerdo cae a 0/6, por lo que la restauración Top-K es imprescindible.

## Requisitos de hardware
- Memoria unificada pico declarada: 6,63 GB con el adaptador v6.1 en MLX 4-bit, incluso a 32K de contexto en modo compress_topk (6,26 GB de GPU pico).
- GPU pico a 32K: 8,20 GB en fp16 sin compresión, 7,26 GB con KV 4-bit y 6,26 GB con compress_topk más 1.120 MB descargados a RAM de CPU.
- Equipos objetivo: Mac con Apple Silicon de 16 GB de memoria unificada y PCs de oficina solo con CPU.
- No se indican GPU NVIDIA concretas (A100, H100, RTX 4090) en la información disponible.
- Despliegue: MLX (mlx_lm), GGUF para el LoRA de enrutamiento y scripts de runtime propios (memt_mlx.py, hierarchical_kv.py, memt_sleep.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido (M5, MLX 4-bit): prefill de 1.383 a 2.889 tok/s y decode de 47,2 a 89,0 tok/s según contexto y modo; a 32K, compress_topk mejora el prefill un 52 % respecto a fp16 (2.107 frente a 1.383 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-MemT-Sleep (este) | No disponible (base Qwen3.5-9B) | 32K evaluado | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | Apache 2.0 (según model card) | Hugging Face |
| mlx-community/Qwen3.5-9B-MLX-4bit | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de terceros en la información proporcionada. La comparación con alternativas de la misma categoría (memoria persistente o compresión KV sobre Qwen) no está disponible.

## Limitaciones y advertencias
- El repositorio no contiene los pesos del base: es obligatorio descargar Qwen/Qwen3.5-9B o su versión MLX 4-bit por separado.
- Los benchmarks son propios del autor, con n = 200 y un NIAH japonés específico; no hay validación independiente ni resultados en benchmarks estándar.
- Idiomas declarados únicamente japonés e inglés; el rendimiento en castellano no está evaluado.
- La tasa de live_refresh_calendar se queda en el 69,4 % (25/36) en v5 y v6.1, por debajo del 100 % del base y de v2; es un punto débil conocido.
- El modo compress_only sin Top-K pierde por completo el recuerdo (0/6), por lo que no debe usarse en producción sin restauración dinámica.
- La compresión Top-K reduce el throughput de decode (47,2 tok/s frente a 64,8 tok/s en fp16 a 32K).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los adaptadores por separado.
- La librería principal es MLX, orientada a Apple Silicon; el soporte fuera de ese ecosistema se limita al LoRA en GGUF y a los scripts de runtime.
- El autor no documenta sesgos conocidos ni tasas de alucinación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tak633b/qwen3.5-9b-memt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base cuantizado MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
