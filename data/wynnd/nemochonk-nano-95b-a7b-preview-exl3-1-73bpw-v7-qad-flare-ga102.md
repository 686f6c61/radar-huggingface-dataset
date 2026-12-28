# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102 es una cuantizacion extrema de 1,73 bits por peso (bpw) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE hibrido de 95,2B parametros totales y 6,7B activos. La publica el usuario WynnD como un runtime "core" firmado con Ed25519 para la libreria Flare, orientado especificamente a GPU NVIDIA Ampere GA102 (sm_86), como la RTX 3090 de 24 GiB.

El objetivo del artefacto es servir un modelo de 95B con contexto nativo de 1M tokens en una unica GPU consumer de 24 GiB, mediante cuantizacion EXL3 de tres niveles con "Damped MCKP", "Dead-Pair Zeroing", QAD con backbone BF16, embeddings BF16 fijados en RAM del host (1,50 GiB) y decodificacion especulativa MTP-3. Es relevante porque demuestra que modelos MoE de gran tamano pueden ejecutarse en hardware de consumo con perdidas de calidad medidas (KLD FP64 de 0,02723 a 8K) y telemetria QAD publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (segun el modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens nativos (con `--kv-cache-extend 1M`) |
| Tipos de cuantizacion | EXL3 1,73 bpw (3-Tier Damped MCKP + Dead-Pair Zeroing + QAD), 8-bit en tags |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (runtime Flare, ga102-tp1) |
| Tamano del repo | 25,0 GB |
| Hardware objetivo | GPU GA102 sm_86 de 24 GiB+ (RTX 3090, 3090 Ti, A6000) |
| Libreria | flare |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE hibrido con 95,2B parametros totales y 6,7B activos, lo que permite una inferencia con coste computacional cercano a un modelo de ~7B pese a la capacidad total almacenada. Sobre este base, el checkpoint aqui publicado aplica una cuantizacion EXL3 de 1,73 bpw en tres niveles ("Damped MCKP") combinada con "Dead-Pair Zeroing", QAD (Quantization-Aware Distillation) con backbone BF16 y una re-cuantizacion densa 5/5.

El artefacto es un "runtime core" firmado con Ed25519 para Flare en configuracion ga102-tp1 (tensor parallel 1), con `max_concurrency=2`, `prefill_chunk_size=512` y `mtp_draft_tokens=3`. La decodificacion especulativa MTP-3 acelera la generacion, y los embeddings BF16 se mantienen fijados en RAM del host (1,50 GiB) para liberar VRAM. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento de multiples pasos y contexto muy largo (hasta 1M tokens con la extension de cache KV).
- Generacion de codigo (evaluado con LiveCodeBench-60: 85,0% de aciertos).
- Razonamiento cientifico y de conocimiento (GPQA Diamond: 88,38%).
- Decodificacion especulativa MTP-3 integrada para reducir latencia.
- Soporte de concurrencia limitada (max_concurrency=2) en la configuracion ga102-tp1.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: con 1M tokens de contexto nativo, el modelo puede procesar libros completos, bases de codigo o expedientes largos sin fragmentacion, algo inviable en modelos de contexto reducido.
- Asistente de programacion local en estacion de trabajo: la cuantizacion a 1,73 bpw permite ejecutar un modelo de 95B en una RTX 3090, habilitando autocompletado, revision y generacion de codigo (85% en LiveCodeBench-60) sin depender de la nube.
- Razonamiento cientifico y tecnico: el 88,38% en GPQA Diamond lo hace util para asistencia en preguntas de fisica, quimica y biologia en entornos de investigacion con requisitos de privacidad.
- Atencion al cliente multilingue: cubre 10 idiomas y conversaciones de multiples turnos con contexto largo, adecuado para soporte tecnico que requiere recordar historial extenso.
- Procesamiento de codigo en pipelines de CI/CD: puede integrarse en revisiones automatizadas de cambios o generacion de tests, aunque la concurrencia limitada a 2 restringe el throughput en entornos de alto volumen.
- Analisis de registros y trazas largas: el contexto de 1M tokens permite correlacionar eventos distribuidos en ficheros de log masivos sin resumen previo.
- Evaluacion de modelos y telemetria QAD: el autor publica un archivo de telemetria vivo (qad.wynndrahorad.com) que permite auditar la fidelidad de la cuantizacion frente al modelo sin cuantizar.

## Benchmarks y rendimiento

| Metrica | V7 (1,73bpw-v7-QAD) | V5 (1,78bpw-QAD) | Notas |
|---|---:|---:|---|
| KLD FP64 asistente 8K | 0,02723 (-23,2%) | 0,03547 | 94,81% Top-1 |
| KLD FP64 asistente GPQA 24 items | 0,06611 (-15,4%) | 0,07813 | 91,14% Top-1 |
| GPQA neutral 198 items, MTP tau(s) | 1,6334 | 1,6187 | Teacher ceiling 1,6429 |
| Estonia (~136K, 30 runs) | 30/30 (100%) | 30/30 (100%) | Avg 1.500 tokens |
| LAVD (48K, 10 runs) | 10/10 (100%) | 10/10 (100%) | Avg 9.768 tokens |
| LiveCodeBench-60 (64K) | 51/60 (85,0%) | 49/60 (81,7%) | Hard 75,0%, Medium 100% |
| GPQA Diamond (198/198) | 175/198 (88,38%) | 180/198 (90,91%) | Bio 63,2%, Chem 87,1%, Phys 95,3% |

## Requisitos de hardware

- VRAM: disenado para caber en 24 GiB (RTX 3090 / 3090 Ti / A6000). El checkpoint pesa 25,0 GB en disco; los embeddings BF16 (1,50 GiB) se fijan en RAM del host.
- GPU recomendadas: NVIDIA GA102 sm_86 (RTX 3090, RTX 3090 Ti, RTX A6000). No se indica compatibilidad con otras arquitecturas en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GiB.
- Despliegue: runtime Flare (`flare models download`, `flare run --kv-cache-extend 1M`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; se menciona decodificacion especulativa MTP-3 (mtp_draft_tokens=3), max_concurrency=2 y prefill_chunk_size=512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102 | 95,2B (6,7B activos) | 1M | EXL3 1,73 bpw | mistral-5-ecosystem-open-weight-license | 1x RTX 3090 24 GiB |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102 | 95,2B (6,7B activos) | 1M | EXL3 1,73 bpw | mistral-5-ecosystem-open-weight-license | 1x RTX 3090 24 GiB |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD (V5) | 95,2B (6,7B activos) | no disponible | EXL3 1,78 bpw | no disponible | no disponible |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,73 bpw introduce perdida de calidad medible (KLD FP64 de 0,02723 a 8K y 0,06611 en GPQA), aunque el autor la reporta como la mejor de la serie.
- El rendimiento en GPQA Diamond cae ligeramente respecto a V5 (88,38% vs 90,91%), aunque el autor indica que la diferencia no es estadisticamente significativa (McNemar p=0,3593).
- El artefacto esta atado a hardware GA102 sm_86; no se garantiza su funcionamiento en otras GPU sin recompilacion.
- La concurrencia maxima indicada es 2, lo que limita el uso en entornos de produccion de alto trafico.
- Requiere la libreria Flare y verificar `publisher.json` (firma Ed25519) antes de ejecutar.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license); deben revisarse las restricciones de uso comercial en el fichero LICENSE.md del repositorio.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- El recuento de parametros no esta verificado por la plataforma; no deben inferirse tamanos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102
- Checkpoint EXL3 fuente: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD
- Core hermano V8 EidoCal: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102
- Archivo de telemetria QAD: https://qad.wynndrahorad.com/nemochonk-v7/
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card, sin URL directa en la informacion proporcionada)
