# sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1

## Resumen

Qwen3.6-35B-A3B-AMQ5.1-PD1 es una cuantizacion de Qwen3.6-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, preparada para inferencia en Apple Silicon mediante MLX y Metal. La publica el usuario sepsy070716 en Hugging Face y no se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada de los pesos de Qwen3.6-35B-A3B con licencia Apache 2.0.

El paquete combina dos tecnicas de compresion: `ZipfSplitSwitchMLP`, que reparte las capas MoE en 160 expertos "hot" en 4 bits y 96 expertos "cold" en 2 bits (ambos con grupo de 64), y Ridge-GPTQ. El resultado ocupa 17,722 GB en 5 shards frente a los 19,53 GB de la cuantizacion stock de 4 bits, una reduccion de 1,81 GB. Se anade AMQ-PD 1.0, un mecanismo de decodificacion especulativa con rollback O(1) sobre GatedDeltaNet y un drafter `DFlash2`.

Su relevancia es acotada: es una publicacion reciente (29 de diciembre de 2026), con 0 descargas y 0 likes, cuyo interes principal es la demo de compresion agresiva asistida por perfil Zipf de expertos para ejecutar modelos MoE de ~35B en equipos Apple con memoria unificada limitada, como un M4 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GatedDeltaNet (tag `qwen3_5_moe`); cuantizacion MX con perfil Zipf de expertos y Ridge-GPTQ |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (3.000 millones, segun el nombre del modelo) |
| Longitud de contexto | no disponible (la model card menciona pruebas de prefill con 5K tokens, sin declarar el maximo) |
| Tipos de cuantizacion | Mixta: expertos hot en 4 bits (g64), expertos cold en 2 bits (g64); nombre de la cuantizacion AMQ 5.1 |
| Idiomas soportados | no disponible (se mencionan pruebas en coreano e ingles; no hay lista oficial de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 17,722 GB) en formato MLX; requiere el runtime propio incluido en el repo |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento de la base Qwen3.6-35B-A3B: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo relevante de esta ficha es el proceso de cuantizacion posterior. Sobre el modelo base MoE, la cuantizacion AMQ 5.1 aplica un reparto Zipf de expertos por capa MoE: 160 expertos se conservan en 4 bits con grupo de 64 (`n_hot=160`), y los 96 restantes caen a 2 bits con grupo de 64 (`n_cold=96`), asumiendo que un subconjunto pequeno de expertos concentra la mayor parte de la activacion. Encima se aplica Ridge-GPTQ para ajustar los pesos cuantizados.

El repo incluye el runtime completo (`runtime/amq5/`: `quant_ops.py`, `kernels_zipf.py`, `zipf_moe.py`, `qwen36_calib.py`, `build_qwen36_amq51.py`, `qwen36_loader.py`) y el mecanismo AMQ-PD 1.0, que anade decodificacion especulativa con rollback O(1) sobre GatedDeltaNet y un drafter DFlash2. Existe tambien una variante con MTP + PLD (`AMQ-PD 2.0`) en el repo hermano `sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2`, con pesos MTP de 4 bits en `mtp/mtp_qwen36_4bit.safetensors`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: el autor reporta 66/100 en GSM8K greedy (n=100) y 60,33% ± 0,58% en tres semillas.
- Generacion de codigo: aparece una prueba `coding_lru_py` en los benchmarks de decodificacion especulativa y una tarea `5k_code_gen`.
- Instrucciones estructuradas: prueba `json_schema` con salida JSON sobre esquema.
- Enrutamiento de herramientas: el autor reporta 30/30 en routing de texto y 29/30 (96,7%) en routing de voz.
- Multilingue: pruebas en coreano e ingles; no hay declaracion oficial de idiomas.
- Decodificacion especulativa con drafter DFlash2 y opciones MTP/PLD (variante PD 2.0).
- Guarda CJK (`cjk_guard.py`) para filtrar caracteres no deseados en generaciones en coreano.
- Capacidad de tool calling explicita: no declarada como funcion nativa del modelo; el routing de herramientas se evalua como comportamiento, no como soporte de API.

## Casos de uso

- Inferencia local en Mac Apple Silicon con 32 GB de memoria unificada: el modelo cabe con 17,7 GB de pesos y, segun las mediciones del autor, consume 16,82-18,58 GiB de pico en MLX frente a 18,51-20,26 GiB de la version stock de 4 bits.
- Generacion de JSON estructurado: la prueba `json_schema` alcanza 84,28-86,12 tok/s, lo que lo hace utilisable para extraccion de campos y salidas validables en local.
- Asistencia de programacion en local: la tarea `coding_lru_py` se ejecuta a 79,56 tok/s y el repo incluye un ejemplo de generacion de codigo con ventana de 5K tokens (`5k_code_gen`, 31,32-37,56 tok/s).
- Razonamiento matematico de usuario intermedio en local: 66/100 en GSM8K greedy con `max=256` tokens, lo que lo situa como sustituto de una cuantizacion stock si se prioriza velocidad y memoria.
- Enrutamiento de peticiones a herramientas en asistentes de voz: 29/30 en la prueba de routing de voz con prefills de 5K tokens, aprovechable para un clasificador de intenciones sobre transcripciones.
- Asistente conversacional multilingue en coreano con guarda CJK: 24/24 en la prueba de calidad con `--cjk-guard` activado, sin bucles detectados.
- Evaluacion de tecnicas de cuantizacion: el repo incluye scripts de calibracion (`qwen36_calib.py`, `build_qwen36_amq51.py`) y benchmarks JSON, lo que permite reproducir el perfil Zipf en otros modelos MoE.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card y comparan frente a la cuantizacion stock de Qwen3.6 en 4 bits. Las mediciones se hicieron en un M4 con 32 GB de memoria unificada.

| Metrica | Stock Qwen3.6 4-bit (19,53 GB) | Qwen3.6 AMQ 5.1 (17,722 GB) |
|---|---:|---:|
| Etapa 1, coreano (crudo / con guarda CJK) | 24/24 | 23/24 / 24/24 (cjk=0, loop=0) |
| Etapa 2, prefill 5K (media de 3 ejecuciones) | 193,8 tok/s | 244,9 tok/s (+26,4%) |
| Etapa 2, pico de RAM MLX en 5K | 20,264 GiB | 18,582 GiB (-1,68 GiB) |
| Etapa 2, coreano carta / explicacion (M=1) | 15,84 / 16,93 tok/s | 18,17 / 18,71 tok/s |
| Etapa 2, estabilidad a 5K | 18/18 (100%) | 18/18 (100%) |
| Etapa 3, routing de herramientas (texto / voz) | no disponible | 30/30 (100%) / 29/30 (96,7%) |
| Etapa 4, GSM8K n=100 (greedy, max=256) | 56/100 (eos=48, 1409,8 s) | 66/100 (+10,0 pp, eos=60, 1078,6 s) |
| Etapa 4, GSM8K n=100 (tres semillas) | no disponible | 60,33% ± 0,58% (61/60/60, cjk=0) |
| Etapa 4, pico de RAM MLX | 18,507 GiB | 16,820 GiB (-1,69 GiB) |

Decodificacion especulativa con el mismo limite de RAM (`peak=19,02 GiB`):

| Tarea | AMQ-PD 1.0 | AMQ-PD 2.0 (MTP+PLD) | Drafter activo |
|---|---:|---:|---|
| `json_schema` | 84,28 tok/s | 86,12 tok/s | DFlash8 78,6% (m=True) |
| `coding_lru_py` | 79,56 tok/s | 79,15 tok/s | DFlash8 67,2% (m=True) |
| `korean_tech` | 32,61 tok/s | 47,59 tok/s (1,46x) | MTP 81,6% |
| `5k_korean_letter` | 15,09 tok/s | 28,93 tok/s (1,92x) | MTP 52,8% |
| `5k_korean_explain` | 18,59 tok/s | 24,85 tok/s (1,34x) | MTP 70,3% |
| `5k_code_gen` | 31,32 tok/s | 37,56 tok/s (1,20x) | PLD 71,4% |

No hay resultados de MMLU, HumanEval, MMLU-Pro ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: 17,722 GB de pesos en 5 shards; picos medidos de 16,820 GiB (GSM8K) a 19,02 GiB (decodificacion especulativa con drafter).
- Plataforma objetivo: Apple Silicon con MLX y Metal; las mediciones son en un Apple M4 con 32 GB de memoria unificada. No se publica soporte CUDA.
- GPU NVIDIA: no disponible; no se declara compatibilidad con CUDA, por lo que no tiene sentido recomendar A100, H100 ni RTX 4090 con el runtime suministrado.
- Conexion de consumo: si cabe en un Mac con 32 GB de memoria unificada; requiere margen libre para KV cache y para el drafter especulativo (prefill 5K escalo hasta ~18,6 GiB de pico).
- Despliegue: MLX con el loader propio (`runtime/amq5/qwen36_loader.py`, funcion `load_qwen36_amq51`). No hay integracion declarada con vLLM, llama.cpp, Ollama ni TGI (los pesos no son GGUF).
- Rendimiento aproximado: prefill 5K a 244,9 tok/s; decodificacion entre 15 y 84 tok/s segun tarea y drafter; picos de 16,8-19,0 GiB.
- Incertidumbre: los miles de millones de parametros activos (3B) y el contexto maximo real del modelo base no estan verificados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ5.1-PD1 | 35B totales / 3B activos | no disponible | GSM8K n=100 greedy 66/100; prefill 5K 244,9 tok/s; 17,72 GB | apache-2.0 | Hugging Face, solo MLX, 5 shards + runtime |
| Qwen3.6-35B-A3B stock en 4 bits (mismo base) | 35B totales / 3B activos | no disponible | GSM8K n=100 greedy 56/100; prefill 5K 193,8 tok/s; 19,53 GB | apache-2.0 (heredada) | Referencia en la propia model card |
| Qwen3.6-35B-A3B-AMQ6-PD2 (mismo autor) | 35B totales / 3B activos | no disponible | Incluye pesos MTP de 4 bits para AMQ-PD 2.0; sin tabla propia en la informacion disponible | apache-2.0 | Hugging Face, sera publicado por el mismo autor |
| Otros modelos de parametros y tarea comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa fiable se limita al propio modelo base en cuantizacion stock: la AMQ 5.1 reduce 1,81 GB de pesos, sube el prefill un 26,4% y suma 10 puntos en GSM8K, a cambio de una reduccion de calidad en el test crudo en coreano (23/24 frente a 24/24) que se corrige con la guarda CJK. No hay datos comparativos frente a modelos MoE de otros proveedores.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: sin validacion independiente de los resultados publicados.
- Todos los benchmarks los firma el autor del modelo y las tareas son mayoritariamente propias, en coreano y a ventanas de 5K tokens; no hay evaluacion externa ni resultados de benchmarks generales.
- Solo Apple Silicon: requiere MLX y el runtime propietario del repo (`runtime/amq5/`); no hay conversion a GGUF ni soporte declarado para CUDA o ROCm.
- Cuantizacion mixta muy agresiva (expertos en 2 bits): degradacion probable en dominios fuera de la calibracion; el propio autor detecta una ligera perdida en el test de coreano crudo.
- El tag `zipf` implica que la ventaja depende del supuesto de que unos pocos expertos concentran la activacion; en tareas que activan expertos "cold" el impacto de los 2 bits puede ser mayor.
- Riesgo de alucinacion y de bucles: el autor reporta un contador de loops y un valor `eos` bajo en GSM8K (60/100 con limite de 256 tokens), lo que indica terminaciones incompletas en un porcentaje apreciable de ejecuciones.
- La guarda CJK es una mitigacion post-hoc, no de entrenamiento; su activacion cambia el tokenizador de salida y hay que configurarla.
- Idiomas oficiales no declarados: solo hay datos empíricos en coreano e ingles; el comportamiento en castellano no esta evaluado.
- Contexto maximo no documentado; no asumas el contexto nominal de Qwen3.6 sin consultar la ficha del modelo base.
- Licencia Apache 2.0, uso comercial permitido con los deberes habituales de atribucion y aviso de cambios; el repo no documenta el origen exacto de los pesos base ni las diferencias frente a la version oficial de Qwen.
- Los pesos y scripts se distribuyen sin firma ni verificacion de integridad publicada; ejecutar `qwen36_loader.py` implica ejecutar codigo de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1
- Repositorio hermano con pesos MTP (AMQ6-PD2): https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2 (referenciado en la model card)
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
