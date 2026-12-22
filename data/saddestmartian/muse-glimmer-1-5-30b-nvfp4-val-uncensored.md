# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored es una variante "abliterated" (sin censura) del modelo base Muse-Glimmer-1.5-30B-NVFP4, publicada por el usuario saddestmartian como un paquete de runtime `.jane` para el motor Phylotic. Se trata de un modelo de 30.000 millones de parámetros derivado de meta-models/Muse-Glimmer-1.5-30B-NVFP4 (licencia Apache-2.0) mediante una técnica de ortogonalización de pesos denominada Oblique Ridge-LDA v2, que modifica 18 capas `attn.o_proj` (L21–36, L40 y L46) sin tocar ninguna capa MLP.

El modelo está cuantizado en NVFP4 (bloque-16, `NVFP4-g16`) y empaquetado para GPUs Blackwell (`sm_120a`), con soporte de contexto global de 1 millón de tokens que cabe en 23,67 GiB de VRAM (compatible con GPUs de 24 GB). Incluye un drafter especulativo `Tree-DFlash2` con decodificación especulativa exacta (`TVD=0`) y decodificación `SAM K=63`, con tasas de decodificación verificadas de 335–534 t/s y hasta 2.513 t/s en edición de código.

Su relevancia radica en combinar un contexto de 1M tokens en VRAM consumer, cuantización NVFP4 nativa para Blackwell y un pipeline de inferencia con caché KV persistente en NVMe, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (bloque-16, `NVFP4-g16`); KV cache en `nvfp4` y `k8v8` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.jane` (JANEv001), paquete propietario del runtime Phylotic; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una variante finetuneada/abliterated del base Muse-Glimmer-1.5-30B-NVFP4. La modificación principal es la ortogonalización de pesos Oblique Ridge-LDA v2 (`O004`), aplicada exclusivamente a 18 capas `attn.o_proj` (capas L21–36, L40 y L46), sin cambios en las capas MLP. Esta técnica busca eliminar direcciones de rechazo en el espacio de atención para producir un modelo "uncensored" manteniendo el rendimiento del base.

A nivel de inferencia, el paquete incorpora innovaciones del motor Phylotic: cuantización NVFP4-g16 con QAT-exacto para KV global de 1M tokens en 23,67 GiB; prefill MLP con 2D TMA 1-term W4A4; respaldo perezoso de KV con CUDA VMM; y decodificación especulativa exacta con `Tree-DFlash2` y `SAM K=63` (`TVD=0`). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento (evaluado en MMLU-Pro y GPQA).
- Generación y edición de código (evaluado en LiveCodeBench v6; decodificación `SAM K=63` orientada a edición de código).
- Seguimiento de instrucciones (evaluado en IFEval).
- Contexto largo de 1M tokens con recuperación tipo "needle in a haystack" (3/3 PASS verificado).
- Decodificación especulativa exacta (`TVD=0`) mediante drafter `Tree-DFlash2`.
- Variante sin censura (abliterated) para reducir rechazos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 1M tokens de contexto y 23,67 GiB de VRAM, el modelo puede analizar libros completos, bases de código o expedientes legales en una sola pasada sin troceado, usando `--kv-mode nvfp4`.
- Edición de código asistida en producción: la decodificación `SAM K=63` alcanza 1.626–2.513 t/s en tareas de edición de código, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE con latencia baja.
- Atención al cliente multi-turno: el contexto de 1M tokens y la caché KV persistente en NVMe (restauración en 473,5 ms con 99,97% de acierto) permiten mantener sesiones largas con historial completo.
- Generación de código en GPUs consumer: cabe en una RTX 5090 de 32 GB (y en GPUs de 24 GB con KV en nvfp4), lo que habilita despliegues locales sin infraestructura de datacenter.
- Investigación sobre alineación y censura: al ser una variante abliterated con métricas comparadas frente al modelo stock (126/154 frente a 128/154), sirve para estudiar el impacto de la ortogonalización de capas de atención en el rendimiento.
- Servidores de inferencia de alto rendimiento: el motor Phylotic ofrece prefill de 12,23K–15,68K pp/s y decodificación de hasta 840 t/s (K4V4 peak), adecuado para cargas concurrentes con `phylotic-server`.
- Razonamiento científico y matemático: GPQA 82,5% y MMLU-Pro 78,6% lo hacen viable para asistentes de investigación técnica en dominios especializados.

## Benchmarks y rendimiento

Resultados verificados en 1× RTX 5090 32 GB (`sm_120a`, `c=1`), ledger de 154 ítems, `--kv-mode nvfp4`, 128K, `T=0.6`:

| Benchmark | Resultado | Comparación con stock |
|---|---|---|
| Total ledger | 126/154 (81,8%) | -2 vs stock |
| MMLU-Pro | 33/42 (78,6%) | +1 |
| GPQA | 33/40 (82,5%) | empate exacto |
| IFEval | 52/60 (86,7%) | no disponible |
| LiveCodeBench v6 | 8/12 (66,7%) | empate exacto |
| Subconjunto adicional | 93/114 (81,6%) | no disponible |

Rendimiento de inferencia:

| Métrica | Valor |
|---|---|
| Decodificación especulativa exacta (Tree-DFlash2) | 335–534 t/s |
| Decodificación K4V4 peak | 840 t/s |
| Edición de código (SAM K=63) | 1.626–2.513 t/s |
| Decodificación plana T=1 | 99,7 t/s |
| Prefill en frío (4K) | 15,68K pp/s (+64%) |
| Prefill en frío (64K) | 12,23K pp/s (+52%) |
| Contexto 1M en VRAM | 23,67 GiB peak, 3/3 Needles PASS |
| TTFT con prefijo caliente (64K RAM) | 18,0 ms |
| TTFT con prefijo caliente (64K nvfp4) | 49,4 ms |
| Restauración NVMe (64K) | 473,5 ms (13,8× vs frío, 99,97% hit) |
| Ahorro KV perezoso CUDA VMM (1M VA) | -7,41 GiB (k8v8) / -3,69 GiB (nvfp4 → 20,08 GiB idle) |
| Arranque en frío | 1,53 s |
| Throughput efectivo | 355,0 eff / 357,4 t/s decode |

## Requisitos de hardware

- VRAM para inferencia: 23,67 GiB peak con contexto de 1M y KV en nvfp4; 20,08 GiB en estado idle con CUDA VMM lazy KV.
- GPU recomendada: RTX 5090 32 GB (verificado); compatible con GPUs Blackwell `sm_120a`; cabe en GPUs de 24 GB con KV en nvfp4.
- GPU consumer: sí, en RTX 5090 y GPUs de 24 GB (p. ej. RTX 4090, aunque el soporte NVFP4 está orientado a Blackwell).
- Despliegue: motor Phylotic (`phylotic pull`, `phylotic run`, `phylotic-server`), con instalación vía `pip install -e ".[hf]"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 18,0 ms (64K RAM) / 49,4 ms (64K nvfp4); decodificación 335–534 t/s (Tree-DFlash2), 840 t/s peak K4V4, 1.626–2.513 t/s en edición de código; prefill 12,23K–15,68K pp/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored | 30B | 1M | Apache-2.0 | Paquete `.jane` (Phylotic) |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | no disponible | Apache-2.0 | Hugging Face (formato NVFP4) |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni del assistant en la información proporcionada, por lo que la comparación de rendimiento se limita a las diferencias reportadas frente al stock (-2 ítems en el ledger de 154).

## Limitaciones y advertencias

- Variante abliterated: la ortogonalización de 18 capas `attn.o_proj` puede degradar ligeramente la calidad (126/154 frente a 128/154 del stock) y aumentar el riesgo de respuestas inapropiadas o sesgadas al eliminar mecanismos de rechazo.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; como modelo de 30B, cabe esperar alucinaciones en dominios especializados.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe equilibrado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el paquete `.jane` depende del runtime Phylotic, cuyo soporte y mantenimiento son externos al modelo.
- Dependencia de hardware: el paquete está orientado a Blackwell (`sm_120a`) y NVFP4; en GPUs no Blackwell el soporte puede ser limitado o inexistente.
- Formato propietario: los pesos en `.jane` no son directamente compatibles con vLLM, llama.cpp u otros motores estándar; se requiere Phylotic.
- Modelo recién publicado (0 descargas, 0 likes): sin validación comunitaria ni ecosistema de terceros.
- La cuantización NVFP4 introduce pérdida de precisión frente a pesos en punto flotante completo; los benchmarks reportados ya la reflejan.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
