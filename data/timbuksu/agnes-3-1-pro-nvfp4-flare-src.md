# timbuksu/Agnes-3.1-Pro-NVFP4-FLARE-src

## Resumen

Agnes-3.1-Pro-NVFP4-FLARE-src es una cuantización de precisión mixta del modelo base Agnes-AI/Agnes-3.1-Pro, publicada por el usuario timbuksu en Hugging Face. El checkpoint combina NVFP4 para los expertos MoE enrutados y la tabla n-gram PLE, MXFP8 para las proyecciones densas de los bloques de atención y GDN, y BF16 para routers, normas, convoluciones y la cabeza de salida. El objetivo es reducir el peso en GPU de 88,26 GB a 76,15 GB (unos 70,92 GiB residentes) mediante deduplicación sin pérdida de capas repetidas, manteniendo una divergencia KL de 0,0484 frente al modelo BF16 original.

La relevancia de esta publicación es doble: por un lado, sirve de referencia técnica para quienes necesitan desplegar un MoE de gran tamaño en hardware con memoria limitada sin recurrir a una cuantización uniforme agresiva; por otro, el propio nombre del repositorio indica que está formateado para el contrato de preparación `qwen38`/`agnes31_pro` de Hyperflare. El modelo es solo de texto (`text-generation`), con soporte conversacional y uso de plantilla de chat específica de Agnes 3.1 Pro durante la calibración.

Técnicamente, el checkpoint ocupa 117.056.701.564 bytes (109,02 GiB) repartidos en 65 shards de safetensors con 346.082 tensores. El modelo base tiene 56 capas MoE con 512 expertos enrutados por capa y emplea capas ligadas en bucle (`20..23 == 24..27 == 28..31`), una innovación estructural que permite eliminar pesos duplicados en tiempo de ejecución. No se especifican parámetros totales, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (56 capas x 512 expertos enrutados) con bloques GDN y QSA, capas ligadas en bucle y tabla n-gram PLE; cuantización mixta NVFP4 / MXFP8 / BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (group_size=16) en expertos MoE y tabla PLE; MXFP8 (group_size=32, F8_E4M3 con escalas E8M0) en proyecciones densas; BF16 en routers, normas, convoluciones, `embed_tokens`, `lm_head`, `shared_expert.*`, `model.visual.*`, hiper-conexiones y proyecciones densas PLE |
| Idiomas soportados | no disponible (la calibración cubre inglés, código en 6 lenguajes, razonamiento STEM, uso de herramientas, texto de contexto largo y chino) |
| Licencia | other |
| Formato de pesos | safetensors (65 shards, 346.082 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 56 capas, cada una con 512 expertos enrutados. La cuantización distingue tres regímenes: los expertos enrutados se comprimen a NVFP4 con `group_size=16` usando escalas compartidas `weight_scale_2` e `input_scale` para `gate_proj`/`up_proj`, calibrado con GPTQ por bloques basado en Cholesky por lotes, ordenación de activaciones en bloques de 16, selección de escalas Four-Over-Six más cuadrática intra-grupo, activaciones cuantizadas `H2` y encogimiento de Hessiano empírico bayesiano (`h1_pool_shrink=0.1`, `h2_diag_shrink=0.05`). Las proyecciones densas de GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`) y QSA (`q_proj`, `k_proj`, `v_proj`, `o_proj`) se pasan a MXFP8 con `group_size=32`, pesos `F8_E4M3` y escalas de bloque `U8` E8M0, mientras que el resto de componentes críticos permanece en BF16.

Una innovación destacable es el tratamiento de las capas ligadas en bucle: las capas 20–23, 24–27 y 28–31 son idénticas byte a byte en el checkpoint BF16 de origen, y se cuantizaron con GPTQ de Hessiano agrupado en tres pasadas sobre los tres pasos del bucle (`lt256=0`, `zero=0`), emitiendo resultados bit a bit idénticos en `20==24==28`, `21==25==29`, `22==26==30` y `23==27==31`. Esto habilita una deduplicación sin pérdida en tiempo de ejecución que recupera 12.105.299.584 bytes (11,27 GiB) de VRAM. La tabla n-gram PLE (capa 1, 128 shards) también se cuantiza a NVFP4 con `group_size=16`, ocupando 26,82 GiB respaldados en host. La calibración se realizó sobre 509 secuencias multidisciplinares (530.630 tokens) formateadas con la plantilla de chat de Agnes 3.1 Pro en cubos de 1024, 2048 y 4096 tokens. En verificación retenida (6 secuencias de 1024 tokens frente al BF16 `dee00f89ec797912d6edc350e737b75887aa23d1`) se obtuvieron `kl_divergence=0.048395`, `top1_agreement=92,95%`, `bf16_ppl=3.8459`, `quant_ppl=3.8471` y `ppl_ratio=1.000323`.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla específica de Agnes 3.1 Pro.
- Razonamiento STEM adoptado en la calibración (secuencias de razonamiento matemático y científico).
- Generación de código en seis lenguajes distintos (según la composición del corpus de calibración).
- Uso de herramientas (tool use) contemplado en el corpus de calibración.
- Procesamiento de contexto largo, con cubos de calibración de hasta 4096 tokens.
- Capacidades multilingües parciales: inglés y chino en calibración, código multilingüe; no hay lista oficial de idiomas soportados.
- Bloques de atención con componentes QSA y `indexer.index_qk_proj` en BF16, lo que sugiere mecanismos de indexación/atención dispersa en la arquitectura base (no detallado en la información disponible).
- Hiper-conexiones y proyecciones densas PLE, propias de la arquitectura Agnes 3.1 Pro.

## Casos de uso

- Despliegue de un MoE de gran tamaño en GPUs con memoria limitada: la reducción de 88,26 GB a 76,15 GB residentes permite cargar el modelo en placas con 80 GB de VRAM sin recurrir a cuantizaciones más agresivas que degraden la calidad (ratio de perplejidad 1,0003).
- Servicio de chat conversacional de alta calidad: el checkpoint conserva routers, normas, `lm_head` y `embed_tokens` en BF16, lo que mantiene la fidelidad de la cabeza de salida y la estabilidad de la generación conversacional.
- Asistentes de programación multilingüe: el corpus de calibración incluye código en seis lenguajes, de modo que el modelo ha sido calibrado para minimizar el error de cuantización en ese dominio.
- Razonamiento STEM en producción con requisitos de memoria estrictos: las secuencias de razonamiento STEM forman parte de la calibración, y la cuantización de expertos permite servir el modelo en nodos con 80 GB.
- Procesamiento de documentos largos: la calibración con cubos de 4096 tokens y texto de contexto largo reduce el impacto de la cuantización en ventanas extensas, aunque la longitud máxima real no está especificada.
- Evaluación de técnicas de cuantización mixta: el checkpoint sirve como referencia reproducible para comparar NVFP4 + MXFP8 + BF16 frente al modelo BF16 original con métricas publicadas (KL, top-1, PPL).
- Integración en pipelines gestionados por Hyperflare: el repositorio declara estar formateado para el contrato de preparación `qwen38`/`agnes31_pro`, por lo que encaja en despliegues que sigan ese contrato.
- Investigación sobre deduplicación de capas ligadas en bucle: la verificación byte a byte de `20..23 == 24..27 == 28..31` ofrece un caso de estudio sobre ahorro de VRAM sin pérdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de verificación de la cuantización frente al modelo BF16 de origen:

| Metrica | Valor |
|---|---|
| Divergencia KL | 0,048395 |
| Acuerdo top-1 | 92,95% |
| Perplejidad BF16 (`bf16_ppl`) | 3,8459 |
| Perplejidad cuantizada (`quant_ppl`) | 3,8471 |
| Ratio de perplejidad (`ppl_ratio`) | 1,000323 |

Las métricas se obtuvieron sobre 6 secuencias retenidas de 1024 tokens, lo que constituye una muestra pequeña y no equivale a una evaluación de capacidades como razonamiento o código.

## Requisitos de hardware

- Peso total del checkpoint en disco: 117.056.701.564 bytes (109,02 GiB) en 65 shards de safetensors.
- Peso residente en GPU tras deduplicar capas ligadas en bucle: 76,15 GB (aproximadamente 70,92 GiB) antes de la compresión de escalas CSF.
- Ahorro por deduplicación: 12.105.299.584 bytes (11,27 GiB) de VRAM.
- Tabla PLE n-gram (capa 1, 128 shards): 26,82 GiB, respaldada en host (no necesariamente residente en GPU).
- GPU recomendadas: placas con 80 GB de VRAM (A100 80GB, H100 80GB) son el objetivo natural por el tamaño residente; no se especifica compatibilidad con GPUs de menor memoria.
- No hay información sobre si el modelo cabe en GPUs de consumo (RTX 4090, 24 GB) ni sobre cuantizaciones adicionales (por ejemplo, GGUF) para ese escenario.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`; el sufijo `NVFP4`/`MXFP8` sugiere dependencia de kernels específicos de NVIDIA (ModelOpt) y, según la model card, de un contrato de preparación de Hyperflare. No se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / formato | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Agnes-3.1-Pro (BF16) | MoE base | 88,26 GB residentes en GPU | no disponible | other | Disponible en Hugging Face |
| Agnes-3.1-Pro-NVFP4-FLARE-src | MoE cuantizado NVFP4/MXFP8 | 76,15 GB residentes; 109,02 GiB en disco | no disponible | other | Este repositorio |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es frente al modelo base BF16: el checkpoint cuantizado reduce el peso residente en 11,27 GiB con un ratio de perplejidad de 1,000323 y un acuerdo top-1 del 92,95% en la verificación retenida. No se dispone de información sobre otros modelos de la misma familia o de otros MoE comparables para esta ficha.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los términos para uso comercial; hay que consultar la licencia del modelo base `Agnes-AI/Agnes-3.1-Pro` antes de usarlo en producción.
- La verificación de calidad se limita a 6 secuencias de 1024 tokens; no hay evaluación exhaustiva por dominio ni benchmarks públicos.
- Requiere kernels específicos (NVFP4, MXFP8, ModelOpt) y código personalizado (`custom_code`), por lo que la portabilidad a otros backends o a hardware no NVIDIA no está garantizada.
- El contrato de preparación `qwen38`/`agnes31_pro` de Hyperflare condiciona el despliegue; fuera de ese entorno puede requerir adaptaciones.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01, lo que indica que es una publicación muy reciente y sin validación comunitaria.
- La tabla PLE ocupa 26,82 GiB respaldados en host: el rendimiento puede degradarse si el almacenamiento anfitrión es lento o la memoria del sistema es insuficiente.
- No se especifican sesgos conocidos, riesgo de alucinación, limitaciones idiomáticas ni longitud de contexto máxima; deben evaluarse directamente.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timbuksu/Agnes-3.1-Pro-NVFP4-FLARE-src
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Revisión del modelo base usada: `dee00f89ec797912d6edc350e737b75887aa23d1`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
