# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102 es un núcleo de ejecución (runtime core) firmado con Ed25519 y empaquetado para la librería Flare, derivado de una cuantización EXL3 de 1,78 bits por peso (QAD, V5 Overnight 4K) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE híbrido de 95,2B parámetros totales y 6,7B activos. Lo publica el usuario WynnD y su objetivo explícito es ejecutar el modelo íntegramente en VRAM de una única GPU NVIDIA GA102 de 24 GiB (RTX 3090, RTX 3090 Ti, RTX A6000) con una ventana de contexto nativa de 1.048.576 tokens y decodificación especulativa MTP-3.

El interés de esta ficha radica en que demuestra una compresión agresiva (1,78 bpw) combinada con un runtime precompilado y sintonizado (17 CUDA graphs, 469 kernels ajustados) que cabe en 23,46 de 24,00 GiB de VRAM en una RTX 3090, con métricas de fidelidad frente al profesor MXFP4 (KLD de 0,03594 nats en contexto largo, 96,47 % de retención de probabilidad) y velocidades de decodificación de 194,7 tok/s con MTP-3. Es relevante ahora porque permite servir un modelo de casi 100B parámetros con contexto de 1M en hardware de consumo de gama alta (Ampere sm_86), algo habitualmente reservado a clústeres con GPUs de centro de datos.

Se trata, no obstante, de un artefacto muy específico: depende de la librería Flare y de un build con FlashInfer (b12x) con soporte EXL3 para Ampere, tiene concurrencia máxima de 2 peticiones y omite el codificador de visión para maximizar la capacidad de KV en 24 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview); runtime core Flare `ga102-tp1` para NVIDIA GA102 (sm_86, TP=1) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; 1.048.704 tokens KV asignados en la verificación en RTX 3090 |
| Tipos de cuantizacion | EXL3 a 1,78 bits por peso (QAD, V5 Overnight 4K); checkpoint fuente cuantizado en 8 bits según tags |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (librería flare; núcleo firmado Ed25519, ~21,5 GiB en disco) |

Datos adicionales del núcleo: tamaño del repositorio 23,1 GB; chunk de prefill 1.024 tokens; concurrencia máxima 2 peticiones simultáneas; decodificación especulativa MTP-3 (`--mtp-draft-tokens 3`, anchuras 1, 2, 4, capacidad 64); VRAM fija de dispositivo 22,14 GiB; modalidad solo texto (`--language-model-only`, codificador de visión omitido).

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 95,2B parámetros totales con 6,7B activos por token, etiquetado en los tags como mistral / mistral5 / nemochonk. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles en la model card proporcionada.

La innovación destacable de este artefacto no está en el entrenamiento sino en la cadena de cuantización y despliegue: una cuantización EXL3 de 1,78 bpw con QAD (V5 Overnight 4K) que se exporta a un núcleo Flare específico para GA102 con TP=1, 17 CUDA graphs y 469 kernels sintonizados, firmado con Ed25519 (`publisher.json` en la raíz del repositorio). El núcleo incorpora decodificación especulativa MTP-3 y un chunk de prefill de 1.024 tokens. La fidelidad frente al profesor MXFP4 se midió con KLD sobre tokens de asistente retenidos: 0,03594 nats en 8K de contexto largo (96,47 % de retención de probabilidad, 93,80 % de acuerdo Top-1 sobre 89.904 tokens), 0,02836 nats en la cola 4K-8K con `dsa_topk=2048` activo (97,20 % de retención) y 0,01334 nats en respuesta final (98,68 % de retención). En 1K sobre cuatro dominios (code, reasoning, tool_use, prose) el KLD es de 0,05113 en media por dominio y 0,04237 ponderado por tokens (92,72 % Top-1).

## Capacidades

- Generación de texto en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Razonamiento de múltiples pasos y cadenas largas: la prueba Estonia (~136K tokens, cadena de 6 saltos) obtuvo 30/30 PASS.
- Consistencia sobre documentos extensos: la prueba LAVD (ledger de 48K caracteres) obtuvo 10/10 EXACT.
- Razonamiento científico de nivel avanzado: GPQA Diamond con 180/198 aciertos (90,91 %), con desglose por biología, química y física.
- Dominios evaluados en la cuantización: código, razonamiento, uso de herramientas (tool_use) y prosa.
- Contexto nativo de 1M tokens con caché KV parcialmente en host (135.168 tokens en VRAM y 913.536 en RAM en la configuración verificada).
- Decodificación especulativa MTP-3 para acelerar la generación.
- Capacidad de visión: no disponible en este núcleo (codificador de visión omitido deliberadamente).
- Soporte de tool calling y function calling: no se documenta explícitamente en la información disponible, aunque el dominio tool_use se evaluó en la cuantización.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios y documentos muy extensos: con 1M tokens de contexto nativo, el modelo puede ingerir bases de código completas o expedientes de cientos de miles de tokens en una sola pasada; la prueba Estonia demuestra cadenas de 6 saltos sobre ~136K tokens con 100 % de acierto.
- Verificación de consistencia en libros contables o registros: la prueba LAVD (48K caracteres) con 10/10 EXACT indica que el modelo mantiene coherencia de entidades y cifras a lo largo de documentos largos, útil para auditoría documental.
- Asistente científico y técnico: el 90,91 % en GPQA Diamond (física 94,2 %, química 89,2 %, biología 84,2 %) lo hace adecuado para responder preguntas de posgrado en dominios STEM con razonamiento encadenado.
- Generación y revisión de código en entornos locales: el dominio code presenta el KLD más bajo de los cuatro evaluados (0,02937 nats), lo que sugiere buena fidelidad de cuantización en este dominio; puede integrarse en flujos de revisión o generación de parches en una estación de trabajo con RTX 3090.
- Servicio de inferencia de baja concurrencia en hardware de consumo: con concurrencia máxima de 2 peticiones y 194,7 tok/s de decodificación (C=1, MTP-3), es viable para prototipos, demos internas o uso personal con un único usuario o dos simultáneos.
- Procesamiento por lotes de documentos multilingües: los diez idiomas soportados y el prefill estable (2.616-2.770 tok/s entre 4K y 128K) permiten clasificar, resumir o extraer información de corpus en varios idiomas en una sola máquina.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien EXL3 a 1,78 bpw o QAD pueden reproducir el export con el comando `ignition export` documentado y comparar KLD frente al profesor MXFP4.

## Benchmarks y rendimiento

Resultados medidos en una única RTX 3090 (24 GiB, `ga102-tp1`, 23,46/24,00 GiB en `nvidia-smi`, 1.048.704 tokens KV, MTP-3 activo) con `llm-inference-bench v0.8.0`:

| Benchmark | Protocolo | Núcleo V5-Overnight (esta release) | Núcleo previo v2-long | Detalles |
|---|---|---:|---:|---|
| GPQA Diamond | 198/198 ítems (C=2) | 90,91 % (180/198) | 86,87 % (172/198) | Biología 84,2 % (+21,1 pp), Química 89,2 % (+2,2 pp), Física 94,2 % (+2,3 pp); p50 2.814 tok, 122,3 tok/s agregados |
| Estonia (~136K contexto) | 30 ejecuciones (C=2, cadena de 6 saltos) | 100,0 % (30/30 PASS) | 100,0 % (30/30 PASS) | 0 decoy / 0 fail; media 1.740 tok (p50 1.650), TTFT cacheado 0,05 s, 110,7 tok/s agregados |
| LAVD (ledger de 48K caracteres) | 10 ejecuciones (C=2, consistencia) | 100,0 % (10/10 EXACT) | 9 exact / 1 near | 0 near / 0 fail; media 15.768 tok (p50 15.092), TTFT 4,22 s, 134,0 tok/s agregados |

Métricas de fidelidad de cuantización (KLD frente al profesor MXFP4):

| Medición | KLD (nats) | Retención de probabilidad | Acuerdo Top-1 |
|---|---:|---:|---:|
| 8K contexto largo, tokens de asistente (89.904 tokens) | 0,03594 | 96,47 % | 93,80 % |
| Cola 4K-8K con `dsa_topk=2048` | 0,02836 | 97,20 % | no disponible |
| Respuesta final | 0,01334 | 98,68 % | no disponible |
| 1K cuatro dominios (media por dominio) | 0,05113 | no disponible | 92,72 % |
| 1K cuatro dominios (ponderado por tokens) | 0,04237 | no disponible | no disponible |

Desglose por dominio en la prueba de 1K: code 0,02937, reasoning 0,05813, tool_use 0,06588. La mejora frente a WikiText-2 PTQ (0,09536 nats) es de -62,3 %.

Velocidades en RTX 3090 (C=1): decodificación 194,7 tok/s con MTP-3 (2,98 tokens por ronda especulativa); prefill en frío 2.616-2.770 tok/s, plano entre 4K y 128K (2.652 tok/s a 128K); carga del modelo 20,7 s.

## Requisitos de hardware

- VRAM: 22,14 GiB fijos de dispositivo según la model card; 23,46/24,00 GiB en vivo en `nvidia-smi` durante la verificación. La asignación KV se reparte entre 0,9 GiB de VRAM y 5,5 GiB de RAM del host (135.168 tokens en GPU y 913.536 en host RAM).
- GPU objetivo: una única NVIDIA GA102 (sm_86) de 24 GiB o más. La model card cita RTX 3090, RTX 3090 Ti y RTX A6000.
- GPU de centro de datos: no disponible; el núcleo está compilado específicamente para GA102 sm_86 con TP=1, por lo que no se documenta soporte para A100, H100 u otras arquitecturas.
- GPU de consumo: cabe en RTX 3090 y RTX 3090 Ti (24 GiB). No cabe en GPUs de consumo con menos de 24 GiB según los datos de VRAM publicados.
- Despliegue: exclusivamente mediante la librería Flare (`flare run ... --served-model-name ... --host 127.0.0.1 --port 8000`), con un build de Flare + FlashInfer (b12x) que incluya soporte EXL3 para Ampere sm_86. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación 194,7 tok/s (C=1, MTP-3); prefill 2.616-2.770 tok/s entre 4K y 128K; TTFT cacheado de 0,05 s en la prueba Estonia y 4,22 s en LAVD; 122,3-134,0 tok/s agregados con C=2 según el benchmark.
- Concurrencia máxima: 2 peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102 (esta ficha) | 95,2B totales / 6,7B activos | 1M tokens | GPQA Diamond 90,91 %; Estonia 30/30; LAVD 10/10; 194,7 tok/s en RTX 3090 | mistral-5-ecosystem-open-weight-license | Hugging Face, librería flare |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD (checkpoint fuente) | 95,2B totales / 6,7B activos | no disponible en la información | no disponible | no disponible en la información | Hugging Face, mismo autor |
| Núcleo previo v2-long (misma familia) | 95,2B totales / 6,7B activos | no disponible | GPQA Diamond 86,87 %; Estonia 30/30; LAVD 9 exact / 1 near | no disponible en la información | Referenciado en la model card |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B totales / 6,7B activos | no disponible en la información | no disponible en la información | mistral-5-ecosystem-open-weight-license | Hugging Face, Mistral AI |

No se dispone de datos de benchmarks de modelos de terceros de la misma categoría en la información proporcionada, por lo que la comparativa se limita a los artefactos de la propia familia.

## Limitaciones y advertencias

- Dependencia estricta del runtime: solo funciona con Flare y un build de FlashInfer (b12x) con soporte EXL3 para Ampere sm_86; no hay formatos GGUF ni compatibilidad documentada con otros motores de inferencia.
- Hardware restringido: el núcleo está compilado para GA102 (sm_86) con TP=1; no se documenta funcionamiento en A100, H100 ni GPUs de consumo con menos de 24 GiB.
- Concurrencia muy baja: máximo 2 peticiones simultáneas, lo que limita su uso en producción con tráfico real.
- Sin visión: el codificador de visión se omite deliberadamente (`--language-model-only`), por lo que no acepta imágenes.
- Fidelidad imperfecta de la cuantización: aunque la retención es alta, el KLD de 0,05113 nats en la prueba de cuatro dominios y el 92,72 % de acuerdo Top-1 implican divergencias respecto al profesor MXFP4, más acusadas en tool_use (0,06588) y reasoning (0,05813) que en code (0,02937).
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; como cualquier modelo de lenguaje, existe riesgo, especialmente en contextos muy largos donde parte del KV reside en RAM del host.
- Uso comercial: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus términos en LICENSE.md antes de cualquier despliegue comercial.
- Artefacto de autor individual: publicado por WynnD con 0 descargas y 0 likes en el momento de la consulta; la verificación se limita a los benchmarks del propio autor y no hay validación independiente documentada.
- Contexto de 1M con reparto en host: 913.536 de los 1.048.704 tokens KV están en RAM del host, lo que puede afectar la latencia en contextos muy largos pese al TTFT cacheado de 0,05 s reportado en la prueba Estonia.
- Datos de entrenamiento no disponibles: se desconoce la composición del dataset, el número de tokens y si hubo RLHF o DPO, lo que dificulta evaluar sesgos heredados del modelo base.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102
- Checkpoint fuente EXL3 QAD: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD-FLARE-ga102/blob/main/LICENSE.md
