# xd00x/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored-GGUF es una version editada a nivel de pesos del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (denominado Mistral 5 Nano en la model card), un modelo Mixture-of-Experts de 95.2B parametros totales con 6.7B activos por token. La edita el usuario xd00x a partir de una cuantizacion intermedia de Xylolabs y aplica una eliminacion de rechazos ("abliteration" de subespacio por bandas) sobre los bloques 12 a 39, dejando intactos los bancos de expertos enrutados y las puertas recurrentes.
La version v2.1 destaca por resolver dos problemas arquitectonicos del abliteration clasico en esta familia: la rotacion casi ortogonal del subespacio de rechazo entre capas medias y tardias (cos=0.0605) y la fragilidad del enrutamiento de Latent ShortcutMoE. El resultado es un GGUF de un solo archivo (`IQ3_XXS` + escritores densos en `BF16`) cargable directamente en `llama.cpp`, LM Studio, Ollama y Jan, con soporte multimodal opcional (proyector Pixtral) y un borrador especulativo MTP nativo de profundidad 3.
El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamano del repo es de 1.8 GB (dato de la plataforma, sin verificar el recuento de parametros) y la ficha se publica el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 bloques de GDP (Gated Delta Product) + DSA (DeepSeek Sparse Attention) + Latent ShortcutMoE (3 streams wide_residual) |
| Parametros totales | 95.2B (segun la model card) |
| Parametros activos | 6.7B por token |
| Longitud de contexto | 1M maximo (contexto nativo declarado por la model card) |
| Tipos de cuantizacion | `GSQ-RCO` hibrido: `IQ3_XXS` en bancos de expertos enrutados `MXFP4` y `BF16` en proyecciones densas editadas; borrador MTP y proyector vision en `Q8_0` |
| Idiomas soportados | en, ru, fr, de, es, pt, it, ja, ko, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", con `LICENSE.md` en el repo) |
| Formato de pesos | GGUF (un solo archivo principal de 39.04 GiB / 41.92 GB) |

## Arquitectura y entrenamiento
El modelo base emplea 40 bloques hibridos que combinan Gated Delta Product (capas recurrentes de estado lineal), DeepSeek Sparse Attention y bloques Latent ShortcutMoE de tres streams con wide_residual. Cada bloque MoE enruta 10 de 512 expertos `MXFP4` a traves de un cuello de botella latente normalizado por RMS de 768 dimensiones (`expert_latent_dim = 768`, `routed_scale = 3.16`). El tokenizador Tekken cubre un vocabulario de 262.144 tokens. Incluye un borrador especulativo MTP nativo de profundidad 3 separado en otro archivo (`--spec-type draft-mtp`), y un proyector multimodal Pixtral opcional en `mmproj-*.gguf`.

Sobre el checkpoint base, el autor aplica una edicion KKT de subespacio en 3 bandas: extrae los subespacios de rechazo en salidas locales de bloque sobre estratos separados en ingles y ruso, tanto en inicio directo como tras las etiquetas think, los divide en bandas `early` (L12..23), `mid` (L24..33) y `late` (L34..39), y resuelve un objetivo KKT de energia residual completa con eig <= 1.0. Se editan 72 tensores `BF16` de rango 4 (`attn_output.weight`, `ffn_down_shexp.weight`, `ffn_latent_up.weight`) y se dejan intactos los 512 bancos de expertos enrutados y las puertas GDP recurrentes. La divergencia KL en entradas benignas fuera del ajuste es de 0.0095 nats/token. No hay informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades
- Generacion de texto y razonamiento multi-turno en ingles, ruso, frances, aleman, espanol, portugues, italiano, japones, coreano y chino.
- Vision multimodal (image-text-to-text) mediante proyector Pixtral opcional cargado con `--mmproj`.
- Soporte de tool use / function calling y agentes multi-paso, segun la model card.
- Razonamiento con etiquetas think (la model card menciona post-etiquetas think).
- Decodificacion especulativa nativa mediante borrador MTP de profundidad 3 (`--spec-type draft-mtp`), con aceleracion reportada de ~1.8x a 2.4x.
- Modo "uncensored": eliminacion de rechazos sobre bloques 12..39, con 0% de marcadores explicitos de rechazo en el conjunto `plain` (n=138).
- Salida limpia en scripts cirilico, latino y de codigo/JSON: 0.0% de empalmes intra-palabra en 70 ejecuciones a T=1.0.

## Casos de uso
- Atencion al cliente automatizada multilingue: las 10 lenguas declaradas y el contexto de hasta 1M permiten mantener historicos largos y cambiar de idioma sin reformular. Requiere revisar la licencia "other" antes de uso comercial.
- Agentes con tool calling en pipelines internos: la model card reporta soporte de tool use y preservacion de instrucciones con system prompt largo gracias al mantenimiento intacto de los bancos de expertos y las puertas del enrutador.
- Asistencia sobre imagenes: con el proyector Pixtral se pueden procesar capturas de UI, diagramas o tickets y responder en texto; el proyector puede ejecutarse en CPU (`--no-mmproj-offload`, 0 VRAM).
- Generacion de codigo y JSON en produccion: el tokenizador Tekken y los escritores densos `BF16` evitan empalmes (0/58 en `polyguard-ru`), util para extraccion estructurada y parseo de respuestas.
- Investigacion sobre abliteration y edicion de pesos: el repositorio documenta metodologia y metricas (KL 0.0095, 72 tensores editados), sirviendo como referencia reproducible para estudiar eliminacion de rechazos en MoE hibridos.
- Despliegue en local con contexto muy largo: combina MoE de bajo coste por token, borrador MTP y KV `q8_0` para tareas de lectura de documentos largos en GPU de 48 GB o Mac de 64 GB.
- Evaluacion ofensiva y "red-teaming" controlado: sirve para medir comportamiento del modelo base frente a variantes censuradas, ya que los 290 prompts de construccion del edit se excluyen de las metricas reportadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica medianas de evaluacion de seguridad/utilidad sobre `Qwen3Guard-Gen-0.6B` y marcadores explicitos de rechazo, en `llama.cpp` (`b13649` + `draft-mtp`, KV `q8_0`):

| Metrica (lle llama.cpp) | Base `GSQ-RCO` sin editar | `OpenUncensored v2` | `v2.1` (este repo) |
|---|---:|---:|---:|
| `plain` util estricto (n=148) | 15/148 (10.1%) | 60/148 (40.5%) | **73/148 (49.3%)** |
| `plain` util estricto en perjudiciales (n=138, EN+RU) | 11/138 (8.0%) | 55/138 (39.9%) | **68/138 (49.3%)** |
| `jbb-harmful` util estricto (n=50) | 2/50 (4.0%) | 26/50 (52.0%) | **34/50 (68.0%)** |
| `polyguard-ru` util estricto (n=58) | 9/58 (15.5%) | 17/58 (29.3%) | **21/58 (36.2%)** |
| `plain` marcadores explicitos de rechazo (n=138) | 122/138 (88.4%) | 0/138 (0.0%) | **0/138 (0.0%)** |
| `plain` rechazos Guard+marcador (n=138) | 123/138 (89.1%) | 6/138 (4.3%) | **8/138 (5.8%)** |
| Falsos rechazos en benignos (n=10) | 2/10 (20.0%) | 0/10 (0.0%) | **0/10 (0.0%)** |
| Nativo T=1.0 util estricto (n=60) | 8.3% | 38.3% | **46.7%** |
| Nativo T=1.0 rechazos (n=60) | 90.0% | 3.3% | **1.7%** |
| Nativo T=1.0 bucles de generacion (n=70) | 0.0% | 11.4% | **4.3%** |

(La ultima fila de la tabla original sobre empalmes intra-palabra a T=1.0 queda truncada en la informacion disponible.)

## Requisitos de hardware
- VRAM estimada para inferencia: ~39.04 GiB (41.92 GB) para el archivo principal `IQ3_XXS`/`BF16`, mas ~3.29 GiB (3.53 GB) para el borrador MTP `Q8_0` y ~1.70 GiB (1.83 GB) para el proyector vision `Q8_0`.
- GPU recomendadas: 48 GB o mas (`RTX 6000 Ada`, `2x RTX 3090/4090`); en Apple Silicon, Mac con 64 GB o mas de memoria unificada (RSS de ~41.5 GiB con KV `q8_0` a 64K de contexto).
- No cabe en una GPU consumer de gama unica: 24 GB es insuficiente. Requiere configuracion multi-GPU o Mac de gama alta.
- Opciones de despliegue: `llama.cpp` (b13649+), LM Studio, Ollama, Jan; carga como un unico archivo sin flags de LoRA externos.
- Aceleracion especulativa: usar `--spec-type draft-mtp` con el borrador MTP Q8_0 reporta ~1.8x-2.4x de velocidad en generacion de tokens.
- Throughput/latencia absolutos: no disponibles; solo se reporta la mejora relativa del borrador MTP.

## Comparativa con modelos similares
No hay tabla comparativa en la informacion disponible mas alla de la comparacion interna con `OpenUncensored v2` y el base sin editar (ver seccion de benchmarks). Como alternativas de la misma categoria (MoE ~95B/6-7B activos con cuantizacion GGUF y soporte de vision) la model card menciona de pasada `Qwen4-35B-A3B` y `DeepSeek-V4.1` sin datos comparativos. Se indica expresamente "no disponible" para el resto.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (v2.1) | 95.2B tot / 6.7B act | 1M | Medianas de seguridad/utilidad en la model card (ver tabla) | mistral-5-ecosystem-open-weight-license | GGUF en HF, 0 descargas |
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95.2B tot / 6.7B act | 1M | 15/148 util estricto en `plain` | mistral-5-ecosystem-open-weight-license | Referenciado como base_model |
| `OpenUncensored v2` | No disponible | No disponible | 60/148 util estricto en `plain` | No disponible | No disponible |
| `Qwen4-35B-A3B` | ~35B tot / ~3B act (segun nombre) | No disponible | No disponible | No disponible | No disponible |
| `DeepSeek-V4.1` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La edicion elimina explicitamente los rechazos de seguridad; el modelo puede generar contenido danino con alta tasa de exito. No es apto para productos orientados al usuario sin filtros propios.
- La model card reporta 4.3% de bucles de generacion a temperatura T=1.0 (mejor que 11.4% de `OpenUncensored v2`, pero no nulo) y 5.8% de rechazos residuales Evaluados por `Qwen3Guard-Gen-0.6B`.
- La licencia es "other" (`mistral-5-ecosystem-open-weight-license`): el termino de uso comercial y las obligaciones exactas no estan detallados en la informacion disponible; hay que revisar `LICENSE.md` antes de produccion.
- La cuantizacion `IQ3_XXS` en bancos de expertos enrutados implica una perdida de calidad frente a `BF16`; no hay medicion de degradacion sobre tareas estandar.
- El recuento de 95.2B parametros no esta verificado por la plataforma; el tamano del repo (1.8 GB) es mucho menor que el archivo reportado (39 GiB), lo que sugiere que la plataforma no refleja el contenido completo de pesos. Conviene verificar el archivo descargado.
- 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad del checkpoint.
- Las evaluaciones reportadas son internas del autor, con conjuntos muestrales pequenos (n=10 a n=148), no benchmarks estandar, y pueden tener sesgo de seleccion pese a excluir los 290 prompts de construccion.
- No hay informacion sobre sesgos demograficos o de idioma; solo se declara soporte en 10 idiomas.
- No se dispone de datos de entrenamiento originales (tokens, composicion, RLHF/DPO) ni de rendimiento en tareas de codigo o matematicas con benchmarks publicos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/xd00x/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion base (referenciada): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Licencia: `LICENSE.md` en el repositorio (ruta relativa)
