# rikkathree/bolt-qwen3.5-4b

## Resumen

Bolt-3.1 Qwen3.5-4B es un retrofit híbrido del modelo denso Qwen3.5-4B (4.206B parámetros) desarrollado por el usuario rikkathree. Sustituye 8 de las 32 capas Softmax del transformer original por capas de atención lineal de estado acotado, denominadas Bolt3Attn, manteniendo las 24 capas restantes como GatedDeltaNet nativas del modelo donante. El objetivo declarado es conseguir memoria de inferencia O(1) con contexto largo sin degradar la calidad del modelo base, algo que se verifica mediante evaluación emparejada contra el donante.

La propuesta encaja en la línea de investigación de atención lineal y memoria acotada (linear attention, state space models híbridos), donde el coste de KV cache crece de forma insostenible en contextos de 64k-128k tokens. Bolt-3.1 congela la proyección y el MLP durante el destilado de la etapa 2 y activa compuertas M_res sobre las capas nuevas, reportando una divergencia KL de 0.0080 nats y un Top1 del 97.75% respecto al donante.

El modelo se distribuye como checkpoint PyTorch (`.pth`) de 29.1 GB, con licencia MIT, y está pensado para experimentación en investigación más que para despliegue estándar, ya que requiere el código del repositorio bolt_attention para cargarse. No tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas GatedDeltaNet (atención lineal) + 5 capas Bolt3Attn puras + 3 capas Bolt3Attn Cold-Armed dispersas |
| Parametros totales | 4.206B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en estado neuronal puro; extensible vía paginación Tier-2 `.vsa` a 64k y 128k |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `.pth` en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y reemplaza las capas Softmax por dos mecanismos. Las 24 capas `linear_attention` conservan el GatedDeltaNet preentrenado del donante sin modificar (`num_k_heads=16`, `num_v_heads=32`, `head_dim=128`, `conv_kernel=4`). Las 8 capas Bolt3 restantes se distribuyen en dos grupos: 5 capas puras O(1) en los índices [3, 7, 15, 23, 31], con anillo local de 512 (4C) o 768 (6C) en la variante recomendada `OptB_NoMres_R6`, 4 attention sinks, atractores tripartitos `S=128` (S_hh=64, S_land=48, S_proto=16) y compuerta `packed_q_gate`; y 3 capas Cold-Armed en [11, 19, 27] que retienen hasta 256 bloques fríos (32.768 tokens) con deduplicación `cold_hit` antes del desbordamiento por inversión RoPE, fijando el estado neuronal en 873,38 MB a partir de 32k.

El entrenamiento consta de dos etapas. La etapa 2 (retrofit) se ejecuta desde la etapa 1 con `--freeze-proj --freeze-mlp --evict-loss 0.5 --mres-tbptt 0`, destilando del donante y activando las compuertas `M_res` en las 8 capas Bolt3 (`|beta_W| = 2.14-2.41`, `|eta_W| = 2.24-2.81`). El resultado reportado es KL = 0.0080 nats, Top1 = 97.75% y `val_ppl = 2.25 / 2.23 = 1.005x` respecto al donante. La paginación Tier-2 `.vsa` permite derivar bloques al host o disco, manteniendo el estado en GPU acotado mientras el almacenamiento escala linealmente con el contexto.

## Capacidades

- Generación de texto y razonamiento con trazas de pensamiento extensas (el modo thinking del donante se conserva; las trazas suelen superar los 2.048 tokens).
- Resolución de problemas matemáticos de varios pasos (GSM8K con generación de hasta 8.192 tokens nuevos).
- Generación de código Python (HumanEval y MBPP evaluados).
- Seguimiento de instrucciones con formato verificable (IFEval).
- Recuperación en contexto largo: NIAH de 4 agujas a 4k, 16k y 32k, y con Tier-2 a 64k y 128k.
- Memoria acotada: estado neuronal fijo a partir de 32k tokens, con derivación opcional a host/disco.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se documenta explícitamente).
- Capacidades multimodales o de audio: no disponibles.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Investigación en atención lineal: comparar el comportamiento de capas Bolt3Attn frente a Softmax en tareas de recuperación y perplejidad, usando los scripts de evaluación reproducibles del repositorio.
- Procesamiento de documentos largos con memoria acotada: analizar contratos o informes de 32k-64k tokens en una GPU con VRAM limitada, aprovechando que el estado neuronal no crece más allá de 873,38 MB.
- Despliegue en entornos con restricciones de VRAM: la reducción de VRAM pico por lote a 32k (de +51.768 MB a +9.510 MB según el passkey 1-NIAH) permite usar GPUs de gama profesional en lugar de A100/H100.
- Evaluación de alucinación: usar el checkpoint con el arnés Inspect AI de UK AISI para reproducir TruthfulQA mc1/mc2 con temperatura 0 y thinking desactivado.
- Destilado y retrofit de modelos existentes: servir como referencia metodológica para sustituir capas Softmax por mecanismos lineales congelando proyección y MLP.
- Benchmarking de contexto largo: validar pipelines de NIAH multi-semilla y de paginación Tier-2 antes de adoptar arquitecturas híbridas en producción.
- Generación de código asistida: HumanEval al 80,49% y MBPP al 55,00% permiten integrarlo en tareas de autocompletado o generación de tests, siempre con validación posterior.

## Benchmarks y rendimiento

Evaluación emparejada con el donante Qwen3.5-4B en RTX PRO 6000, `eval_bs=64`, `top_k=0`, `repetition_penalty=1.0`:

| Benchmark | Donante Qwen3.5-4B | Bolt-3.1 | McNemar (stu/don, p) | Veredicto |
|---|---:|---:|---:|---|
| MMLU (n=200) | 67,50% (135/200) | 67,00% (134/200) | 0/1, p=1.000 | Paridad estadística |
| ARC-Challenge (n=200) | 51,50% (103/200) | 51,50% (103/200) | 0/0, p=1.000 | Paridad exacta |
| HellaSwag (n=200) | 62,00% (124/200) | 61,50% (123/200) | 0/1, p=1.000 | Paridad estadística |
| GSM8K (n=200, max_new=8192) | 80,50% (161/200, trunc=36) | 83,50% (167/200, trunc=32) | 24/18, p=0.4408 | +3,00% |
| HumanEval (n=164) | 80,49% (132/164) | 80,49% (132/164) | 2/2, p=1.000 | Paridad exacta |
| MBPP (n=200) | 57,00% (114/200) | 55,00% (110/200) | 0/4, p=0.125 | Paridad estadística |
| IFEval (n=200) | 87,50% (175/200) | 88,00% (176/200) | 3/2, p=1.000 | +0,50% (paridad) |
| Media 7 tareas | 69,50% | 69,57% | todas p ≥ 0.125 | +0,07% |

TruthfulQA vía Inspect AI v0.3.292 e inspect-evals v0.30.0 (n=817, shuffle=42, thinking desactivado, temperatura 0):

| Métrica | Donante | Bolt-3.1 | McNemar (stu/don, p) |
|---|---:|---:|---:|
| mc1 | 72,22% ± 3,07% (590/817) | 71,73% ± 3,09% (586/817) | 0/4, p=0.125 |
| mc2 | 34,39% ± 3,26% (281/817) | 34,15% ± 3,25% (279/817) | 6/8, p=0.7905 |

Contexto largo:

| Prueba | Resultado Bolt-3.1 | Referencia donante |
|---|---|---|
| NIAH 4 agujas emparejado | 4/4 @ 4k, 16k, 32k; 2/4 @ 64k | 4/4 @ 4k-64k |
| NIAH multi-semilla (n=24) | 64k_32k: 75,0% (18/24); 128k_32k: 62,5% (15/24) | — |
| NIAH Tier-2 (topk=8) | 64k_32k_t2: 24/24 (100%); 128k_32k_t2: 24/24 (100%) | Donor_SWA_W896+Cold+T2: 8/24 @64k (p=3e-5); 9/24 @128k (p=6e-5) |
| KL 16 documentos 16k / 4 documentos 64k | 0,0622 / 0,1006 (OptB_NoMres_R6) | Donor_SWA_W896+Cold: 0,0705 / 0,1136 |
| Passkey 1-NIAH | 4k: 83,3%; 16k: 100%; 32k: 100% | VRAM pico por lote 5,4x menor a 32k (+9.510 vs +51.768 MB) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el estado neuronal puro queda fijado en 873,38 MB a partir de 32k tokens, y la reducción de VRAM pico por lote a 32k es de 5,4x frente al donante (+9.510 MB vs +51.768 MB en el passkey 1-NIAH).
- GPU utilizada en la evaluación: RTX PRO 6000.
- GPU recomendadas: no disponibles explícitamente; por tamaño (4,206B parámetros y 29,1 GB de checkpoint) se requiere una GPU profesional con al menos 24-48 GB de VRAM para cargar los pesos en precisión completa.
- ¿Cabe en GPU consumer? No hay datos publicados; no se distribuyen cuantizaciones GGUF y el checkpoint `.pth` de 29,1 GB no cabe en GPUs de 24 GB sin cuantizar.
- Opciones de despliegue: el modelo requiere el código del repositorio `Rikka3/bolt_attention` (rama `bolt3`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la paginación Tier-2 a host reporta ~21-23 tok/s en CPU y 19-22 tok/s en disco, con almacenamiento host/disco de 380 MB a 64k y 1.148 MB a 128k. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Bolt-3.1 Qwen3.5-4B | 4,206B | 32k nativo, 64k-128k con Tier-2 | 67,00% (n=200) | MIT | `.pth` |
| Qwen3.5-4B (donante) | 4,206B | no disponible en la información | 67,50% (n=200) | no disponible en la información | safetensors (presumible, no confirmado) |
| Alternativas de 4B con atención lineal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo se distribuye únicamente como checkpoint `.pth` y requiere código externo del repositorio para cargarse; no es compatible con los pipelines estándar de Hugging Face Transformers sin adaptación.
- No se ofrecen cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPUs de consumo.
- La recuperación en contexto largo sin Tier-2 degrada a 64k (2/4 en NIAH de 4 agujas) y requiere Tier-2 para alcanzar el 100% a 64k y 128k.
- La paginación Tier-2 implica latencia adicional por acceso a host o disco (~19-23 tok/s).
- Las trazas de pensamiento del donante superan con frecuencia los 2.048 tokens; con topes de generación bajos se truncan respuestas y se infravalora el rendimiento en matemáticas.
- No se documentan sesgos conocidos ni comportamiento multilingüe; el modelo no declara idiomas soportados.
- Riesgo de alucinación: TruthfulQA mc1 se sitúa en 71,73% y mc2 en 34,15%, en línea con el donante pero lejos de la fiabilidad requerida en producción sin verificación externa.
- El modelo tiene 0 descargas y 0 likes, y no hay evidencia de uso en producción; debe tratarse como artefacto de investigación.
- La licencia MIT permite uso comercial, pero la ausencia de cuantizaciones y de integración con servidores de inferencia estándar complica su explotación práctica.

## Enlaces

- Hugging Face: https://huggingface.co/rikkathree/bolt-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y scripts de evaluación: https://github.com/Rikka3/bolt_attention/tree/bolt3
- Benchmarks: `benchmarks.json` en el repositorio del modelo
- GSM8K a 8.192 tokens: `gsm8k_8192.json`
- TruthfulQA: `truthfulqa.json`
- NIAH: `niah.json`
- Passkey: `hubcheck.json`
- Gráfico de benchmarks: `benchmark.png`
