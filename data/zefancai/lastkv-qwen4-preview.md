# ZefanCai/LastKV-Qwen4-Preview

## Resumen

LastKV-Qwen4-Preview es un retrofit de post-entrenamiento del modelo Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3B activos en arquitectura MoE) desarrollado por ZefanCai que sustituye las diez capas de atencion global QSA por una unica capa compartida (donante L27), reduciendo la memoria de KV cache global un 90% (de 20 a 2 KiB/token en BF16). Mantiene la arquitectura base de 30 capas GatedDeltaNet (GDN) con estado recurrente O(1) mas 10 capas QSA, y anade adaptadores de proyeccion DualSubspaceAdapter de rango 128 sin coste adicional de KV.

El modelo resuelve el cuello de botella de memoria en inferencia de contexto largo: habilita servir 1M de tokens en BF16 sobre una unica H100 de 80 GB (117,37 tok/s), multiplica por 6 la concurrencia iso-SLO a 128K y mantiene capacidades de recuperacion en contexto largo, multimodal (imagen y video) y razonamiento agentico.

Es relevante ahora porque combina una licencia permisiva Apache-2.0 con una innovacion de eficiencia en KV cache que no requiere reentrenamiento completo (menos del 0,1% del computo de preentrenamiento), integrandose mediante un overlay sobre vLLM V1 (versiones 0.35.x y 0.36.0) con soporte para tensor parallelism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas GatedDeltaNet (recurrente O(1)) + 10 capas QSA, retrofitadas a 1 capa global compartida (L27) con modo sliding_1c (chunk_size 2048, sink 1024) |
| Parametros totales | 56.823.261.843 (metadatos Hub); 35B segun model card (incluye tabla n-gram de 20,48B en CPU) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16, FP8 KV, INT4 KV (pesos: BF16 ~70 GB, FP8 ~35 GB, INT4 ~20 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); LastKV core bajo MIT; overlay vLLM retiene cabeceras Apache-2.0 |
| Formato de pesos | safetensors (repo de 113,8 GB; incluye lastkv_alphas.safetensors) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B totales y 3B activos, compuesto por 30 capas GatedDeltaNet (estado recurrente fijo O(1)) y 10 capas de atencion QSA. LastKV convierte las 10 capas QSA en una unica capa donante (L27, indexada desde 0) y nueve capas consumidoras (L3, L7, L11, L15, L19, L23, L31, L35, L39), que emplean un scratchpad local acotado (C=2048 + sink de 256/1024). Anade adaptadores Zero-KV DualSubspaceAdapter (proyeccion cross-head de doble subespacio y residual dinamico con puerta de rango 128, fichero lastkv_alphas.safetensors) que no ocupan bytes adicionales de KV.

No es un cambio de inferencia zero-shot sin pesos: el retrofit consume menos del 0,1% del computo de preentrenamiento mediante entrenamiento con KL Deep-Chunk Same-Weight (Full-KV a 1-KV) y OPD-RL. El checkpoint liberado funciona directamente. Las capas GDN mantienen su estado recurrente sin cambios, y el modelo conserva la tabla n-gram `ple_embedding.ngram_embedding` (~41 GB, 20,48B parametros) en RAM del host durante el servicio, lo que explica el tamano de 113,8 GB del repo frente a los ~70 GB BF16 residentes en GPU.

## Capacidades

- Generacion de texto, razonamiento y codigo sobre base MoE de 35B/3B activos.
- Capacidades multimodales: pipeline image-text-to-text (imagen y video segun la model card).
- Recuperacion en contexto largo verificado hasta 1M de tokens (evaluacion RULER en 32K-512K full y 1M Core-5).
- Razonamiento agentico y multi-paso (el overlay permite fijar en KV completo los tramos `<tools>...</tools>` en mitad de conversacion con `LASTKV_PIN_TOOL_SPANS=1`).
- Soporte de tool calling mediante vLLM V1.
- Modo de atencion sliding_1c con ventana deslizante compatible con APC (automatic prefix caching).
- Despliegue con tensor parallelism (TP=1 y TP=2+) mediante overlay vLLM.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno de gran duracion con hasta 1M tokens de contexto; el KV cache global de 2 KiB/token permite mantener muchas sesiones simultaneas en una sola GPU.
- Analisis de codigo y documentos extensos: revision de repositorios completos o expedientes largos por encima de 256K tokens, donde el modelo mantiene recuperacion Core-5 superior al 98% en RULER.
- Procesamiento multimodal: analisis de imagenes y video dentro de pipelines image-text-to-text gracias a la retencion de capacidades multimodales tras el retrofit.
- Despliegue de agentes con tool calling: agentes de larga duracion que invocan herramientas en mitad de la conversacion, usando `LASTKV_PIN_TOOL_SPANS=1` para fijar los tramos de herramientas en KV completo.
- Servicio de chat de alto rendimiento: con 2.067,2 tok/s a 128K (B=44) y 1.646,3 tok/s a 256K (B=30) en H100 80GB, resulta adecuado para backends de chat con SLAs estrictos.
- Investigacion en eficiencia de KV cache: base para experimentar con compresiones de cache, modos sliding y politicas de APC en entornos academicos o de I+D.
- Despliegue on-premise con cuantizacion: la variante INT4 KV (~0,56 KiB/token) y pesos INT4 (~20 GB) permite servir en GPUs de menor capacidad que la H100.

## Benchmarks y rendimiento

Evaluacion de eficiencia en H100 80GB frente a Full-KV Qwen/Qwen4-35B-A3B:

| Metrica | LastKV-Qwen4-Preview (1-KV L27) | Full-KV Qwen4-35B-A3B | Ganancia |
|---|---:|---:|---:|
| KV cache global QSA (BF16 / FP8) | 2 / 1 KiB/tok | 20 / 10 KiB/tok | 10x reduccion (-90%) |
| H100 unica, 1M BF16 (B=1) | 117,37 tok/s (p99 9,45 ms) | OOM (>254K) | Habilita 1M en 1 GPU |
| Iso-SLO 128K (p99 <= 60 ms) | 6 streams | 1 stream | 6,0x concurrencia |
| Concurrencia a 1M (multi-GPU) | 11,2x (45,6x TP=2 FP8) | 1,72x (14,09x TP=2 FP8) | 3,24x-6,5x |
| Throughput 256K | 1.646,3 tok/s (B=30) | 732,7 tok/s (B=6) | 2,25x |
| Throughput 128K | 2.067,2 tok/s (B=44) | 1.136,0 tok/s (B=12) | 1,82x |

Precision en RULER (referencia frente a Full-KV):

| Contexto | All-6 | Core-5 |
|---|---:|---:|
| 32K-128K | 94,3% vs 95,1% | 99,79% vs 100,00% |
| 256K | no disponible | 100,0% (empate) |
| 512K | no disponible | 98,75% vs 100,00% |
| 1M (~956K tok) | 94,79% vs 91,15% (+3,65 pp) | 98,75% vs 99,38% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: ~70 GB en BF16, ~35 GB en FP8, ~20 GB en INT4 (residente en GPU); la tabla n-gram de ~41 GB permanece en RAM del host.
- KV cache global: 2 KiB/token BF16, 1 KiB/token FP8, ~0,56 KiB/token INT4; scratchpad transitorio acotado a ~36 MiB por secuencia (~288 MiB a max_batched_tokens=16K con B=8).
- GPU recomendada: 1x H100 80GB para 1M en BF16 con B=1 (117,37 tok/s); TP=2 o superior para mayor concurrencia y FP8 KV.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con INT4 de pesos (~20 GB) mas KV reducido podria plantearse en GPUs de 24 GB, pero no hay verificacion oficial.
- Despliegue: vLLM V1 (0.35.0 y 0.36.0) con overlay `lastkv-patch-vllm`; no se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: p99 de 9,45 ms en 1M B=1 en H100; throughput de 2.067 tok/s a 128K y 1.646 tok/s a 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LastKV-Qwen4-Preview | 35B totales / 3B activos | 1M | 2 KiB/tok BF16 | Apache-2.0 | Hugging Face (vLLM + overlay) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 20 KiB/tok BF16 | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un cambio zero-shot: requiere el overlay `lastkv-patch-vllm` sobre vLLM V1 (0.35.x o 0.36.0), con `--trust-remote-code`; sin el parche no funcionan las proyecciones del retrofit.
- La evaluacion RULER mezcla conjuntos de tareas: 32K-128K incluye All-6 y Core-5; 256K, 512K y parte de 1M solo reportan Core-5, lo que limita la comparacion directa.
- La precision All-6 a 32K-128K cae ligeramente (94,3% vs 95,1%) y Core-5 a 512K baja a 98,75% frente al 100% de Full-KV.
- Requiere ~41 GB adicionales de RAM del host para la tabla n-gram, ademas de los ~70 GB de pesos en GPU.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de sesgo y alucinacion: no documentado en la model card; aplican las limitaciones del modelo base.
- Uso comercial permitido por Apache-2.0 en pesos y MIT en el nucleo, pero el overlay modifica vLLM; conviene revisar las cabeceras y la licencia de las dependencias.
- Contexto maximo de 1.048.576 tokens; en la prueba se reportan ~956K tokens, no los 1M completos.
- La cuantizacion INT4 KV (~0,56 KiB/tok) no detalla perdida de precision verificada, a diferencia de FP8 KV (0,0 pp Exact-ID loss).

## Enlaces

- Hugging Face: https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview
- Coleccion LastKV: https://huggingface.co/collections/ZefanCai/lastkv
- Repositorio GitHub: https://github.com/Zefan-Cai/LastKV
- Blog tecnico: https://zefancai.com/en/blog/lastkv/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
