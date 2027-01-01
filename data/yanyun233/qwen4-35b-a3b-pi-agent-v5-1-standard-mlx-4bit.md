# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v5.1-Standard (Apple Silicon MLX 4-bit) es una exportación cuantizada en formato MLX del checkpoint fusionado en BF16 `v5.1-Standard` (edición Code & Agent), un ajuste fino y fusión de varias LoRA sobre el modelo base Qwen/Qwen4-35B-A3B. El resultado es un modelo de mezcla de expertos (MoE) multimodal de unos 35B parámetros totales con aproximadamente 3B activos por token, orientado a tareas de agente: generación de código, uso de herramientas y razonamiento multi-turno.

El autor, Yanyun233, lo publica bajo licencia Apache 2.0 con 32,80 GiB de pesos repartidos en 8 shards y 3.259 tensores, cuantizados con precisión mixta (atención densa, GDN y expertos compartidos en 8 bits; head de salida en 6 bits; expertos enrutados en 4 bits). Está diseñado para ejecutarse en Apple Silicon con `mlx` 0.33.0 mediante OXIL, mlx-lm y oMLX, e incluye la torre de visión ViT de 27 bloques y la cabeza especulativa MTP intactas.

Es relevante porque demuestra una exportación MLX de precisión mixta con paridad bit a bit verificada, y porque el propio autor reconoce la ausencia de benchmarks reales en runtime MLX: todas las cifras proceden de exportaciones GGUF del mismo checkpoint. El perfil de rendimiento prioriza agentes y código sobre el cumplimiento estricto de formatos (IFEval baja respecto a la versión 5.0).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4 MoE) con GDN, cabeza especulativa MTP y torre ViT de 27 bloques |
| Parámetros totales | 35B (según denominación del modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (denominación A3B; no se especifica cifra exacta) |
| Longitud de contexto | no disponible (el modelo base declara contexto largo; soporte verificado de 92,6K en pruebas de aguja) |
| Tipos de cuantización | MLX precisión mixta 4-bit: 8-bit (group_size=64) en atención densa, GDN y expertos compartidos; 6-bit (g=64) en `lm_head`; 4-bit (g=64) en expertos enrutados; 4-bit (g=32) en tabla PLE n-gram |
| Idiomas soportados | chino y inglés (zh, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 3.259 tensores, 32,80 GiB); existen exportaciones GGUF y NVFP4 del mismo checkpoint |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal: 40 capas de las que cada capa contiene 256 expertos enrutados más expertos compartidos, con atención densa y bloques GDN (atención lineal/delta-net), tabla PLE (embedding por n-grams, 128 shards) y una cabeza especulativa MTP (multi-token prediction) para decodificación especulativa. La parte visual es una torre ViT de 27 bloques integrada en el pipeline image-text-to-text. El checkpoint base Qwen/Qwen4-35B-A3B sufrió un proceso de ajuste con LoRA y fusión de chequeos (Pi-LoRA de AtomicChat, Pi-Agent-LoRA de jamesarslan y Swift-Qwen4-35B-A3B de ukisai) para producir la familia `v5.1-Standard`; específicamente, `v5.1` aplica una actualización C7 sobre 84 matrices de expertos compartidos respecto a `v5.0-Standard`.

La exportación MLX se realizó con `mlx` 0.33.0 y se verificó con `--test-only` con paridad bit a bit frente al checkpoint BF16. Según la model card, la cuantización emplea precisión mixta deliberadamente (no 4-bit uniforme), para proteger los módulos críticos de atención y salida. No se detalla el corpus de entrenamiento ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento (evaluado con MMLU-Pro, GPQA-Diamond, MATH-200, C-Eval).
- Generación de código (HumanEval+, LiveCodeBench v6) y reparación de repositorios en flujos multi-turno (Pi multi-turn repo repair).
- Function calling y uso de herramientas (BFCL v3, When2Call, Decision128).
- Ejecución de agentes multi-paso con adaptador de arnés (`harness-adapter`) y soporte de `AGENTS.md`.
- Comprensión imagen-texto (pipeline image-text-to-text con torre ViT; prueba `mmproj` 2/2 PASS).
- Decodificación especulativa mediante cabeza MTP.
- Multilingüe: chino e inglés.
- Contexto largo con soporte verificado en prueba de tres agujas a 92,6K.
- Etiquetas think para modo de razonamiento (mencionadas en los benchmarks con configuración `xhigh`).

## Casos de uso

- Agente de código autónomo en reparación de repositorios: el modelo puede ejecutar ciclos multi-turno de edición y verificación (Pi multi-turn repo repair 4/4 en Q4_K_M) gracias a sus capacidades de tool calling y al manejo de `AGENTS.md`.
- Integración en pipelines de CI/CD para revisión y generación de código: el soporte de function calling (BFCL v3 361-363/400) y HumanEval+ (147-148/164) permite invocarlo como evaluador o generador dentro de flujos automatizados.
- Asistente de programación local en Apple Silicon: al estar en formato MLX con `mlx-lm` y OXIL, puede ejecutarse sin GPU NVIDIA en Macs con memoria unificada suficiente (32,80 GiB de pesos).
- Agente de automatización con llamadas a herramientas: los resultados en When2Call (269-271/300) y Decision128 (127-128/128) indican fiabilidad alta en decidir cuándo invocar herramientas.
- Razonamiento científico y matemático asistido: MATH-200 (188-190/200) y GPQA-Diamond privado (170/198, 85,86%) permiten usarlo en ayuda a investigación con modo de razonamiento `xhigh`.
- Procesamiento multimodal de documentos: al soportar image-text-to-text, puede extraer información de capturas y páginas escaneadas junto con texto (la torre ViT está intacta y verificada en MLX).
- Evaluación en chino técnico: C-Eval (245/260) y zhrag sobre `AGENTS.md` (24/24, 0 fugas) lo hacen adecuado para tareas con documentación en chino.

## Benchmarks y rendimiento

Los datos proceden de exportaciones GGUF del mismo checkpoint `v5.1-Standard`; no hay mediciones independientes en runtime MLX.

| Benchmark | v5.1 Q6_K | v5.1 Q4_K_M | v5.0 Q6_K (referencia) |
|---|---|---|---|
| LiveCodeBench v6 (175, sandbox local) | 89/175 | 83/175 | 81/175 |
| HumanEval+ | 148/164 | 147/164 | 143/164 |
| BFCL v3 | 363/400 | 361/400 | 358/400 |
| When2Call | 271/300 | 269/300 | 268/300 |
| Decision128 | 128/128 | 127/128 | 127/128 |
| MMLU-Pro | 228 | — | 224 |
| MATH-200 | 190/200 | 188/200 | — |
| C-Eval | — | 245/260 | — |
| IFEval 541 (estricto) | 422/541 (78,00%) | 418/541 (77,26%) | 436/541 (80,59%) |
| GPQA-Diamond privado (198) | 170/198 (85,86%) | — | 170/198 |
| Prueba de aguja 92,6K (3 agujas) | — | PASS | — |
| Reparación de repositorio Pi multi-turno | — | 4/4 | — |
| zhrag `AGENTS.md` | — | 24/24 | — |
| Visión `mmproj` | — | 2/2 PASS | — |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos MLX ocupan 32,80 GiB; en Apple Silicon se requiere al menos ~40-48 GB de memoria unificada para pesos más KV cache y runtime (estimación no publicada; no disponible).
- El autor indica expresamente que no hubo hardware Apple Silicon disponible durante el ciclo de publicación, por lo que no hay latencia ni throughput medidos en MLX.
- GPU recomendadas: no disponible en la model card; el formato MLX está orientado a Apple Silicon (M-series con memoria unificada). Existen exportaciones GGUF y NVFP4 para otras plataformas.
- Opciones de despliegue: OXIL, `mlx-lm` y oMLX (Apple Silicon); GGUF para llama.cpp en el repo v5-Mixed-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v5.1 MLX 4-bit | 35B tot / ~3B act | no disponible | MLX mixta 4-bit | Apache 2.0 | HF Yanyun233 |
| Qwen4-35B-A3B-Pi-Agent-v5.0 MLX 4-bit | 35B tot / ~3B act | no disponible | MLX 4-bit | Apache 2.0 | HF Yanyun233 |
| Qwen4-35B-A3B-Pi-Agent-v5.1 GGUF Q4_K_M | 35B tot / ~3B act | no disponible | GGUF K-quant | Apache 2.0 | HF Yanyun233 |
| Qwen/Qwen4-35B-A3B (base) | 35B tot / ~3B act | no disponible | BF16 | no disponible en la ficha | HF Qwen |

No se dispone de datos sobre otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No existen benchmarks medidos en runtime MLX: todas las cifras son de GGUF, por lo que el rendimiento real en Apple Silicon puede diferir.
- Trade-off explícito en IFEval: la versión 5.1 empeora frente a 5.0 (−14 preguntas, 78,00% frente a 80,59%) en restricciones estrictas de longitud y conteo de palabras; si el caso de uso es formato estricto, se recomienda v5.0.
- Riesgo de alucinación en tareas abiertas: no se ha publicado una evaluación de factualidad o calibración.
- Alcance lingüístico limitado a chino e inglés; no se declara soporte para castellano.
- La licencia Apache 2.0 es permisiva, pero las condiciones de los checkpoints base (Qwen4-35B-A3B y LoRA de terceros) no se detallan en esta ficha.
- El repo tiene 0 descargas y 0 likes, y la fecha de creación es reciente; conviene verificar integridad de los shards y reproducibilidad antes de uso en producción.
- Los parámetros totales (35B) y activos (~3B) proceden del nombre del modelo base, no de un conteo verificado en esta ficha.
- El tamaño del repo (35,2 GB) requiere almacenamiento considerable y transferencia larga en hardware de memoria unificada.
- No hay información sobre sesgos ni sobre comportamiento en contextos muy por debajo del límite de 92,6K verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-MLX-4bit
- Versión 5.0 MLX 4-bit: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit
- GGUF v5.1: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- NVIDIA Blackwell NVFP4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt
- GitHub del proyecto: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- LoRA de jamesarslan: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
