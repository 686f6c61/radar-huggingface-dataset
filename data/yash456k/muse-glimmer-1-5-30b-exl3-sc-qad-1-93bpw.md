# yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw es una cuantizacion de tercera generacion (formato EXL3-SC) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario yash456k. Se trata de una cuantizacion mixta de 1,93 bits por peso (bpw) media que reduce los pesos del decodificador de texto en GPU hasta 6,75 GB, lo que permite ejecutar un modelo de 30B en GPUs de consumo de 8 GB con contextos largos.

El punto diferencial frente a una PTQ convencional es el paso de destilacion consciente de la cuantizacion (QAD) sobre las escalas Hadamard (`suh`/`svh`) y los pesos RMSNorm, sin anadir bytes adicionales al checkpoint: la huella en GPU es identica a la de la PTQ previa, pero mejora la perplejidad en WikiText-2 de 8,48 a 8,15 y la tasa de aciertos en tareas agente multi-turno. El modelo esta orientado a tool calling, uso agentico y contextos de hasta 262.144 tokens, con torre de vision cuantizada a 4 bits y soporte de decodificacion especulativa mediante un modelo borrador DFlash-2.

Su relevancia actual es practica: demuestra que un modelo de 30B con ventana de 256K puede caber en 8-12 GB de VRAM usando cuantizacion mixta agresiva combinada con QAD, sin salirse del formato stock de ExLlamaV3 y por tanto compatible con TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con 13 capas de atencion Global NoPE (verificar variantes en el modelo base; no disponible en detalle) |
| Parametros totales | 5.204.654.464 (metadatos del Hub, pesos cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | EXL3-SC (trellis, codebook `mul1`) a 1,93 bpw medio; `lm_head` en 4 bpw (H4); torre de vision en 4 bits; escalas y normas destiladas (QAD) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en 2 shards (10,41 GB en disco) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de la familia Muse-Glimmer, con 13 capas de atencion Global NoPE (65 proyecciones) que el autor fija a un minimo de 3,0 bpw para no degradar la atencion de largo alcance. El proceso de cuantizacion combina dos fases: una PTQ de ExLlamaV3-SC a 1,93 bpw con sensibilidad mezclada 40/60 entre uso general y tool calling en formato Harmony, fijando el `lm_head` a 4 bpw y la torre de vision a 4 bits; y una segunda fase de QAD "zero-byte" que destila los logits (perdida KL + JSD) desde el profesor en BF16 sobre 2,10 millones de tokens de codigo, uso de herramientas Harmony, prosa y razonamiento matematico extrapolados a un conjunto de validacion OOD de 4 dominios de 131K tokens.

La innovacion principal es que el QAD solo actualiza las escalas Hadamard preexistentes y los pesos de RMSNorm, manteniendo el diseno del checkpoint y la huella de memoria identica byte a byte (+0 bytes frente a la PTQ). Los 720 tensores trellis, `lm_head`, `embed_tokens` y los 1.718 tensores de vision son identicos a la PTQ; la mejora se consigue sin overhead adicional.

## Capacidades
- Generacion de texto y razonamiento en cadena, con posibles etiquetas think segun la model card del modelo base.
- Tool calling y function calling en formato Harmony, con un suite interno de 24 tareas multi-turno que combina terminal y DeepSWE.
- Uso agentico con hasta 12 tareas terminal resueltas y 9/12 en DeepSWE (contexto de 4.096 tokens por turno, SC-QAD).
- Razonamiento de codigo y matematicas (entrenado con datos de matematica, salida de codigo como prioritarias).
- Capacidades de vision (TORRE de 4 bits, 1.718 tensores), opcional.
- Contexto largo de 262K, con recuperacion needle validada a 65K de distancia con Q4 KV.
- Multilingue: no especificado por el autor (idiomas no disponibles).
- Decodificacion especulativa con borrador DFlash-2 (modelo `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw`), que acelera hasta 2,36x en tareas de codigo agentico.

## Casos de uso
- Agentes terminal en produccion: el suite interno muestra 12/12 en tareas terminal con 4.096 tokens/turno y 0 errores de herramienta, por lo que puede utilizarse como policy model de un agente CLI ejecutando comandos en un sandbox con contexto largo.
- Atencion al cliente con contexto largo: 262K tokens permiten cargar historiales extensos y politicas internas, manteniendo 6,75 GB de pesos en GPU y hasta ~100K tokens con KV Q4 en una RTX con 8 GB.
- Automatizacion de tareas de desarrollo (DeepSWE): 9/12 tareas resueltas en el benchmark interno; integraria como backend de un agente de edicion de codigo con tool calling Harmony.
- Analisis de documentos extensos con vision: la torre de vision a 4 bits permite extraer informacion de capturas o PDFs renderizados y combinarlo con el contexto de 262K.
- Generacion de codigo con veracidad: es preferible cuantizar en SC-QAD que en PTQ pura porque la tasa de Top-1 en el slice de codigo sube +10,85 puntos; sirve para entornos donde no se puede ejecutar BF16.
- Despliegue en hardware de consumo: el repo permite ejecutar un modelo de 30B en GPUs de 8 GB (RTX 3060/4060/4060 Ti 8 GB) con KV Q4 a ~98-100K de contexto, algo imposible con un 30B denso en FP16.
- Evaluacion offline y experimentacion: con ExLlamaV3 >= 1.7.6 y TabbyAPI se puede levantar un endpoint local con endpoints tipo OpenAI para hacer pruebas de agentes sin coste de API.

## Benchmarks y rendimiento
WikiText-2 frente a BF16 (`exllamav3 eval/model_diff.py -r 10 -l 2048`):

| Modelo | Pesos GPU | PPL | Top-1 | KL mediana | KL media | KL p90 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 Teacher | n/a | 6,04 | 100,00% | 0,000 | 0,000 | 0,000 |
| Stage A PTQ (1,93 bpw) | 6,75 GB | 8,48 | 75,46% | 0,187 | 0,419 | no disponible |
| SC-QAD (1,93 bpw, +0 B) | 6,75 GB | 8,15 | 77,50% (+2,04 pts) | 0,143 (-23,5%) | 0,361 (-14,0%) | 0,840 |

Validacion OOD 4 dominios (131K tokens, Step 0 a Step 128):
- KL global: 0,2934 -> 0,2219 (-24,4%).
- KL en posiciones assistant: 0,0955 -> 0,0667 (-30,1%).
- Top-1 agreement en alta entropia: 57,30% -> 66,00% (+8,70 pts); slice de codigo 53,48% -> 64,33% (+10,85 pts).
- Top-1 en tokens especiales Harmony: 90,46% -> 95,57% (+5,11 pts).

Suite interno de 24 tareas multi-turno Harmony (12 terminal + 12 DeepSWE, greedy, 32K ctx):

| Modelo | Max tokens/turno | Resueltas | Terminal | DeepSWE | Errores tool | Errores parse | Corte length | Turnos medios | Velocidad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stage A PTQ | 2.048 | 16/24 | 12/12 | 4/12 | 0 | 2 | 3 | 5,25 | 125,3 tok/s |
| SC-QAD | 2.048 | 18/24 | 12/12 | 6/12 | 0 | 1 | 1 | 5,92 | 137,9 tok/s |
| Stage A PTQ | 4.096 | 20/24 | 12/12 | 8/12 | 1 | 0 | 0 | 6,25 | 140,3 tok/s |
| SC-QAD | 4.096 | 21/24 (87,5%) | 12/12 | 9/12 | 0 | 0 | 0 | 5,62 | 142,9 tok/s |

Decodificacion especulativa con DFlash-2 (RTX PRO 6000 Blackwell, greedy):

| Categoria | Baseline | DFlash-2 | Speedup | Aceptados/Draft |
|---|---:|---:|---:|---:|
| Agentic, codigo | 105,19 tok/s | 248,24 tok/s | 2,36x | 7,03/15,00 |
| Agentic, curl | 103,70 tok/s | 136,54 tok/s | 1,32x | 3,34/15,00 |
| Traduccion | 106,22 tok/s | 190,84 tok/s | 1,80x | 5,21/15,00 |
| Traduccion (razonamiento) | 106,31 tok/s | 195,42 tok/s | 1,84x | 5,17/15,00 |
| Repeticion trivial | 109,91 tok/s | 340,06 tok/s | 3,09x | 10,64/15,00 |
| Codigo | 110,33 tok/s | 97,15 tok/s | 0,88x | 2,22/15,00 |
| Creativo | 109,26 tok/s | 85,10 tok/s | 0,78x | 1,80/15,00 |
| Creativo (razonamiento) | 108,50 tok/s | 87,10 tok/s | 0,80x | 1,87/15,00 |

No se han publicado resultados de benchmarks oficiales de openEvals en la informacion disponible; los datos anteriores son internos del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: 6,75 GB de pesos en GPU (6,08 GB decodificador + 0,67 GB `lm_head`); a 262K contexto se estiman 11,85 GB con KV FP16. `embed_tokens` (2,69 GB en BF16) se queda en RAM del sistema.
- Con KV FP16 a 16.384 de contexto: 6,74 GiB asignados, 7,35 GiB pico, 7,51 GiB reservados, cabe en GPU de 8 GB.
- Con KV Q4 a 131.072: 6,99 GiB decode pico, 7,24 GiB prefill pico, 7,31 GiB reservados, 8,05 GiB total del proceso (NVML). Cabe en 8 GB hasta ~98-100K de contexto.
- Recomendacion por GPU: RTX 3060/4060 8 GB para hasta ~100K con KV Q4; GPUs de 12-16 GB (RTX 4070/4080, RTX 3090, RTX A4000) para 262K completos, incluyendo FP16 KV + borrador DFlash-2; A100/H100 no son necesarias, se probo en RTX PRO 6000 Blackwell para decodificacion especulativa.
- Opciones de despliegue: ExLlamaV3 >= 1.7.6 (formato nativo), TabbyAPI construida sobre ExLlamaV3 >= 1.7.6; vLLM y llama.cpp no soportan este formato EXL3-SC.
- Latencia y throughput: 105-110 tok/s de baseline sin borrador; 137,9-142,9 tok/s con borrador DFlash-2 en tareas agenticas; picos de 248,24 tok/s en agentico-codigo y hasta 340,06 tok/s en repeticion trivial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw (este) | ~5,2B densos, 30B efectivos | 262.144 | 8,15 | apache-2.0 | HF (EXL3) |
| Muse-Glimmer-1.5-30B EXL3-SC ToolCal 1.88bpw | 30B | 262.144 | no disponible | apache-2.0 | HF (EXL3, 8 GB) |
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw (DFlash-2) | borrador | no disponible | no disponible | no disponible | HF (EXL3) |
| meta-models/Muse-Glimmer-1.5-30B BF16 (profesor) | 30B | 262.144 | 6,04 | apache-2.0 | HF |

## Limitaciones y advertencias
- La perdida frente al BF16 es sustancial: PPL 8,15 vs 6,04, Top-1 77,50% frente a 100%. No es equivalente a BF16 para tareas sensibles.
- Riesgo de alucinacion elevado por el bajo ancho de bits (1,93 bpw medio); el `lm_head` a 4 bpw y las capas NoPE a 3,0 bpw reducen el dano en tool calling y atencion de largo alcance, pero no lo eliminan.
- El autor indica explicitamente que los benchmarks de agentes son internos y que no son puntuaciones oficiales de openEvals.
- No se han especificado los idiomas soportados; el entrenamiento de QAD usa principalmente datos en ingles (codigo, Harmony, prosa, matematicas). No asumir buen rendimiento en castellano.
- La licencia apache-2.0 permite uso comercial siempre que se conserve el aviso; verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detalla en la informacion disponible.
- Dependencia estricta de ExLlamaV3 >= 1.7.6 y TabbyAPI; no hay soporte para llama.cpp, Ollama ni vLLM, lo que limita la portabilidad y el numero de servidores de inferencia compatibles.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de produccion.
- La decodificacion especulativa empeora el rendimiento en generacion creativa (0,78x-0,80x) y en codigo no agentico (0,88x); usar borrador solo en tareas agenticas o de traduccion.
- El contexto maximo de 262K exige Q4 KV y GPUs de 12-16 GB; en 8 GB practica por debajo de ~100K.
- El `lm_head` en H4 y la torre de vision a 4 bpw son puntos de precision adicionales que pueden degradar tareas de vision fina y clasificacion.

## Enlaces
- Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.94bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GitHub con configs: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal
- Hermano 1.88 bpw: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-ToolCal-1.88bpw
- Borrador DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
