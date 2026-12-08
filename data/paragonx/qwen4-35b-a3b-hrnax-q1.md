# paragonX/Qwen4-35B-A3B-HRNAX-Q1

## Resumen

Qwen4-35B-A3B-HRNAX-Q1 es una cuantización experimental de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario paragonX bajo el formato propietario `hrnax-v6`. El modelo base es un transformer MoE multimodal de 40 capas que combina GatedDeltaNet (atención híbrida) y Sparse Attention, con 256 expertos enrutados (`top-k = 8`), un experto compartido y un codificador visual de 27 capas. La cuantización está diseñada específicamente para inferencia en Apple Silicon mediante el runtime Ferro (Metal 4), y no para GPU convencionales.

El pack `Q1-128G` está pensado para Macs con 64 GiB o 128 GiB de memoria unificada, con cero expertos en 4 bits: el 92 % de los expertos enrutados usa formato `T6` y el 8 % restante `T8`, con atención GatedDeltaNet y QSA, embeddings y codificador visual en BF16 nativo. El autor reporta una divergencia KL de 0,01264 nats frente al modelo original en texto natural, con un 95,89 % de coincidencia top-1, y 231,9 tok/s en decodificación especulativa sobre un Apple M5 Max.

Es relevante ahora porque demuestra una vía de ejecución de un MoE multimodal de ~28 000 millones de parámetros reales en hardware de consumo Apple, con un formato de cuantización mixto (6/8 bits) y paridad casi bit-exacta frente al modelo de referencia. El estado del proyecto es explícitamente experimental y en desarrollo activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal híbrido: GatedDeltaNet (30 capas) + QSA Sparse Attention (10 capas), 40 capas totales, con Manifold-Constrained Hyper-Connections y Per-Layer Embeddings (PLE); codificador visual de 27 capas |
| Parametros totales | 28.112.460.144 (según safetensors); el nombre comercial indica 35B-A3B sobre el modelo base |
| Parametros activos | No disponible (el modelo base es MoE con `top-k = 8` de 256 expertos enrutados más 1 experto compartido) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de rendimiento usa `--kv-dtype q8` con contexto de 32K) |
| Tipos de cuantizacion | Formato `hrnax-v6`: expertos enrutados `T6` (4b+2b) y `T8` (contiguo `SplitT8T6T4`), atención/embeddings/visión en BF16 nativo, cabeza de salida y expertos compartidos en `T8`, caché KV en `Q8`, activaciones lineales en BF16; PLE externo en BF16 o `Q8` opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (9 shards, 1.806 tensores, 28,673 GiB); tokenizer, LICENSE y SHA256SUMS.txt incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal de 40 capas que combina dos mecanismos de atención: GatedDeltaNet en 30 capas y QSA (Sparse Attention) en 10 capas, con Manifold-Constrained Hyper-Connections y Per-Layer Embeddings. El MoE cuenta con 256 expertos enrutados por capa (`top-k = 8`) más un experto compartido, lo que da 10.240 expertos enrutados en total. Incorpora además un codificador visual de 27 capas (0,832 GiB en BF16, copia bit-exacta del original). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización `hrnax-v6` aplica un pipeline de PTQ secuencial con calibración (`calib_512`) y una fase de refinamiento de escalas (Step 3A, solo continua) sin cambios de bits. La asignación de precisión sigue una distribución Zipf: el 92 % de los expertos enrutados en `T6` y el 8 % en `T8`, con escalas por fila en F16 y vectores Hadamard `su` en F16. La tabla PLE n-gram externa (38,148 GiB en BF16 o 19,37 GiB en `Q8`) se transmite desde disco mediante `pread` paralelo (`--ple-mode mmap`), sin ocupar VRAM cableada. El autor reporta invariantes de determinismo: paridad `M=8` vs `M=1` con 0 ULP en 1.986.560 logits, invariancia de chunk (2048 vs 512) con 0,0 de max-abs, y bit-identidad de la decodificación especulativa con DFlash2 (5/5 salidas SHA-256 idénticas).

## Capacidades

- Generación de texto y continuación de prosa y código (evaluado en `53` secuencias de texto natural y código).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el codificador visual de 27 capas.
- Razonamiento multi-turno conversacional (etiqueta `conversational`).
- Decodificación especulativa mediante el drafter opcional DFlash2 (INT8, +0,49 GiB).
- Inferencia determinista y reproducible (paridad bit-exacta verificada frente al modelo de referencia).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de gran memoria: ejecutar un MoE multimodal de ~28 000 millones de parámetros reales en un Apple M5 Max de 128 GiB con el runtime Ferro, sin necesidad de GPU dedicada, gracias al formato `hrnax-v6` y a la transmisión del PLE desde NVMe.
- Prototipado de asistentes multimodales: usar el modelo para tareas image-text-to-text (descripción de imágenes, preguntas sobre capturas o diagramas) aprovechando el codificador visual BF16 bit-exacto del original.
- Evaluación de técnicas de cuantización: servir como referencia para investigadores que comparen recetas PTQ (KL de 0,01264 nats frente al original) o que estudien el impacto del PLE externo en `Q8` frente a BF16.
- Generación de código asistida en local: el modelo conserva la cabeza de salida y los expertos compartidos en `T8`, lo que permite continuaciones de código con alta fidelidad (evaluado en el split de continuación natural de prosa y código).
- Decodificación de alto rendimiento en Apple Silicon: integrar el drafter DFlash2 en INT8 para alcanzar 231,9 tok/s en decodificación especulativa en un M5 Max, adecuado para aplicaciones interactivas de baja latencia.
- Reproducibilidad en pipelines de investigación: el determinismo verificado (0 ULP entre `M=8` y `M=1`, bit-identidad con y sin drafter a temperatura 0) permite usar el modelo en experimentos que exijan resultados repetibles.
- Despliegue de demostraciones experimentales: al ser un pack en desarrollo activo, es adecuado para entornos de laboratorio y pruebas internas, no para producción estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización y de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| KL media (texto natural, 53 secuencias, 27.136 tokens, PLE BF16) | 0,012640 nats |
| KL mediana (mismo split) | 0,001794 nats |
| Coincidencia top-1 (mismo split) | 95,89 % |
| PPL (mismo split) | 4,87 |
| KL media (split `sealed_256`, 131.072 tokens, PLE BF16) | 0,10597 nats |
| Coincidencia top-1 (`sealed_256`, PLE BF16) | 89,77 % |
| KL media (`sealed_256`, PLE Q8) | 0,10787 nats |
| Paridad CPU TwinModel (BF16) | KL ~2e-5, 100 % argmax |
| Invariancia especulativa `M=8` vs `M=1` | 1.986.560 / 1.986.560 logits idénticos |
| Invariancia de chunk (2048 vs 512) | 0,0 max-abs, 0,0 KL |
| Bit-identidad DFlash2 (T=0,0) | 5/5 salidas SHA-256 idénticas |
| Decodificación especulativa (Apple M5 Max, 128 GiB) | 231,9 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: 28,673 GiB de pesos del pack `Q1-128G` (28,700 GiB con todos los ficheros del pack); el objetivo declarado son Macs de 64 GiB o 128 GiB.
- PLE externo: la tabla n-gram BF16 ocupa 38,148 GiB en NVMe (o 19,37 GiB en `Q8` opcional); con `--ple-mode mmap` no consume VRAM cableada, pero requiere espacio en disco y ancho de banda de lectura.
- GPU recomendadas: Apple Silicon exclusivamente, según el autor; probado en Apple M5 Max de 128 GiB con Metal 4. No hay soporte declarado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en Apple Silicon de 64 GiB o 128 GiB; no se contempla ejecución en GPUs NVIDIA de consumo con este formato.
- Opciones de despliegue: runtime Ferro (https://github.com/paragontasx/ferro) con kernels Metal 4 NAX; drafter opcional DFlash2 en INT8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 231,9 tok/s en decodificación especulativa con DFlash2 INT8 sobre M5 Max; el valor sin drafter (`--no-drafter`) aparece truncado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HRNAX-Q1 (este) | 28.112.460.144 reales | No disponible | `hrnax-v6` (T6/T8 + BF16), safetensors | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nominal) | No disponible | BF16 original | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Drafter especulativo, INT8 al cargar | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones del mismo modelo base ni frente a modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental y work in progress: las recetas de cuantización, las pasadas de calibración/QAD y las revisiones del pack pueden quedar obsoletas; no es apto para producción estable.
- Dependencia de un runtime propietario: requiere Ferro y Metal 4; no hay soporte declarado para ecosistemas estándar (vLLM, llama.cpp, TGI), lo que limita la portabilidad.
- Requisito de almacenamiento elevado: además de los ~28,7 GiB del pack, la tabla PLE externa ocupa 38,148 GiB en BF16 (19,37 GiB en Q8) en NVMe.
- Divergencia respecto al original: aunque baja en texto natural (KL 0,01264 nats), en el split `sealed_256` la KL sube a 0,10597 nats y la coincidencia top-1 baja al 89,77 %.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0 heredada, que permite uso comercial, pero el estado experimental y la dependencia de Ferro desaconsejan su uso en entornos comerciales sin validación previa.
- Rendimiento medido en un único hardware (Apple M5 Max de 128 GiB); no hay datos para otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paragonX/Qwen4-35B-A3B-HRNAX-Q1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Ferro: https://github.com/paragontasx/ferro
- Drafter especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Especificación del formato: METHODOLOGY.md dentro del repositorio del modelo
