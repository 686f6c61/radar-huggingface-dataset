# rajat5039/kda-engram-220m

## Resumen

kda-engram-220m es un artefacto de investigación de arquitectura publicado por rajat5039 que combina atención lineal de regla delta (Kimi Delta Attention, KDA) con memoria estática condicional de n-gramas mediante hashing (DeepSeek Engram) y capas de atención global GQA sin codificación posicional (NoPE). El modelo tiene 225,86 millones de parámetros activos sobre un total de 575,94 millones, de los cuales 350,04 millones corresponden a tablas de Engram congeladas en BF16 durante el ajuste fino. Está entrenado en inglés sobre un presupuesto de un solo GPU: aproximadamente 15 horas en A100-40GB para preentrenamiento (3.050 millones de tokens, con ventanas de 2K a 16K) y unas 5 horas en L4-24GB para post-entrenamiento.

Su relevancia radica en que demuestra empíricamente ventajas medibles frente a un transformer denso de igual tamaño en el mismo cómputo: reducción de perplejidad del 20,3 % en la puerta iso-token, precisión del 100 % en Needle-in-a-Haystack hasta 16K y una reducción del 73,7 % en memoria de estado KV, manteniendo velocidad de decodificación constante. Además, ofrece un estado del arte poco habitual: inferencia nativa en Apple Silicon dentro de 1,15 GB de RAM unificada sin dependencias de CUDA ni Triton. Está liberado bajo licencia MIT con formato safetensors y pipeline de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida custom: 12 capas Kimi Delta Attention (atención lineal de regla delta, estado O(1)) + 4 capas Global NoPE GQA (ratio 3:1) + 2 capas de DeepSeek Engram (memoria estática por hash de n-gramas) |
| Parámetros totales | 575.936.960 (según metadatos del Hub); 350,04 M en tablas de Engram |
| Parámetros activos | 225.862.080 (225,86 M) |
| Longitud de contexto | Entrenado de forma progresiva en 2K, 8K y 16K; evaluación de recuperación hasta 16K |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors en BF16/FP32 según el repo de 2,3 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La columna vertebral intercala bloques KDA y GQA: las capas 1-3, 5-7, 9-11 y 13-15 usan Kimi Delta Attention con proyección fusionada QKV+f_a+beta+g_a, convolución causal depthwise de kernel 4 sin sangrado entre documentos, normalización ℓ2 de QK, decaimiento diagonal por canal (fla.ops.kda.chunk_kda, safe_gate=True, ℓ=-5.0), estado recurrente en FP32 de dimensión 16×64×64 y salida con RMSNorm con puerta sigmoide. Las capas 4, 8, 12 y 16 son atención global NoPE GQA con 16 cabezas de consulta y 4 cabezas KV (head_dim=64), QK-RMSNorm y FlashAttention-2 con varlen_attn. Las capas 2 y 9 incorporan DeepSeek Engram antes de la atención: 16 tablas primas de 5.469.408×64 (350,04 M de parámetros) indexadas mediante hash SplitMix32 sobre IDs canónicos NFKC (32.768 → 23.913), con puerta sigmoide de producto escalar RMSNorm contextual y Conv1d depthwise inicializada a cero. El embedding está atado a la cabeza LM (33,55 M).

El empaquetado de documentos usa máscaras de frontera estrictas con cu_seqlens en chunk_kda, varlen_attn, convoluciones KDA y Engram, y lookbacks de n-gramas, con 0,0 de sangrado de logits y gradientes entre documentos verificado en tests/test_arch.py. Los datos de preentrenamiento provienen de FineWeb-Edu, SMOLM-Corpus, FineMath, CodeSearchNet-Python, PG19, Wikipedia, HotpotQA, SQuAD v2 y Smol-SmolTalk, con post-entrenamiento SFT y ORPO sobre el mismo presupuesto de L4. No se indica uso de RLHF adicional.

## Capacidades

- Generación de texto en inglés con contexto largo (hasta 16K verificados en recuperación).
- Razonamiento multi-paso y cadena de pensamiento, con evaluación cualitativa en transcripciones del informe.
- Recuperación tipo RAG y Needle-in-a-Haystack: 27/27 aciertos (100 %) en profundidades del 10 %, 50 % y 90 % a 2K, 8K y 16K.
- Decodificación con estado KV reducido: 3,4 MB de estado KDA constante y 67,68 MB de estado híbrido a 16K (frente a 257 MB de un GQA denso de 16 capas).
- Soporte de tool calling / function calling: no se menciona en la información disponible.
- Soporte de agentes: no se documenta de forma explícita.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales: decodificación con latencia plana, inferencia nativa en Apple Silicon sin CUDA/Triton, y ajuste fino completo de todos los pesos activos con tablas Engram congeladas.

## Casos de uso

- Recuperación en documentos largos (RAG de contexto extendido): el modelo mantiene 100 % de precisión en Needle-in-a-Haystack a 16K con solo 67,68 MB de estado, lo que permite servir consultas sobre corpus extensos en una sola pasada.
- Atención al cliente con historial extenso: la memoria híbrida de 16K y la velocidad de decodificación constante (33,7 tok/s en L4) permiten conversaciones multi-turno con contexto largo sin degradación por crecimiento de caché.
- Generación de código dentro de pipelines: aunque no se documenta tool calling, el entrenamiento incluye CodeSearchNet-Python y FineMath, lo que lo hace adecuado para autocompletado y explicación de fragmentos en herramientas de desarrollo locales.
- Inferencia en portátiles Apple Silicon: la ejecución nativa en 1,15 GB de RAM unificada a 47,1-71,6 tok/s (2K) y 37,4 tok/s (11,5K) lo posiciona para asistentes de escritorio y demos offline sin GPU dedicada.
- Investigación de arquitecturas híbridas: el modelo sirve como referencia reproducible para estudiar el equilibrio entre atención lineal y global, y la interacción de memoria estática con atención.
- Ajuste fino completo en un solo GPU de 24 GB: al congelar las 350,04 M de tablas Engram en BF16 y evitar estados del optimizador, los 225,86 M de pesos activos se pueden reentrenar en L4 (11,16-15,81 GiB de pico), útil para especialización por dominio.
- Evaluación de costes de memoria y latencia: su informe comparativo de KV-cache y throughput permite validar decisiones de despliegue en entornos con restricción de VRAM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparación |
|---|---|---|
| Perplejidad iso-token (57,1 M tokens) | 368,2 (KDA+Engram) | 462,2 (Vanilla RoPE GQA de 16 capas) |
| Ganancia en nats | -0,2276 nats (-20,3 % PPL) | frente a baseline denso igualado |
| Throughput A100-40GB | 66.788 tok/s | 65.120 tok/s del baseline denso |
| Needle-in-a-Haystack (2K/8K/16K) | 27/27 (100 %) | profundidades 10 %, 50 %, 90 % |
| Estado KV a 16K | 67,68 MB | 257,0 MB (GQA denso 16L), -73,7 % |
| Velocidad decodificación L4-24GB | 33,8 → 33,7 tok/s (plana) | estado KDA constante de 3,4 MB |
| Inferencia Apple M2 | 47,1-71,6 tok/s (2K); 43,8 tok/s (8,2K); 37,4 tok/s (11,5K) | RAM unificada ~1,15 GB |
| SFT/ORPO (ckpt_3b_sft vs ckpt_3c_orpo) | 28 % grounding / 40 % rechazo vs 6 % grounding / 84 % rechazo | desplazamiento honesto documentado |

Nota: no se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible; los datos anteriores provienen de los informes del autor (eval/report.md, eval/phase1_gate_report.md).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,3 GB (safetensors); el estado activo más el estado KV a 16K es de 67,68 MB, lo que permite inferencia holgada en GPUs de 8 GB o menos.
- GPU recomendadas: A100-40GB para preentrenamiento; L4-24GB para post-entrenamiento y decodificación; funcionamiento nativo en Apple Silicon (M2) sin CUDA ni Triton.
- Ajuste fino completo: L4-24GB con pico de 11,16-15,81 GiB, gracias a congelar las tablas Engram en BF16 (~0,70 GB sin estado de optimizador) y entrenar los 225,86 M activos.
- Despliegue: la información aportada solo cubre ejecución nativa en Python/PyTorch y Apple Silicon; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66.788 tok/s en A100 para preentrenamiento; 33,7 tok/s de decodificación en L4; 37,4-71,6 tok/s en M2 según longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kda-engram-220m | 225,86 M activos / 575,94 M totales | 16K | PPL 368,2 iso-token; NIAH 100 %; estado 67,68 MB a 16K | MIT | safetensors en HF |
| Vanilla RoPE GQA 16L (baseline del informe) | 220 M aprox. | 16K | PPL 462,2; estado 257,0 MB | no aplicable (baseline propio) | interno |
| Alternativas públicas del mismo tamaño (p. ej., familia SmolLM2, Qwen 0.5B, Gemma 3 270M) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con modelos públicos equivalentes no está respaldada por datos en la información proporcionada; el único contraste cuantificado es el baseline denso interno descrito en los informes del autor.

## Limitaciones y advertencias

- Modelo de investigación con 3.050 M de tokens de preentrenamiento; el propio autor documenta una brecha entre recuperación y síntesis, por lo que el razonamiento generativo será inferior al de modelos entrenados con más cómputo.
- Solo inglés; cualquier uso en otros idiomas no está validado.
- Riesgo de alucinación inherente a los modelos de este tamaño y presupuesto; además, la memoria de n-gramas por hash puede reforzar asociaciones superficiales no verificadas.
- Comportamiento sensible a la configuración de ORPO: el checkpoint 3b_sft muestra 28 % de grounding y 40 % de rechazo frente al 6 % y 84 % del 3c_orpo; la elección de checkpoint afecta materialmente a la tasa de rechazos.
- Licencia MIT permite uso comercial, pero no hay garantía de calidad para producción ni se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K).
- Custom architecture: no es compatible de forma nativa con servidores de inferencia estándar (vLLM, TGI); requiere el código del autor.
- El tamaño total de más de 575 M con 350 M de tablas Engram implica un peso en disco de 2,3 GB, mayor que el sugerido por los parámetros activos; tenerlo en cuenta en despliegues con restricciones de almacenamiento.
- No se documenta tool calling ni agentes, por lo que no debe asumirse esa capacidad en pipelines de producción.

## Enlaces

- Hugging Face: https://huggingface.co/rajat5039/kda-engram-220m
- Repositorio de código y pipeline de entrenamiento: https://github.com/Rajat25022005/kda-engram-220m
- Informe técnico completo: eval/full_run_report.md (dentro del repositorio)
- Informe de evaluación: eval/report.md (dentro del repositorio)
- Resultados de evaluación en JSON: eval/eval_results.json
- Transcripción de pruebas en Mac: eval/mac_test_transcript.md
- Datasets citados: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath, Nan-Do/code-search-net-python, emozilla/pg19, wikimedia/wikipedia, hotpotqa/hotpot_qa, rajpurkar/squad_v2, HuggingFaceTB/smol-smoltalk
