# ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P37.5-Basalt-NVFP4 es un paquete de pesos cuantizado en NVFP4 para el motor de inferencia Basalt, derivado del checkpoint `aadeshdev/Qwen4-35B-A3B-HOPE`. Se trata de una variante MoE de Qwen4 con 37,5% de expertos podados mediante la técnica HOPE (Higher-Order Pruning of Experts, de AWS), que deja 160 expertos enrutados por capa con 8 activos por token, conservando íntegros los pesos de PLE (n-gram embeddings), visión y el bloque MTP independiente de 256 expertos.

El modelo se distribuye como un único archivo `.basalt` de 35,90 GiB con pesos NVFP4 para expertos, cuantización Q6_K/Q8_0 para capas densas y Q8_0 para la tabla PLE, lo que permite ejecutarlo en GPU de consumo con streaming desde SSD cuando la VRAM no alcanza. La relevancia principal es técnica: demuestra que un MoE de ~35B totales con ~3B activos puede servirse a 135-144 tok/s en una GPU portátil de 12 GB gracias a decodificación especulativa MTP y caché de expertos adaptativa.

Advertencia crítica: el propio autor indica el 2026-12-16 que los 36 shards del repositorio están corruptos y no deben descargarse. La ficha documenta el modelo tal como está especificado, pero el artefacto actual no es utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas, PLE (n-gram embeddings), MTP (multi-token prediction) y proyección de visión |
| Parametros totales | ~35B (denominación Qwen4-35B-A3B del modelo base) |
| Parametros activos | ~3B (8 de 160 expertos enrutados por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) según pruebas del autor; 131.072 en configuraciones habituales |
| Tipos de cuantizacion | NVFP4 (expertos), Q6_K y Q8_0 (capas densas), Q8_0 (PLE), KV cache int8 o nvfp4 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete único `.basalt` (formato propietario del motor Basalt) |
| Tamano del repo | 24,6 GB (según Hugging Face); archivo `.basalt` de 35,90 GiB |
| Expertos enrutados por capa | 160 (tras poda del 37,5%) |
| Expertos activos por token | 8 |
| Bloques MTP | Independiente, 256 expertos |
| Biblioteca | Basalt (v0.7.1 en las pruebas) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con aproximadamente 35B de parámetros totales y ~3B activos por token. Sobre esa arquitectura, la técnica HOPE elimina el 37,5% de los expertos enrutados por capa (quedando 160 en lugar de los originales), manteniendo el mismo número de expertos activos (8 por token). Se preservan sin poda los componentes PLE, de visión y el bloque MTP, lo que permite seguir usando decodificación especulativa con el bloque MTP de 256 expertos.

La cuantización NVFP4 se aplica a los pesos de los expertos, con bloques `gate|up|down` y escalas de matriz en FP32; el resto de tensores del lenguaje (incluidas las capas densas y la tabla PLE) se almacenan en Q6_K o Q8_0. El paquete incluye tokenizer, chat template, proyección de visión (`vision/mmproj`), tensores de hiperconexión (`hc8`) y metadatos con `qwen4exp.expert_count = 160`.

No se dispone de información detallada sobre el dataset de entrenamiento del modelo base, el número de tokens procesados, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento. Tampoco se documenta el proceso exacto de poda de expertos más allá de la nomenclatura HOPE y la referencia al paper arXiv:2609.18916.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento de múltiples pasos con modo de pensamiento configurable (`--reasoning-effort high`, presupuesto de 16.000 tokens en las pruebas del autor).
- Generación de código (Python verificado en pruebas de humo; sin benchmark HumanEval publicado).
- Matemáticas: 97% en GSM8K (muestra de 200 ítems, 194 correctos).
- Seguimiento de instrucciones: 69,9% prompt / 78,7% instrucción en IFEval (configuración loose, 200 ítems).
- Procesamiento de imágenes: soporte de visión mediante `vision/mmproj` y flag `--vision dynamic` en el motor Basalt (desactivada por defecto en las pruebas).
- Decodificación especulativa con MTP (bloque independiente de 256 expertos) que acelera la generación.
- Contexto extenso: probado hasta 88.911 tokens de entrada sin OOM en una GPU de 8 GB, y hasta 1M tokens de ventana con degradación controlada de throughput.
- No se documenta soporte explícito de tool calling, function calling ni modo agente multi-paso.

## Casos de uso

- Atención al cliente en chino e inglés: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 131K tokens en configuraciones habituales) y responde a 135-144 tok/s en una GPU de 12 GB, lo que permite latencias de respuesta bajas en producción.
- Asistente de programación local: con ~3B parámetros activos y cuantización NVFP4, se puede desplegar en un portátil con RTX 5070 Ti o RTX 5060 y generar código Python con decodificación especulativa MTP, reduciendo el coste frente a APIs en la nube.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar manuales, informes o bases de código completas en una sola pasada, con throughput sostenido (>135 tok/s a 131K de contexto).
- Razonamiento matemático asistido: el 97% en GSM8K lo hace adecuado para tutores o validadores de problemas aritméticos de nivel escolar, con modo de pensamiento activado para problemas complejos.
- Servicio de inferencia en hardware de consumo: el paquete Basalt con streaming de expertos desde SSD permite servir el modelo en equipos con 8 GB de VRAM y 16 GB de RAM, útil para prototipos, demos o entornos sin GPU de datacenter.
- Evaluación de técnicas de poda de expertos: investigadores que estudien HOPE o pruning de MoE pueden usar este paquete como referencia reproducible, comparando el P37.5 con el modelo base sin podar.
- Procesamiento multimodal básico: con `--vision dynamic` activado, el modelo puede recibir imágenes junto a texto para tareas de descripción o VQA, aunque el autor no publica benchmarks de visión.

## Benchmarks y rendimiento

| Benchmark | Resultado | Muestra | Notas |
|---|---|---|---|
| GSM8K | 97% | 200 (194 correctos) | EvalScope 1.15.1 |
| IFEval (prompt, loose) | 69,9% | 200 | EvalScope 1.15.1 |
| IFEval (inst, loose) | 78,7% | 200 | EvalScope 1.15.1 |
| C-Eval (3 subconjuntos) | no disponible | — | No medido |
| MMLU | no disponible | — | No medido |
| HumanEval | no disponible | — | No medido |

Rendimiento de inferencia medido por el autor (RTX 5070 Ti Laptop 12 GB, Basalt v0.7.1, KV int8, MTP activado):

| Escenario | Decode (tok/s) | Notas |
|---|---|---|
| 16K contexto, sin MTP | 121 | — |
| 16K contexto, con MTP | 144 | Aceptación 63%, dl=2,0 |
| 131K contexto, con MTP | 135 | Aceptación 54%, hit de expertos 95,7% |
| 1M contexto, con MTP | 143 | — |

En RTX 5060 Laptop (8 GB VRAM, 16 GB RAM): 18,6-37,2 tok/s de decode según contexto, con prefill de 1.622-2.997 tok/s y carga de 6,9 GiB de VRAM más ~13 GiB de RAM.

## Requisitos de hardware

- VRAM para inferencia: ~13,1-13,3 GiB de carga total (9,2 GiB en GPU + 4,1 GiB en RAM) con `--expert-cache auto` en una GPU de 12 GB; ~6,9 GiB de VRAM + ~13 GiB de RAM en una GPU de 8 GB, con expertos adicionales leídos desde SSD.
- GPU recomendadas: RTX 5070 Ti Laptop (12 GB) y RTX 5060 Laptop (8 GB) validadas por el autor; GPUs de datacenter (A100, H100) no han sido probadas en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con al menos 16 GB de RAM del sistema; el motor degrada a streaming desde SSD si no hay memoria suficiente.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt serve`), con flags `--expert-cache auto`, `--kv int8` o `nvfp4`, `--ple-io direct` (único aceptado), `--spec 0` o `--spec 8`, y `--vision off` o `dynamic`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 135-144 tok/s en RTX 5070 Ti con MTP; 18,6-37,2 tok/s en RTX 5060 según contexto; prefill de 1.622-4.724 tok/s.
- Para activar MTP (`--spec 8`) es obligatorio disponer de un perfil de expertos `qwen4exp-40x160.prof` en `data/profiles/`; sin él el motor rechaza el arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-HOPE-P37.5-Basalt-NVFP4 | ~35B | ~3B | hasta 1M | Apache 2.0 | Repositorio actual corrupto; autor redirige a versión Uncensored |
| aadeshdev/Qwen4-35B-A3B-HOPE (base) | ~35B | ~3B | no disponible | no disponible | Disponible en HF (referenciado como base) |
| ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4 | ~35B | ~3B | hasta 1M | no disponible | Disponible; verificado por el autor el 2026-12-16 |
| Qwen4-35B-A3B sin podar | ~35B | ~3B | no disponible | no disponible | No referenciado en la información |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los 36 shards del repositorio están corruptos según el propio autor (2026-12-16): el SHA-256 no coincide con `sha256.txt`, hay shards duplicados o desalineados (`part-000`, `part-013`, `part-030` comparten cabecera `BASALTMF`; `part-011` = `part-024`; `part-012` = `part-025`) y el motor Basalt falla al cargar. No debe descargarse ni usarse.
- Los archivos auxiliares `parts-sha256.txt`, `parts.json` y `reassemble.md` están desactualizados (listan un solo shard frente a los 36 reales).
- El modelo solo está validado en chino e inglés; otros idiomas no están soportados oficialmente.
- La poda del 37,5% de expertos puede degradar capacidades en dominios especializados no cubiertos por los benchmarks publicados (solo GSM8K e IFEval).
- No hay benchmarks publicados de MMLU, HumanEval, C-Eval ni de visión, lo que impide evaluar el impacto real de la poda.
- El motor Basalt es propietario y exclusivo; no hay soporte para vLLM, llama.cpp, Ollama ni otros runtimes estándar, lo que limita la portabilidad.
- `--ple-io buffered` es rechazado por el motor; solo funciona `direct`.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos del modelo base no documentados.
- El rendimiento en GPUs de datacenter no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el paquete solo es ejecutable con Basalt, cuya licencia de uso no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4
- Modelo base: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- Versión Uncensored (alternativa verificada): https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4
- Paper HOPE (referencia arXiv): arxiv:2609.18916
