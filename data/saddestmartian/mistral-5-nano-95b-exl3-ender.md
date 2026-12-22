# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER es un paquete de pesos cuantizados en formato propietario `.jane` para el runtime Phylotic, derivado del modelo Mistral-5-Nano-95B-A7B-Preview de Mistral AI (95B parametros totales, 7B activos, arquitectura Latent-MoE con 512 expertos). Lo publica el usuario saddestmartian y esta optimizado para ejecucion single-GPU en NVIDIA Blackwell (sm_120a), concretamente una RTX 5090 de 32 GB.

El bundle incluye los pesos del modelo objetivo en cuantizacion EXL3 `mul1` a 2,12 bpw (25,26 GiB), un drafter especulativo Tree-DFlash2 de 5 capas en NVFP4 (0,81 GiB) y el tokenizer. Su relevancia radica en que permite servir un modelo MoE de 95B con contexto GPU-residente de hasta 1M tokens en una unica GPU de consumo, con decodificacion especulativa exacta (TVD=0) y aceleracion de edicion de codigo mediante SAM K=63.

El modelo esta distribuido bajo la Mistral 5 Ecosystem Open-Weight License, con clausulas especificas sobre Model-as-a-Service e ingresos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE (512E, 32 GDP / 8 Sparse MQA) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 512K (K8V8) / 1M (K4V4), GPU-residente |
| Tipos de cuantizacion | EXL3 mul1 2,12 bpw (objetivo); NVFP4 (drafter) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.jane` (JANEv001, alineacion 256 bytes) |

## Arquitectura y entrenamiento

El modelo base es Mistral-5-Nano-95B-A7B-Preview, un transformer MoE con 512 expertos y 7B parametros activos por token. La variante aqui publicada es un derivado cuantizado (EXL3 `mul1` 2,12 bpw) obtenido a traves de las cadenas `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` y `Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal del bundle es el drafter especulativo Tree-DFlash2 (5 capas, NVFP4, B=8), que logra decodificacion especulativa exacta con TVD=0. Se anade SAM K=63 para aceleracion de edicion de codigo y una gestion de contexto GPU-residente con dos presets: 512K en K8V8 (30,70 GiB de VRAM) y 1M en K4V4 (31,17 GiB de VRAM).

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 1M tokens).
- Edicion y generacion de codigo con aceleracion especifica (SAM K=63).
- Decodificacion especulativa exacta mediante Tree-DFlash2 (TVD=0).
- Capacidades de instrucciones evaluadas en IFEval (96,7% en el ledger reportado).
- Razonamiento matematico y cientifico evaluado en GPQA y MMLU-Pro.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Edicion de codigo a gran escala: el bundle con SAM K=63 alcanza 1.994-2.565 t/s en tareas de edicion, adecuado para asistentes de refactorizacion en IDE con latencia muy baja.
- Analisis de repositorios completos: con 1M tokens de contexto GPU-residente (K4V4, 31,17 GiB) se pueden cargar codebases enteras para preguntas y modificaciones sin recuperacion externa.
- Servicio de inferencia single-GPU en produccion: 550 t/s medios y 725 t/s pico en RTX 5090 permiten atender cargas interactivas con un unico acelerador de consumo.
- Razonamiento cientifico y QA tecnico: GPQA 85,0% y MMLU-Pro 76,2% en el ledger de 154 items lo hacen viable para asistencia en dominios tecnicos.
- Generacion de codigo competitivo: LCB v6 91,7% (11/12) en el ledger reportado, util para pipelines de evaluacion y generacion de soluciones.
- Seguimiento de instrucciones en produccion: IFEval 96,7% (58/60) indica fiabilidad alta en tareas de formato y restricciones explicitas.
- Despliegue con arranque rapido: cold boot de 4,42 s y TTFT de 11,1 ms en prompts cortos facilitan entornos efimeros y serverless.

## Benchmarks y rendimiento

Resultados verificados en 1x RTX 5090 32 GB (sm_120a, c=1), ledger de 154 items, EXL3 2,12 bpw, K8V8, 68K, T=0,6:

| Benchmark | Resultado |
|---|---|
| Ledger global | 135/154 (87,7%), 0 capped |
| MMLU-Pro | 32/42 (76,2%) |
| GPQA | 34/40 (85,0%) |
| IFEval | 58/60 (96,7%) |
| LCB v6 | 11/12 (91,7%) |
| Subconjunto adicional | 101/114 (88,6%) |

Rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Decodificacion especulativa (media) | 550,1 t/s |
| Decodificacion especulativa (pico) | 725,7 t/s |
| Edicion de codigo (SAM K=63) | 1.994-2.565 t/s |
| Decodificacion plana T=1 | 424,6 t/s (363-378 t/s a 64K) |
| Prefill frio 4K / 16K / 64K / 1M | 17,2K / 16,9K / 16,2K / 4,0K pp/s |
| TTFT corto frio (<128 tok) | 11,1 ms |
| TTFT caliente 16K | 4,6-9,6 ms |
| TTFT caliente 934K (2 turnos) | 11,05 ms |
| Needles 512K / 1M | 3/3 PASS |
| Cold boot | 4,42 s |

## Requisitos de hardware

- VRAM: 25,26 GiB para pesos EXL3 + 0,81 GiB para drafter; 30,70 GiB con contexto 512K K8V8 y 31,17 GiB con 1M K4V4.
- GPU recomendada: NVIDIA RTX 5090 32 GB (Blackwell, sm_120a). Otras GPUs Blackwell con >=32 GB de VRAM son candidatas; GPUs no sm_120a no estan soportadas por este bundle.
- No cabe en GPUs de consumo con menos de 32 GB (p. ej. RTX 4090 24 GB) sin reducir contexto o cambiar de preset.
- Despliegue: runtime Phylotic (`phylotic pull mistral5-nano` y `phylotic run --model-preset mistral5-nano`), con cockpit local en http://127.0.0.1:8099/. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.jane`.
- Throughput y latencia: ver tabla de benchmarks (550,1 t/s medios, TTFT 11,1 ms en prompts cortos, cold boot 4,42 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER | 95B / 7B activos | 512K-1M | Mistral 5 Ecosystem Open-Weight | Paquete `.jane` en HF, runtime Phylotic |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Modelo base en HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | no disponible | Derivado intermedio en HF |
| Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B / 7B activos | no disponible | no disponible | Derivado EXL3 en HF |

No se dispone de comparativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; el ledger reporta 0 items capped pero no evalua alucinacion factual abierta.
- Contexto e idioma: el contexto maximo depende del preset (512K K8V8 o 1M K4V4) y consume casi toda la VRAM de una RTX 5090; no hay datos sobre idiomas soportados.
- Licencia: Mistral 5 Ecosystem Open-Weight License con clausulas de Model-as-a-Service e ingresos comerciales; es obligatorio revisar LICENSE.md antes de uso comercial.
- Hardware: el bundle esta atado a NVIDIA Blackwell (sm_120a). No es portable a GPUs Ampere, Ada ni a aceleradores no NVIDIA.
- Runtime: depende del proyecto Phylotic y de su formato `.jane`; no hay soporte documentado en ecosistemas estandar (vLLM, llama.cpp, TGI).
- Cuantizacion agresiva: 2,12 bpw es una compresion muy alta; los benchmarks reportados son del propio autor y con un ledger de 154 items, no validados de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Derivado intermedio: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Derivado EXL3: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face
