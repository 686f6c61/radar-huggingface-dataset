# qwegnai/Qwen4-35B-A3B-QAT-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-QWP_4 es un pack de cuantizacion con entrenamiento consciente de cuantizacion (QAT) publicado por el usuario qwegnai sobre el modelo base Qwen/Qwen4-35B-A3B. El modelo base es un MoE hibrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atencion QSA comprimida, 256 expertos enrutados (8+1 activos), vision tower Qwen4 y una ventana de contexto maxima de 1M tokens. El pack esta disenado especificamente para el runtime Qwegn (v0.48.2+), un motor de inferencia para Apple Silicon sin dependencias de Python ni C en tiempo de ejecucion.

La relevancia de esta publicacion radica en que aplica QAT en lugar de solo PTQ: se entrenaron 43,29 M de parametros LoRA (rank 16, alpha 32) durante 90 pasos sobre memoria unificada de Apple Silicon, con destilacion forward_kl contra logits BF16 del profesor, para reducir la perdida de fidelidad que introduce la cuantizacion 4-bit. El resultado empaquetado ocupa 31,25 GiB (20,35 GiB de backbone HQ4_G64 mas 10,90 GiB de tabla PLE VQ2_G32).

El modelo esta pensado para despliegue local en hardware Apple (M1 a M5+) con memoria unificada, ofreciendo vision, razonamiento, generacion de codigo y contexto largo con decodificacion especulativa nativa (MTP). Su licencia Apache 2.0 y su formato propietario .qwp lo atan al ecosistema Qwegn, lo que limita su uso fuera de ese runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet con sigmoid output gating + 10 QSA con Key-Pool comprimido), 4-branch Hyper-Connections (hc_lowrank=256), MTP-1 nativo, ViT Qwen4 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, 8+1 de 256 expertos enrutados) |
| Longitud de contexto | 1M tokens (maximo); seleccion coarse e-means-4096 por encima de 262.144 tokens |
| Tipos de cuantizacion | HQ4_G64 (4-bit uniforme, 583 planos cuantizados, 82 stacks 3D expert_hq4); PLE en VQ2_G32; 752 tensores en BF16 (norms, embeddings, routers, vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .qwp (Qwegn Weight Pack); repo de 33,6 GB, archivo model.qwp de 20,35 GiB mas tabla PLE de 10,90 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas: 30 capas Gated DeltaNet con gating sigmoide en la salida y 10 capas QSA con Key-Pool comprimido (compress=4, blockTopK=2048). El enrutamiento usa 256 expertos con 8+1 activos por token. Incorpora Hyper-Connections de 4 ramas con rango bajo de 256, una capa PLE en el indice 2, decodificacion especulativa MTP-1 nativa y un vision tower Qwen4. El contexto maximo es de 1M tokens.

El proceso QAT se ejecuto con Qwegn-Gym durante 90 pasos sobre memoria unificada de Apple Silicon (pico de 41,90 GiB UMA, 52,6 minutos). Se entrenaron 43.292.672 parametros LoRA (rank 16, alpha 32) que cubren atencion, MLP, experto compartido, Hyper-Connections, PLE y 4 capas coda. La receta combina cuantizacion falsa HQ4_G64 con 12 pasos de warmup y router excluido, destilacion forward_kl contra logits top-64 BF16 cacheados del profesor (2.286 filas, 1.419.118 tokens supervisados), mas terminos CE (0,12), stop_guard (0,5) y direct_anchor (1,0). El resultado alcanza una similitud coseno de pesos de 0,9961 y un SQNR de 21,05 dB (MSE 6,1e-6).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (la model card menciona etiquetas think).
- Generacion de codigo: evaluado en HumanEval y MBPP con resultados medidos.
- Matematicas y problemas de olimpiada: evaluado en OlympiadBench.
- Vision: pipeline image-text-to-text con ViT Qwen4; soporta flag --no-load-vision para desactivar la carga del tower visual.
- Contexto largo: hasta 1M tokens con atencion QSA comprimida y seleccion coarse por encima de 262.144 tokens.
- Decodificacion especulativa: MTP nativo con backend standard y borradores configurables (--mtp-drafts 3); soporta PLD hibrido para contextos repetitivos.
- Cache de prefijos: warm prefix caching en RAM y Cold SSD prefix caching (--ssd-cache-limit).
- Streaming de PLE: modo --stream-ngrams para hosts con memoria unificada limitada (36-64 GB).
- Concurrencia: decodificacion en 4 streams concurrentes medida.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento local en Mac: el modelo permite ejecutar tareas de razonamiento complejo en un Apple M5 Max de 128 GB sin GPU dedicada, gracias al runtime Qwegn y al formato HQ4_G64 que reduce el peso a 31,25 GiB.
- Asistencia de codigo en IDE: con HumanEval en 90,2% y MBPP en 87,8% en modo no_thinking, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sobre macOS.
- Analisis de documentos largos con vision: la ventana de 1M tokens y el ViT Qwen4 permiten procesar PDFs escaneados, informes extensos o bases de codigo completas en una sola pasada, con seleccion coarse para contextos superiores a 262.144 tokens.
- Edicion de codigo repetitiva con decodificacion especulativa: el modo Speculative Predictable alcanza 426,7 tok/s y 7,38 tok/step en contextos de copia de codigo, lo que lo hace util para refactorizaciones masivas y tareas de code_edit.
- Razonamiento matematico y cientifico: con OlympiadBench al 60% en el subset hard50 y llmprobe-hard50 al 84%, sirve para resolver problemas de competicion y analisis cuantitativo en local.
- Despliegue en estaciones de trabajo con memoria unificada limitada: el modo --stream-ngrams y el streaming de PLE por CPU pread permiten ejecutar el modelo en hosts de 36-64 GB UMA preservando el cache de prefijos.
- Servicio concurrente ligero: con 263,6 tok/s en 4 streams concurrentes, puede atender varias sesiones de chat o agentes en una sola maquina Apple.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Max (128 GB UMA, Qwegn v0.48.2, --kv-mode q4 --temperature 0 --mtp-backend standard --mtp-drafts 3), comparando QAT frente a PTQ:

| Benchmark / metrica | PTQ (QWP_4) | QAT (QAT-QWP_4) | Delta |
|---|---|---|---|
| Precision en razonamiento A/B (24 x 2 rondas) | 88,89% | 100,00% | +11,11 pp |
| Tokens de thinking medios (A/B) | 351,3 tok | 193,5 tok | -44,92% |
| Tiempo de razonamiento A/B | 91,80 s | 72,79 s | 1,26x mas rapido |
| Paridad en modo directo (A/B) | 83,33% (7,16 s) | 83,33% (6,05 s) | -15,5% tiempo |
| Speculative Predictable | 419,7 tok/s (7,25 tok/step) | 426,7 tok/s (7,38 tok/step) | +1,7% |
| Speculative Novel Decode | 152,5 tok/s | 181,8 tok/s | +19,2% |
| Decodificacion concurrente 4 streams | 257,5 tok/s | 263,6 tok/s | +2,4% |
| llmprobe-hard50 | 37/50 (74,0%, 762,7 s) | 42/50 (84,0%, 414,5 s) | +10,0 pp, 1,84x |
| OlympiadBench (hard50) | 3/10 (30,0%) | 6/10 (60,0%) | 2,00x |
| llmprobe-code100 | 71/100 | 74/100 | +3,0 pp |
| EvalPlus HumanEval (n=164, no_thinking) | 147/164 (89,6%, 297,0 s) | 148/164 (90,2%, 193,5 s) | +0,6 pp, 1,53x |
| EvalPlus MBPP (n=378, no_thinking) | 332/378 (87,8%, 757,2 s) | 332/378 (87,8%, 610,8 s) | 1,24x |
| API Conformance (chat, responses, messages) | 89/89 (100%) | 89/89 (100%) | sin cambio |

Fidelidad frente al BF16 original:

| Metrica | BF16 original | PTQ HQ4_G64 | QAT HQ4_G64 |
|---|---|---|---|
| KL vs original (eval 24 filas) | 0,0000 | 0,0658 | 0,0950 (0,0774 en paso 90) |
| NLL de calibracion | 0,9805 | 0,9816 | 0,8316 |
| Perplejidad de calibracion | 2,666 | 2,669 | 2,297 (-13,9% vs PTQ) |
| Similitud coseno de pesos / SQNR | 1,0000 | no disponible | 0,9961 / 21,05 dB |

## Requisitos de hardware

- VRAM/UMA: 31,25 GiB en total con PLE residente en GPU; 20,48 GiB en modo backbone-only con --stream-ngrams.
- Memoria de entrenamiento QAT: pico de 41,90 GiB UMA.
- GPU recomendadas: Apple Silicon M1 a M5+ con memoria unificada; el M5 Max de 128 GB es la referencia de las mediciones.
- Cabe en consumer GPU: si, en configuraciones Apple con al menos 36-64 GB UMA (con streaming de PLE); con PLE residente se recomienda 64 GB o mas.
- Opciones de despliegue: exclusivamente el runtime Qwegn v0.48.2+ (formato .qwp); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 426,7 tok/s en Speculative Predictable, 181,8 tok/s en Speculative Novel Decode, 263,6 tok/s en 4 streams concurrentes sobre M5 Max.
- Latencia: 72,79 s para razonamiento A/B y 6,05 s en modo directo (mediciones sobre M5 Max).
- Almacenamiento: repo de 33,6 GB; soporta Cold SSD prefix caching con --ssd-cache-limit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 (este) | 35B totales, 3B activos | 1M | Apache 2.0 | .qwp / Qwegn | Hugging Face, 18 descargas |
| Qwen4-35B-A3B-QWP_4 (PTQ) | 35B totales, 3B activos | 1M | Apache 2.0 | .qwp / Qwegn | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | 1M | Apache 2.0 | safetensors / generico | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El formato .qwp solo es compatible con el runtime Qwegn v0.48.2 o superior; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware Apple Silicon; no esta pensado para GPU NVIDIA o AMD.
- El KL frente al BF16 original es de 0,0950 (0,0774 en el paso 90), superior al del PTQ (0,0658); el QAT prioriza perplejidad de calibracion y precision de razonamiento sobre fidelidad KL pura.
- La evaluacion se limita a conjuntos pequenos (24 filas de calibracion, 50 items en llmprobe-hard50, 10 en OlympiadBench hard50); los resultados pueden no generalizar.
- El modo thinking puede incrementar el consumo de tokens y la latencia; en modo directo la precision A/B es del 83,33%, inferior al modo razonamiento.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad; no disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- Idiomas soportados no documentados; la model card no detalla cobertura multilingue.
- El modelo tiene solo 18 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.
- La decodificacion especulativa MTP tiene profundidad de cadena limitada a 1 salvo que se use la variable QWG_MTP_CHAIN.
- En hosts de 36-64 GB UMA, el streaming de PLE por CPU puede reducir el rendimiento; se puede desactivar con --no-stream-ngrams a costa de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Qwegn: https://github.com/qwegnai/qwegn
- Documentacion de cuantizacion: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
