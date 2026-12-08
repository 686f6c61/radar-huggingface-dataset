# Trecto/Qwen4-35B-A3B-abliterated-BCQ

## Resumen

Qwen4-35B-A3B-abliterated-BCQ es una cuantización del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (con los mecanismos de rechazo eliminados) del Qwen4-35B-A3B de Alibaba. La publica el usuario Trecto bajo licencia Apache 2.0 y emplea BCQ (BC-250-native Quantization), un formato de pesos y suite de códecs diseñados específicamente para hardware AMD RDNA2 con memoria unificada (UMA), en concreto la GPU AMD BC-250 con RADV GFX1013, 40 CUs y 15.34 GiB de memoria unificada.

El modelo conserva la arquitectura híbrida del original: 40 capas que combinan GatedDeltaNet con Qwen Sparse Attention, 256 expertos enrutados (MoE), hyper-connections de 4 flujos y una tabla n-gram PLE de 160 millones de filas. El pack BCQ comprime los pesos del modelo a 11.98 GiB residentes en GPU más 10.13 GiB de tabla PLE mapeada desde host, lo que permite ejecutar un modelo de 35B parámetros totales (3B activos) en una GPU de gama baja con memoria unificada y mantener contexto de hasta 192K tokens.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización extrema (2.670 bits por peso en los expertos enrutados) con verificación de calidad mediante KLD frente a un profesor FP32; por otro, muestra un caso de despliegue de un MoE grande en hardware no convencional mediante un runtime propio (PreonStar, `p36`) sobre Vulkan. El modelo es solo texto (sin codificador visual) y está pensado para ejecutarse con ese runtime concreto, no con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas GatedDeltaNet + Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos, tabla PLE n-gram |
| Parametros totales | 35B (aprox.; 32.21B en expertos enrutados) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 192K tokens (196608) con QSA en BC-250; 32K por defecto en el runtime |
| Tipos de cuantizacion | BCQ propietario: expertos enrutados a 2.670 bpw medios (códecs `pv2` 2.125 bpw, `pv25` 2.625 bpw, `nf4b` 4.125 bpw); trunk `q8r` 8.125 bpw y `q6r` 6.125 bpw; `f16`/`f32`/`bf16` para normas y parámetros auxiliares; tabla PLE en Q4; KV cache `Q8_0` K / `Q4_0` V |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BCQ container con `bcq.json` como manifiesto) + `ple_ngram.bin` (binario Q4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer híbrido con 40 capas que alternan GatedDeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention (QSA), lo que reduce el coste de atención en contextos largos. El bloque MoE contiene 256 expertos enrutados por capa más un experto compartido, con 3B parámetros activos sobre 35B totales. Incorpora hyper-connections de 4 flujos para el flujo residual y una tabla PLE (probablemente "positional language embedding" o n-gram embedding) de 160,003,584 filas que actúa como memoria asociativa externa mapeada desde host.

El proceso de cuantización BCQ aplica códecs nativos de GPU con códecs vectoriales globales 2-D (`cb_gu`, `cb_dn`), rotaciones de signo Hadamard WHT-32 por capa y asignación de bits ponderada por sensibilidad mediante Hessiano (GPTQ secuencial con damping adaptativo por experto y refinamiento de escala LS de 3 iteraciones). El trunk sensible se mantiene en `q8r` (8.125 bpw) y `q6r` (6.125 bpw), mientras que los expertos se comprimen a 2.670 bpw. La tabla PLE se pre-cuantiza a Q4 para mmap de copia cero desde CPU. El `lm_head` usa FlashHead: 512 clusters esféricos k-means × 485, con paridad bit-exacta verificada. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO; la model card solo documenta el proceso de cuantización, no el entrenamiento del modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso (el autor reporta KLD de 0.055 y top-1 del 94.3% en dominio de razonamiento frente al profesor FP32).
- Generación de código (KLD 0.072, top-1 93.4% en dominio de código).
- Procesamiento de documentos y wiki (KLD 0.065 / 0.191 respectivamente).
- Capacidad multilingüe limitada a en y zh (KLD 0.208, top-1 79.9% en dominio multilingüe).
- Decodificación especulativa mediante capa MTP opcional (Multi-Token Prediction, 259.7 MiB) con `--mtp-draft 5 --mtp-margin 1.0`.
- Atención dispersa QSA para contextos largos (hasta 192K).
- Modo "abliterated": se han eliminado los mecanismos de rechazo del modelo original, por lo que no aplica filtrado de contenido.
- No incluye capacidades de visión (los pesos `visual.*` no están en este pack).
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en hardware AMD BC-250: el caso de uso principal es ejecutar un MoE de 35B en una GPU con 15.34 GiB de memoria unificada, algo imposible con cuantizaciones convencionales de 4 bits. El pack BCQ deja headroom para contexto largo al mantener los pesos en 11.98 GiB.
- Procesamiento de documentos largos en local: con 192K de contexto y QSA, se pueden analizar contratos, informes o bases de código extensas en una máquina de gama baja sin depender de la nube.
- Generación de código asistida en entornos aislados: el modelo mantiene buena fidelidad en dominio de código (top-1 93.4% frente al profesor), útil para autocompletado y generación de parches en pipelines de CI/CD locales.
- Investigación sobre cuantización extrema: el pack incluye métricas de KLD, verificación de bit-pack y paridad FlashHead, lo que lo convierte en un caso de estudio reproducible para evaluar códecs de 2.67 bpw en MoE.
- Experimentación con modelos sin censura: al ser "abliterated", sirve para estudiar el comportamiento del modelo sin mecanismos de rechazo en tareas de red teaming y evaluación de seguridad.
- Decodificación especulativa de alto throughput: con MTP se alcanzan ~135-143 t/s en BC-250, adecuado para servir chat interactivo en un único dispositivo.
- Evaluación de runtimes Vulkan: al requerir PreonStar `p36`, es útil para validar el rendimiento de este runtime frente a alternativas en hardware RDNA2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas de fidelidad de cuantización frente al profesor FP32:

| Metrica | Valor |
|---|---|
| KLD eval all-32 (`ref_top64`) | 0.2025 (p99 3.324, top-1 agree 86.9%) |
| KLD eval no-chat | 0.1159 (top-1 agree 89.2%) |
| KLD razonamiento | 0.055 (top-1 94.3%) |
| KLD documentos | 0.065 (top-1 90.5%) |
| KLD código | 0.072 (top-1 93.4%) |
| KLD wiki | 0.191 (top-1 86.1%) |
| KLD multilingüe | 0.208 (top-1 79.9%) |
| Verificación bit-pack (40 capas) | PASS (max_abs_diff ≤ 4.77e-7 trunk, ≤ 3.58e-7 expertos) |
| FlashHead paridad | PASS (0 diffs en 248,320 filas) |
| Throughput BC-250 (decode plano) | ~93-103 t/s |
| Throughput con MTP | ~135-143 t/s |
| Throughput a 123K contexto QSA | ~71.5 t/s |

## Requisitos de hardware

- VRAM estimada: 11.98 GiB residentes en GPU (trunk 1.485 + expertos 10.013 + lm_head 0.481) más 10.13 GiB de tabla PLE mapeada desde host (no ocupa VRAM) y 259.7 MiB opcionales para MTP.
- Hardware objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15.34 GiB de memoria unificada). El formato BCQ está diseñado para esta GPU concreta.
- No está pensado para GPUs NVIDIA (A100, H100, RTX 4090); el runtime PreonStar es Vulkan/RDNA2. No se documenta compatibilidad con CUDA.
- Cabe en consumer GPU solo si se trata de hardware AMD RDNA2 con memoria unificada suficiente; no se garantiza en otras GPUs de consumo.
- Despliegue: exclusivamente mediante PreonStar (`p36`), con soporte BCQ P9+ para FlashHead y MTP. No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: ~93-103 t/s en decode plano, ~135-143 t/s con MTP, ~71.5 t/s a 123K de contexto en BC-250.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-abliterated-BCQ | 35B totales / 3B activos | Hasta 192K | Apache 2.0 | Hugging Face, runtime PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ | 35B totales / 3B activos | Hasta 192K | Apache 2.0 | Hugging Face, runtime PreonStar |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | No disponible | Hugging Face (base sin cuantizar) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face (modelo original) |

No se dispone de datos de rendimiento comparativo (benchmarks estándar) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no incluye codificador visual; no puede procesar imágenes.
- Idiomas limitados a inglés y chino; el rendimiento multilingüe es el más degradado por la cuantización (top-1 79.9%).
- La cuantización a 2.670 bpw en expertos introduce degradación medible: KLD global de 0.2025 y top-1 de 86.9% frente al profesor FP32. No es equivalente al modelo original en fidelidad.
- Requiere el runtime PreonStar `p36` con soporte BCQ P9+; no funciona con herramientas estándar de inferencia.
- El formato está atado a hardware AMD BC-250/RDNA2; la portabilidad a otras GPUs no está documentada.
- Modelo "abliterated" y "uncensored": no aplica filtrado de contenido, lo que implica riesgos de generar contenido dañino o inapropiado en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de veracidad.
- La tabla PLE de 10.13 GiB requiere mmap desde host, por lo que el rendimiento depende del ancho de banda de memoria del sistema.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base "abliterated" puede tener restricciones adicionales no documentadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-abliterated-BCQ
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Variante BCQ sin abliterar: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card)
