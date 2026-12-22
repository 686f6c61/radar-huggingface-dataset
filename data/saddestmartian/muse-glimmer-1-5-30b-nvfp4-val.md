# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL es un paquete de ejecución en formato `.jane` publicado por el usuario saddestmartian para el runtime Phylotic, orientado a GPU Blackwell (`sm_120a`). No es un modelo entrenado desde cero: empaqueta sin pérdida los pesos NVFP4 de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`) junto con un drafter especulativo `Tree-DFlash2` y el tokenizador de Hugging Face.

El interés técnico del paquete está en la combinación de pesos nativos NVFP4 de 30B densos con una arquitectura híbrida de atención (39 capas SWA y 13 capas Global NoPE), KV cache global en formato NVFP4-g16 con bloque de 16, prefill MLP W4A4 con TMA 2D de un término y respaldo perezoso de KV mediante CUDA VMM. Según el autor, esto permite sostener 1M de contexto en 23,67 GiB de VRAM pico, lo que lo hace viable en GPUs de 24 GB.

Su relevancia actual es acotada pero clara: demuestra una ruta de cuantización y decodificación especulativa exacta (TVD=0) para modelos de 30B en hardware Blackwell de consumo, con decodificación verificada entre 335 y 451 t/s y picos de 840 t/s. La licencia es Apache 2.0 y el repositorio ocupa 17,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 39 capas SWA (sliding window attention) y 13 capas Global NoPE |
| Parámetros totales | 30B (según denominación del modelo; no se detalla desglose) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) con `--kv-mode nvfp4` |
| Tipos de cuantización | NVFP4 nativo en pesos; KV cache en NVFP4-g16 (bloque 16) y modos K4V4 / K8V8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (JANEv001, alineación de 256 bytes); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura descrita es un transformer denso híbrido de 30B con 52 capas en total: 39 de atención con ventana deslizante (SWA) y 13 globales sin positional encoding explícito (Global NoPE). El paquete incluye dos artefactos de pesos: el modelo objetivo en NVFP4 (`14,597 GiB`) y un drafter especulativo `Tree-DFlash2` (`1,742 GiB`) con decodificación especulativa exacta (TVD=0), más un modo `SAM K=63` para edición de código.

En el plano de la inferencia, el paquete incorpora prefill MLP W4A4 con TMA 2D de un término, KV cache global cuantizado en NVFP4-g16 con granularidad de bloque 16, respaldo perezoso de KV mediante CUDA VMM (ahorro de 7,41 GiB en k8v8 y de 3,69 GiB en nvfp4, hasta 20,08 GiB en reposo) y caché de prefijos persistente en NVMe con SHA-NI. El autor reporta que el KV cache NVFP4 mantiene una similitud coseno de 0,999999 frente a la referencia FP32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO. El modelo base se describe como derivado de `meta-models/Muse-Glimmer-1.5-30B` y cuantizado a NVFP4, pero no se detalla el procedimiento de cuantización ni si se aplicó QAT (la model card menciona "QAT-exact" únicamente en relación con el formato de KV).

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1M de tokens.
- Evaluación verificada en MMLU-Pro, GPQA, IFEval y LiveCodeBench v6 (ver sección de benchmarks).
- Edición de código con el modo `SAM K=63`, con rendimiento reportado de 1.626 a 2.513 t/s.
- Decodificación especulativa exacta mediante el drafter `Tree-DFlash2` incluido en el paquete.
- Caché de prefijos persistente en disco NVMe, con restauración tras reinicio en frío.
- Modos de KV cache configurables (nvfp4, k4v4, k8v8) para ajustar VRAM y rendimiento.
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Procesamiento de documentos largos: con 1M de tokens de contexto y 23,67 GiB de VRAM pico, el modelo puede analizar repositorios completos, libros técnicos o expedientes extensos en una sola pasada sin troceado.
- Edición de código asistida: el modo `SAM K=63` alcanza entre 1.626 y 2.513 t/s en tareas de edición, lo que lo hace adecuado para bucles interactivos de refactorización sobre ficheros grandes.
- Servidor local en GPU de consumo: al caber en 24 GB (RTX 5090 de 32 GB verificada, y GPUs de 24 GB según el autor), permite desplegar un modelo de 30B en una única GPU de escritorio.
- Recuperación de contexto tras reinicio: la caché de prefijos en NVMe restaura un contexto de 64K en 473,5 ms (13,8 veces más rápido que en frío, con 99,97% de aciertos), útil en servicios que reinician con frecuencia.
- Evaluación de cuantización NVFP4: sirve como banco de pruebas para medir el impacto de KV cache NVFP4-g16 frente a FP32 (coseno 0,999999) en tareas de razonamiento y código.
- Prototipado de decodificación especulativa: el drafter `Tree-DFlash2` con TVD=0 permite estudiar decodificación especulativa exacta sin degradación de calidad.
- Inferencia de baja latencia en local: TTFT en caliente de 18,0 ms para 64K en RAM y 49,4 ms en nvfp4, adecuado para asistentes interactivos con contexto ya cargado.

## Benchmarks y rendimiento

Resultados reportados por el autor en una RTX 5090 de 32 GB (`sm_120a`, concurrencia 1), con `--kv-mode nvfp4`, contexto de 128K y temperatura 0,6, sobre un conjunto de 154 ítems:

| Benchmark | Resultado | Porcentaje |
|---|---|---|
| Conjunto completo (154 ítems) | 128/154 | 83,1% |
| MMLU-Pro | 32/42 | 76,2% |
| GPQA | 33/40 | 82,5% |
| IFEval | 55/60 | 91,7% |
| LiveCodeBench v6 | 8/12 | 66,7% |
| Subconjunto adicional | 95/114 | 83,3% |

Métricas de rendimiento verificadas:

| Métrica | Valor |
|---|---|
| Decodificación especulativa exacta (K8V8, Tree-DFlash2) | 335–451 t/s |
| Decodificación especulativa pico (K4V4) | 840 t/s |
| Edición de código (SAM K=63) | 1.626–2.513 t/s |
| Decodificación plana T=1 | 99,7 t/s |
| Prefill en frío 4K (W4A4, TMA 2D) | 15,68K pp/s (+64%) |
| Prefill en frío 64K | 12,23K pp/s (+52%) |
| Contexto 1M residente en GPU | 3/3 needles PASS (10/50/90%), 204,06 t/s, 23,67 GiB VRAM pico |
| TTFT con prefijo en caliente (64K RAM) | 18,0 ms |
| TTFT con prefijo en caliente (64K nvfp4) | 49,4 ms |
| Restauración de KV desde NVMe tras reinicio | 473,5 ms (13,8× vs. frío, 99,97% hit) |
| Arranque en frío | 1,53 s |
| Decodificación efectiva (ledger de 154 ítems) | 355,4 eff / 357,9 t/s |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM pico para 1M de contexto con KV NVFP4: 23,67 GiB, según el autor cabe en GPUs de 24 GB.
- VRAM en reposo con KV NVFP4 y CUDA VMM perezoso: 20,08 GiB (ahorro de 3,69 GiB); con k8v8 el ahorro es de 7,41 GiB.
- GPU verificada: 1× RTX 5090 de 32 GB con arquitectura Blackwell (`sm_120a`). El paquete está etiquetado específicamente para `sm_120a`, por lo que no se garantiza su funcionamiento en GPUs anteriores.
- Tamaño en disco: 17,6 GB de repositorio (pesos objetivo 14,597 GiB, drafter 1,742 GiB, tokenizador 0,026 GiB).
- Despliegue: runtime Phylotic (`phylotic pull`, `phylotic run`, `phylotic-server`) con soporte de extra `[hf]` para el tokenizador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.jane` es propio del runtime.
- Latencia y throughput: ver tabla de benchmarks (335–451 t/s especulativo, 99,7 t/s plano, 15,68K pp/s de prefill en 4K).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a los datos del propio paquete frente a su modelo base.

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-VAL | 30B denso | 1M | `.jane` (NVFP4) | Apache 2.0 | Paquete para runtime Phylotic, incluye drafter Tree-DFlash2 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible | NVFP4 | Apache 2.0 | Modelo base del que se empaqueta |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | No disponible | No disponible | Apache 2.0 | Modelo original antes de la cuantización NVFP4 |

## Limitaciones y advertencias

- El paquete está etiquetado para Blackwell `sm_120a` y depende del runtime Phylotic; no es un checkpoint estándar de Hugging Face y no se documenta su carga con transformers, vLLM o llama.cpp.
- Los benchmarks reportados provienen del autor del paquete, no de una evaluación independiente, y se han medido sobre un conjunto propio de 154 ítems con configuración concreta (128K, T=0,6, KV NVFP4).
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento, por lo que no se puede evaluar su comportamiento fuera del inglés ni su robustez multilingüe.
- Riesgo de alucinación no cuantificado: no hay datos de evaluación de fidelidad ni de tasas de alucinación.
- La cuantización NVFP4 de pesos y KV introduce una pérdida de precisión frente a FP32; el autor reporta coseno de 0,999999 en KV, pero no se detalla el impacto en tareas de razonamiento largo.
- El rendimiento de 1M de contexto se verificó con 3 needles (10/50/90%), una prueba de recuperación limitada que no equivale a razonamiento sobre 1M de tokens.
- Las cifras de throughput (hasta 2.513 t/s en edición de código) corresponden a concurrencia 1 y a una RTX 5090; no se documenta escalado con mayor concurrencia ni en otras GPUs.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Phylotic y el formato `.jane` son componentes del autor y su licencia y soporte deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
- Drafter asociado: `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (referenciado en la model card, sin URL directa en la información disponible)
