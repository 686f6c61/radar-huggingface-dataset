# SLM-Records/glossia__Rambley-V2-Next-50M

## Resumen

Rambley-V2-Next-50M es un modelo de lenguaje de aproximadamente 50 millones de parámetros (49.718.600 pesos) desarrollado por el colectivo glossia y distribuido en el Hub bajo el espacio SLM-Records. Es un ajuste fino (fine-tuning) sobre el checkpoint base glossia/Rambley-V2-Next-50M-Pretrain, entrenado con una mezcla de datos más amplia que la versión anterior y con un midtraining sobre una versión mayor de la mezcla previa.

El modelo esta disenado para la categoria de small language models (SLM) de menos de 50M de parametros, donde compite por el primer puesto en el leaderboard de glossia y por el tercer puesto en el leaderboard abierto de SLM de AxiomicLabs (segun los datos de la model card, con un PR pendiente de fusion). Su relevancia radica en que aplica tecnicas de arquitectura modernas (atencion con cabeceras virtuales, attention sinks aprendidos, HoPE, sliding window de 128 tokens, Hyperconnections) y entrenamiento nativo en FP8, todo ello en un presupuesto de parametros muy reducido.

La ventana de contexto nativa es de 2048 tokens. El repo ocupa 0,1 GB en formato safetensors y el modelo se publica con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con SwiGLU, Virtual Head Attention (32 fake query heads y 8 physical query heads), headwise gated attention, learned attention sinks, patron SWA:SWA:GQA con ultima capa forzada a GQA, sliding window de 128, HoPE positional embeddings e Identity Hyperconnections |
| Parametros totales | 49.718.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (nativa) |
| Tipos de cuantizacion | FP8 nativo en entrenamiento; no se detallan formatos de cuantizacion para inferencia en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

Rambley-V2-Next-50M es un transformer de 49,7M de parametros con modificaciones reseñables frente al transformer estandar. Los MLP usan SwiGLU. La atencion incorpora Virtual Head Attention con 32 cabeceras de consulta "falsas" y 8 fisicas (Ding et al., 2026), gating por cabecera en lugar de por elemento (Qiu et al., 2025), attention sinks aprendidos en cada cabecera (OpenAI, 2026; LLM-Core Xiaomi, 2026) y un patron de atencion SWA:SWA:GQA con la ultima capa forzada a GQA, con ventana deslizante de 128 tokens (Qiao et al., 2026). Las posiciones se codifican con HoPE (Chen et al., 2024) tanto en capas SWA como GQA, y se usan Identity Hyperconnections. El modelo se entreno nativamente en FP8 y empleo optimizadores Muon (LR 0.02, con restricciones de norma Hiperball en matrices) y AdamW (LR 0.002, sin weight decay ni Hiperball, para embeddings y vectores), con scheduler AIR (Yu et al., 2026). El 60% del presupuesto de tokens de pretraining se dedico a pretraining a nivel de patch (Shao et al., 2025; Peng et al., 2026).

La model card declara el uso de las mezclas glossia/picl-text, IFM/TxT360-v2, HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, ByteDance-Seed/mga-fineweb-edu y gvlassis/ClimbMix. Una nota relevante sobre los datos: solo se usaron los clusters 2, 6, 12 y 15 de ClimbMix, lo que excluye explicitamente el cluster de matematicas y la mayor parte de los clusters STEM. No se menciona RLHF, DPO ni un proceso de alineamiento post-entrenamiento en la informacion disponible. El codigo de pretraining esta publicado en https://code.allura.moe/fizz/lobotomy.

## Capacidades

- Generacion de texto autoregresiva en contextos de hasta 2048 tokens.
- Razonamiento basico y respuesta a preguntas de sentido comun (segun los benchmarks de ARC, HellaSwag y PIQA).
- Continuacion de texto y tareas de modelado de lenguaje.
- Capacidad matematica limitada: arithmark-3 con 34,90% raw y normalized; la mezcla de datos excluye el cluster de matematicas de ClimbMix.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- Soporte multilingue: no disponible.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre tecnicas de atencion eficiente: el modelo reune en 50M de parametros cabeceras virtuales, attention sinks, SWA y HoPE, por lo que sirve como banco de pruebas de bajo coste para validar estas ideas antes de escalar a modelos mayores.
- Prototipado rapido en local: con 0,1 GB de pesos y 2048 tokens de contexto, se puede cargar en CPU o en GPUs integradas para pruebas de generacion y de pipelines de inferencia sin coste de GPU.
- Benchmarking de SLMs: util para comparar tecnicas de entrenamiento en FP8 con Muon y scheduler AIR frente a baselines convencionales en la misma escala de parametros.
- Filtrado y scoring de textos: como modelo de continuidad de frases o de perplejidad para pre-filtrar corpus de entrenamiento en pipelines de datos.
- Educacion y demostraciones: ejemplo didactico para explicar attention sinks, sliding window attention y positional embeddings en cursos de arquitecturas de transformers.
- Experimentos de destilacion y midtraining: el checkpoint base (glossia/Rambley-V2-Next-50M-Pretrain) permite reproducir el proceso de midtraining y ajuste sobre mezclas de datos especificas.
- Inferencia en entornos con restricciones de memoria extrema: escenarios embebidos o de servidor sin GPU donde un modelo de 50M es la unica opcion viable con decodificacion en tiempo adecuado.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot, filtro none):

| Tarea | Version | Metrica | Valor | Stderr |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0.2116 | ± 0.0119 |
| arc_challenge | 1 | acc_norm | 0.2577 | ± 0.0128 |
| arc_easy | 1 | acc | 0.4924 | ± 0.0103 |
| arc_easy | 1 | acc_norm | 0.4499 | ± 0.0102 |
| hellaswag | 1 | acc | 0.3005 | ± 0.0046 |
| hellaswag | 1 | acc_norm | 0.3281 | ± 0.0047 |
| piqa | 1 | acc | 0.6360 | ± 0.0112 |
| piqa | 1 | acc_norm | 0.6376 | ± 0.0112 |
| arithmark-3 | - | raw / normalized | 34.90% / 34.90% | no disponible (349/1000) |

Datos adicionales de la evaluacion arithmark-3 (1000 ejemplos, 674,7 ejemplos/s): elementary_school_math_continuation::addition::grades_1_2::easy 20,31%; comparison::grades_2_3::medium 20,45%; comparison_difference::grades_2_3::medium 27,08%; data::grades_2_3::easy 37,21% raw / 32,56% normalized; division::grades_3_4::medium 35,19%; fractions_counting::grades_3_4::medium 20,00% / 22,00%; geometry_area::grades_4_5::medium 69,23% / 71,15%. La evaluacion se ejecuto en bfloat16 con un total de 49.718.600 parametros.

La model card afirma que el modelo es el lider actual por debajo de 50M en el glossia SLM leaderboard (https://huggingface.co/spaces/glossia/SLM-leaderboard) y tercero en el AxiomicLabs Open SLM Leaderboard (https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard) con un PR pendiente de fusion. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 49,7M de parametros, aproximadamente 0,1 GB en bfloat16 (pesos completos) y alrededor de 0,05 GB en cuantizacion de 8 bits; el KV cache a 2048 tokens es despreciable en la practica.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe sobradamente en RTX 3060/4060/4090, e incluso en GPUs integradas. Para lotes grandes en servidores, A100/H100 no aportan ventaja por el tamano del modelo, aunque pueden usarse.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: al ser un modelo de codigo personalizado (`custom_code`, arquitectura `rambley_v2`), requiere `trust_remote_code=True`; no se confirma compatibilidad directa con llama.cpp, Ollama, vLLM o TGI en la informacion disponible. El despliegue con transformers y PyTorch es la via documentada implicitamente.
- Latencia y throughput: la model card reporta 674,7 ejemplos/s en la evaluacion de arithmark-3 (tokenizacion 0,24 s, evaluacion 1,48 s), en un entorno no especificado. No se ofrecen cifras de latencia de generacion ni de tokens/s.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la informacion proporcionada. La model card indica que el modelo ocupa el primer puesto en el glossia SLM leaderboard para la categoria sub-50M y el tercero en el AxiomicLabs Open SLM Leaderboard, pero no se nombran los modelos con los que se compara ni sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rambley-V2-Next-50M | 49,7M | 2048 | cc-by-sa-4.0 | Hugging Face (SLM-Records/glossia__Rambley-V2-Next-50M) |
| Alternativas sub-50M del glossia SLM leaderboard | no disponible | no disponible | no disponible | no disponible |
| Alternativas del AxiomicLabs Open SLM Leaderboard | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de conocimiento y sentido comun: acc_norm de 0,2577 en ARC-Challenge y 0,3281 en HellaSwag, propios de un modelo de 50M, insuficientes para aplicaciones que exijan fiabilidad.
- Capacidad matematica limitada (34,90% en arithmark-3) y agravada por la exclusion del cluster de matematicas y de la mayor parte de los clusters STEM de ClimbMix durante el entrenamiento.
- Riesgo alto de alucinacion: a esta escala no hay alineamiento documentado ni validacion factual; no debe usarse para generacion de contenido factual sin verificacion humana.
- Ventana de contexto corta (2048 tokens) y ventana deslizante de 128 tokens con patron SWA:SWA:GQA: el modelo no puede aprovechar contexto largo y el recuerdo a largo plazo dentro del contexto sera limitado.
- Idiomas soportados no disponibles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles, dado que las mezclas de datos son mayoritariamente en ingles.
- Restricciones de licencia: CC-BY-SA-4.0 obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; puede no ser compatible con productos comerciales cerrados.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo del autor y complica la integracion con runtimes estandar como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline de inferencia; la madurez del ecosistema alrededor del modelo es muy baja.
- La model card no detalla el proceso de ajuste fino ni si hubo etapas de alineamiento, por lo que el comportamiento en produccion no ha sido evaluado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V2-Next-50M
- Modelo base: https://huggingface.co/glossia/Rambley-V2-Next-50M-Pretrain
- Leaderboard SLM de glossia: https://huggingface.co/spaces/glossia/SLM-leaderboard
- Leaderboard open SLM de AxiomicLabs: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Codigo de pretraining: https://code.allura.moe/fizz/lobotomy
- Discord del proyecto: https://discord.gg/6acXmq3yx2
- Virtual Head Attention (Ding et al., 2026): https://arxiv.org/abs/2610.17959v1
- Headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Learned attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Learned attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Sliding window / SWA (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- HoPE positional embeddings (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Identity Hyperconnections (2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Muon con Hiperball (Wen et al., 2026): https://arxiv.org/abs/2606.16899v1
- AIR LR scheduler (Yu et al., 2026): https://arxiv.org/abs/2610.40362
- Datasets: https://huggingface.co/datasets/glossia/picl-text, https://huggingface.co/datasets/IFM/TxT360-v2, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/common-pile/libretexts_filtered, https://huggingface.co/datasets/ByteDance-Seed/mga-fineweb-edu, https://huggingface.co/datasets/gvlassis/ClimbMix
