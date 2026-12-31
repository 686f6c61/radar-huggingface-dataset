# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL es un paquete de runtime en formato `.jane` publicado por el usuario saddestmartian para Phylotic, un motor de inferencia orientado a GPU Blackwell (`sm_120a`). El paquete empaqueta sin recodificacion los pesos NVFP4 del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`), junto con un drafter especulativo `5L Tree-DFlash2` afinado on-policy y el tokenizador.

El modelo subyacente es un transformer denso de 30.000 millones de parametros con arquitectura hibrida de atencion (39 capas SWA y 13 Global NoPE) y una ventana de contexto de 1 millon de tokens. La propuesta diferencial es el despliegue en una unica GPU de 24 GB: el autor reporta 21,81 GiB de VRAM pico con KV en NVFP4 y decodificacion especulativa exacta (`TVD=0`), con 378,4 t/s de media y 503,3 t/s de pico en `c=1` sobre una RTX 5090 de 32 GB.

Es relevante ahora porque combina tres piezas poco habituales en un mismo artefacto: cuantizacion NVFP4 nativa para Blackwell, atencion de 1M tokens residente en memoria, y un drafter especulativo afinado que elimina la perdida de calidad de la decodificacion especulativa clasica. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 39 capas SWA (sliding window attention) y 13 capas Global NoPE |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (1.048.576) |
| Tipos de cuantizacion | NVFP4 nativo en pesos; KV cache en NVFP4-g16 (block-16) o K8V8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (JANEv001, alineado a 256 bytes); tokenizador en `tokenizer.json` |
| Tamano del repo | 19,4 GB |
| Tamano de pesos | 14,597 GiB (target) + 1,742 GiB (drafter) |
| Drafter especulativo | 5L Tree-DFlash2 afinado on-policy, `SAM K=63`, `TVD=0` |
| Prefill | MLP con TMA 2D de 2 terminos |
| Motor de inferencia | Phylotic v3.3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 30B con atencion hibrida: 39 capas de atencion de ventana deslizante (SWA) y 13 capas Global NoPE (sin positional encoding explicito). Esta combinacion reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion global, lo que permite sostener 1M de tokens con un KV cache de 21,81 GiB en NVFP4-g16 (bloques de 16) y una similitud coseno de 0,999999 frente a una referencia FP32 de KV.

El paquete no incluye informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base `meta-models/Muse-Glimmer-1.5-30B` y no estan documentados en la model card disponible. Lo que si se documenta es el proceso de cuantizacion: pesos NVFP4 nativos con QAT (quantization-aware training) exacto en el bloque-16 del KV global, y un drafter `5L Tree-DFlash2` afinado on-policy a partir de `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`. El drafter usa `SAM K=63` con verificacion exacta (`TVD=0`), de modo que la decodificacion especulativa no altera la distribucion de salida.

Otras innovaciones tecnicas declaradas: prefill de MLP con TMA 2D de 2 terminos, batching continuo hasta `c=64`, respaldo lazy de KV con CUDA VMM, cache de prefijos en NVMe persistente con SHA-NI e IOCP/DMA.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1M tokens.
- Razonamiento y matematicas: la evaluacion del autor incluye MMLU-Pro (32/42) y GPQA (33/40).
- Generacion de codigo: evaluada con LCB v6 (8/12, 66,7%).
- Seguimiento de instrucciones: IFEval 55/60 (91,7%).
- Recuperacion en contexto largo: 10/10 needles PASS de 1K a 1M.
- Decodificacion especulativa exacta mediante drafter Tree-DFlash2 (`TVD=0`).
- Batching continuo para servir multiples peticiones concurrentes (hasta `c=64`).
- Cache de prefijos en RAM y en disco NVMe para reutilizar prefijos largos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto y 10/10 needles PASS, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin troceado ni RAG obligatorio.
- Servidor de inferencia en una sola GPU de 24 GB: el paquete cabe en 21,81 GiB pico con KV NVFP4, lo que permite desplegar un modelo de 30B en tarjetas consumer de gama alta (RTX 4090, RTX 5090) en lugar de requerir A100 o H100.
- Atencion al cliente multi-turno: el batching continuo hasta `c=64` con 2.975,6 t/s en estado estacionario a 64K permite servir conversaciones concurrentes con prefijos largos reutilizados desde cache.
- Asistente de codigo en IDE o CI/CD: LCB v6 al 66,7% y prefill de 17,9K-18,3K pp/s a 16K permiten completar y revisar fragmentos de codigo con latencia baja en prompts medianos.
- Procesamiento por lotes de alto rendimiento: `SAM K=63` alcanza 2.478,3 t/s en decodificacion especulativa, adecuado para generacion masiva de resumenes o clasificaciones sobre corpus grandes.
- Evaluacion y benchmarking de modelos: el ledger de 154 items con MMLU-Pro, GPQA, IFEval y LCB v6 sirve como referencia reproducible para comparar cuantizaciones NVFP4 frente a FP16.
- Recuperacion de informacion con cache persistente: la restauracion de KV desde NVMe en menos de 80 ms a 4,98 GB/s permite reanudar sesiones largas sin recalcular el prefill.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x RTX 5090 32 GB, `sm_120a`, Phylotic v3.3:

| Metrica | Resultado |
|---|---|
| Decodificacion especulativa `c=1` (corta) | 378,4 t/s media / 503,3 t/s pico |
| Decodificacion especulativa agente 1K | 1.072,8 t/s (media) / 2.311 t/s (pico), K8V8 |
| Decodificacion especulativa 64K | 413,6 t/s (K8V8) / 387,3 t/s (NVFP4) |
| Decodificacion especulativa 256K | 360,2 t/s |
| Decodificacion especulativa 1M | 217,7 t/s media / 253,5 t/s pico (NVFP4) |
| Decodificacion `SAM K=63` | 2.478,3 t/s |
| Decodificacion plana `T=1` | 99,1-100,5 t/s |
| Prefill 16K | 17,9K pp/s (NVFP4) / 18,3K pp/s (K8V8) |
| Prefill 64K | 14,4K pp/s (NVFP4) / 14,6K pp/s (K8V8) |
| Prefill 256K | 7,81K pp/s |
| Prefill 1M | 2,85K pp/s |
| VRAM pico a 1M (KV NVFP4) | 21,81 GiB |
| Needles 1K-1M | 10/10 PASS |
| TTFT con prefijo caliente 64K | 22,61-24,37 ms |
| Restauracion KV desde NVMe | <80 ms a 4,98 GB/s |
| Batching `c=8` | 884,7 t/s estacionario |
| Batching `c=64` a 64K | 2.502,0 t/s E2E / 2.975,6 t/s estacionario |
| Batching `c=64` prompt corto | 6.253,2 t/s pico |

Calidad (ledger de 154 items, `--kv-mode nvfp4`, 128K, `T=0.6`):

| Benchmark | Resultado |
|---|---|
| Total | 128/154 (83,1%) |
| MMLU-Pro | 32/42 (76,2%) |
| GPQA | 33/40 (82,5%) |
| IFEval | 55/60 (91,7%) |
| LCB v6 | 8/12 (66,7%) |
| Subconjunto adicional | 95/114 (83,3%) |

No se publican comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM pico: 21,81 GiB con contexto de 1M y KV en NVFP4-g16; el repo ocupa 19,4 GB en disco.
- Cabe en GPU de 24 GB (el autor lo declara explicitamente) y en RTX 5090 de 32 GB, la configuracion verificada.
- Requiere arquitectura Blackwell (`sm_120a`) por el uso de NVFP4 nativo; no hay datos de ejecucion en A100, H100 ni RTX 4090, que no soportan NVFP4 de forma nativa.
- Despliegue mediante Phylotic v3.3 (`phylotic pull`, `phylotic run --model-preset muse-glimmer`), con UI local en `http://127.0.0.1:8099/`.
- Opciones de cache KV: `--kv-mode nvfp4` o K8V8; cache de prefijos en disco con `--kv-cache-dir`.
- Throughput estimado: 378,4 t/s media en `c=1` corto, 2.975,6 t/s estacionario en `c=64` a 64K, 2.478,3 t/s con `SAM K=63`.
- Latencia: TTFT de 22,61-24,37 ms con prefijo caliente de 64K; restauracion de KV desde NVMe por debajo de 80 ms.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa rigurosa. Los unicos puntos de referencia documentados son los modelos de la misma familia: `meta-models/Muse-Glimmer-1.5-30B` (base en precision original), `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (base cuantizado del que deriva este paquete) y `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (origen del drafter). Este paquete anade sobre el base NVFP4 el formato `.jane`, el drafter afinado y las optimizaciones de runtime de Phylotic.

## Limitaciones y advertencias

- El paquete esta atado a GPU Blackwell (`sm_120a`) y al motor Phylotic; no es un checkpoint generico cargable en vLLM, llama.cpp, Ollama o TGI sin conversion.
- El formato `.jane` no es un estandar abierto documentado fuera del repositorio de Phylotic; la portabilidad a otros motores no esta garantizada.
- No se documentan sesgos conocidos, idiomas soportados ni datos del dataset de entrenamiento.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de calibracion en la informacion disponible.
- Los resultados de calidad (83,1% en el ledger de 154 items) provienen de una evaluacion propia del autor con 154 preguntas, muestra pequena y no auditada externamente.
- El rendimiento declarado corresponde a una RTX 5090 de 32 GB; en GPU de 24 GB el margen de VRAM es de unos 2 GiB, lo que puede limitar el batching concurrente o el contexto maximo simultaneo.
- La decodificacion especulativa `TVD=0` depende del drafter incluido; usar otro drafter o desactivarlo reduce el throughput a unos 100 t/s.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del drafter derivado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
