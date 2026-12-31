# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER-Uncensored es un paquete de inferencia `.jane` para el runtime Phylotic, publicado por el usuario saddestmartian. No es un modelo entrenado desde cero: es una redistribucion cuantizada y modificada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, pasando por dos derivados intermedios (`OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` y `Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw`). El paquete empaqueta los pesos objetivo en formato EXL3 `mul1` a 2,12 bits por peso (25,26 GiB), un drafter especulativo Tree-DFlash2 de 5 capas en NVFP4 (0,81 GiB) y el tokenizador.

El modelo base es un Latent-MoE de 95.000 millones de parametros totales con 7.000 millones activos (denominacion `95B / A7B`), 512 expertos y arquitectura `32 GDP / 8 Sparse MQA`, con soporte declarado de contexto de hasta 1 millon de tokens. La relevancia de este paquete radica en que ofrece una via de despliegue en una sola GPU Blackwell (sm_120a) de 32 GB, con decodificacion especulativa exacta (TVD=0), checkpoints de prefijo en VRAM O(1) y batching continuo, todo con pesos "uncensored" (sin las capas de rechazo del modelo original).

La licencia es la Mistral 5 Ecosystem Open-Weight License, que incluye clausulas sobre Model-as-a-Service e ingresos comerciales, por lo que no es una licencia permisiva sin condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE (32 GDP / 8 Sparse MQA, 512 expertos) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1M tokens (512K en K8V8, 1M en K4V4) |
| Tipos de cuantizacion | EXL3 mul1 a 2,12 bpw (objetivo); NVFP4 (drafter) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.jane` (JANEv001, alineacion de 256 bytes), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Latent-MoE con 512 expertos, 32 grupos GDP y 8 cabezas Sparse MQA, con 95B parametros totales y 7B activos por token. El paquete incluye un drafter especulativo Tree-DFlash2 de 5 capas en NVFP4 con `B=8` y decodificacion especulativa exacta (TVD=0), afinado on-policy sobre el modelo objetivo. Se menciona tambien una aceleracion de edicion de codigo `SAM K=63`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El proceso de "uncensoring" se aplica sobre el modelo base a traves de los derivados indicados, pero no se documenta la metodologia concreta. La innovacion tecnica destacable del paquete es la combinacion de cuantizacion EXL3 a 2,12 bpw con drafter especulativo exacto y checkpoints de prefijo en VRAM de coste O(1) para contextos de 256K a 1M.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con soporte verificado de hasta 1M tokens (8/8 needles PASS en 1M K4V4).
- Edicion y generacion de codigo, con aceleracion SAM K=63 para ediciones de codigo.
- Decodificacion especulativa exacta mediante Tree-DFlash2 B=8 (TVD=0).
- Batching continuo con estado recurrente FP16 aislado por lote (24/64 slots residentes).
- Checkpoints de prefijo en VRAM O(1) para reutilizacion multi-turno.
- Modo "uncensored": pesos sin las capas de rechazo del modelo original.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado de forma implicita en los benchmarks agenticos (Agentic 1K-1M), pero sin detalle de implementacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens y reutilizar prefijos en VRAM con TTFT de 13,76-23,53 ms en 4K-64K, lo que reduce el coste de mantener historiales largos.
- Generacion de codigo en produccion: con 91,7% en LCB v6 y aceleracion SAM K=63 (hasta 2.565 t/s en ediciones), es adecuado para asistentes de edicion de codigo integrados en pipelines de CI/CD.
- Analisis de documentos extensos: el contexto de 1M tokens con 8/8 needles PASS permite procesar informes, contratos o bases de codigo completas en una sola pasada.
- Despliegue en estacion de trabajo con GPU consumer: al caber en una RTX 5090 de 32 GB con pesos 100% residentes en VRAM (25,26 GiB), permite inferencia local de un modelo de 95B sin servidores dedicados.
- Servicio de inferencia de alta concurrencia: con 24/64 slots residentes y 2.846,6 t/s en regimen estable a c=16, es viable para servir a multiples usuarios simultaneos en una sola GPU.
- Investigacion sobre modelos sin censura: util para estudios de seguridad, red-teaming y evaluacion de comportamiento de modelos sin capas de rechazo.
- Evaluacion comparativa de cuantizacion: el paquete permite medir el impacto de EXL3 a 2,12 bpw frente a otras cuantizaciones sobre un MoE de 95B.

## Benchmarks y rendimiento

Resultados declarados por el autor en `1x RTX 5090 32 GB` (sm_120a, Phylotic v3.3):

| Metrica | Resultado |
|---|---|
| Decodificacion especulativa c=1 (TVD=0) | 667,0 t/s medio / 745,1 t/s pico |
| Agentic 1K-1M (64K K8V8) | 640,9 / 840,7 t/s |
| Agentic 256K StrideKV s=2 | 495,5 t/s |
| Agentic 512K K4V4 s=2 | 474,1 / 540,5 t/s |
| Agentic 1M K4V4 | 390,8 / 417,8 t/s |
| Edicion de codigo (2-edit / SAM K=63) | 1.532,3 t/s / hasta 2.565 t/s |
| Plain T=1 | 444,6-450,0 t/s |
| Prefill frio 16K / 64K / 256K / 512K / 1M | 20,1K / 19,7K / 14,8K / 10,5K / 5,43K pp/s |
| TTFT calido O(1) 4K-64K (2 turnos) | 13,76-23,53 ms |
| TTFT calido multi-turno 1K-256K | 55,4-79,4 ms |
| TTFT calido 512K / 1M | 163,7 ms / 228,5 ms |
| Concurrencia c=16 (E2E / Steady) | 2.620,7 / 2.846,6 t/s (29,00 GiB) |
| Concurrencia c=32 (E2E) | 2.530,7 t/s, TTFT 146,2 ms |
| Arranque en frio | 5,03 s |

Calidad (ledger de 154 items, EXL3 2,12 bpw, K8V8, 68K, T=0,6):

| Benchmark | Resultado |
|---|---|
| Total | 135/154 (87,7%, 0 capped) |
| MMLU-Pro | 32/42 (76,2%) |
| GPQA | 34/40 (85,0%) |
| IFEval | 58/60 (96,7%) |
| LCB v6 | 11/12 (91,7%) |
| Otro (sin etiquetar) | 101/114 (88,6%) |

## Requisitos de hardware

- VRAM para inferencia: 25,26 GiB para los pesos EXL3 a 2,12 bpw mas 0,81 GiB del drafter; 29,00 GiB en el escenario c=16 con estado FP16; 30,96 GiB en modo 1M K4V4.
- GPU recomendada: RTX 5090 de 32 GB (sm_120a, arquitectura Blackwell), unica GPU verificada por el autor.
- GPU consumer: si cabe en RTX 5090 de 32 GB; no hay datos para GPUs de menor VRAM.
- Opciones de despliegue: runtime Phylotic (clonado desde GitHub, `pip install -e ".[hf]"`, comandos `phylotic pull` y `phylotic run`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT calido de 13,76 ms en 4K y 228,5 ms en 1M; throughput de hasta 2.846,6 t/s en regimen estable a c=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER-Uncensored | 95B totales / 7B activos (MoE) | Hasta 1M | Mistral 5 Ecosystem Open-Weight | Paquete `.jane` en HF, runtime Phylotic |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos (MoE) | no disponible | no disponible | Modelo base en HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos (MoE) | no disponible | no disponible | Derivado intermedio en HF |
| Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B / 7B activos (MoE) | no disponible | no disponible | Derivado EXL3 en HF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo "uncensored", es previsible que genere contenido que el modelo base rechazaria, con los riesgos asociados en produccion.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad o tasas de alucinacion; los benchmarks de calidad (87,7% global) no cubren este aspecto.
- Limitaciones de contexto o idioma: el contexto de 1M solo es viable en configuracion K4V4 con 30,96 GiB de VRAM; los idiomas soportados no estan documentados.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye clausulas de Model-as-a-Service e ingresos comerciales; es obligatorio revisar `LICENSE.md` antes de uso comercial.
- Dependencia de un runtime propietario: el formato `.jane` y el runtime Phylotic no son estandar (no safetensors ni GGUF), lo que limita la portabilidad a otras herramientas de inferencia.
- Verificacion limitada: los resultados estan declarados por el autor en un unico hardware (RTX 5090); no hay replicacion independiente ni datos de descargas o likes (0 descargas, 0 likes en el momento de la ficha).
- Fecha de creacion futura (2026-12-21) en los metadatos del repositorio, lo que conviene tener en cuenta al evaluar la trazabilidad del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Derivado intermedio: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Derivado EXL3: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
