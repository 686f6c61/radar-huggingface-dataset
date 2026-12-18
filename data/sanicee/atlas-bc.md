# Sanicee/ATLAS-BC

## Resumen

ATLAS-BC (Adjoint Transport via Locally Regularized Atlas for Streaming Backward-Compatible Image Retrieval) es un conjunto de 14 checkpoints preadaptados para recuperacion de imagenes con adaptacion en tiempo de prueba (test-time adaptation, TTA) en flujo continuo y compatibilidad hacia atras. Lo desarrolla Hao Chen (usuario Sanicee) y se publica bajo licencia MIT junto al repositorio github.com/Sharizilla/ATLAS-BC y un preprint depositado en Zenodo.

El problema que resuelve es concreto: cuando un modelo de recuperacion de imagenes (CLIP, SigLIP2, DINOv2) se adapta a una distribucion nueva, los embeddings cambian y el indice vectorial antiguo deja de ser valido. ATLAS-BC aplica transporte adjunto y descomposicion polar sobre un atlas regularizado localmente para reutilizar indices congelados sin reindexar, manteniendo el Recall@1 y el mAP.

Los checkpoints cubren backbones CLIP-B/16, CLIP-L/14, SigLIP2-B y DINOv2-B/14 sobre benchmarks como DomainNet, CUB-200-C, Flickr30K-C, MSCOCO-5K-C, ROxford5k-C y SOP-C. El repo ocupa 3.7 GB y los pesos se distribuyen en safetensors con metadatos JSON; los adaptadores LoRA pesan entre 55 y 125 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y LayerNorm (Tent/SAR) sobre backbones congelados CLIP-B/16, CLIP-L/14, SigLIP2-B y DINOv2-B/14 |
| Parametros totales | No disponible (depende del backbone; los adaptadores exportados pesan 55,2-124,9 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de vision para recuperacion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo multimodal imagen-texto; idiomas no declarados) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos JSON asociados) |

## Arquitectura y entrenamiento

ATLAS-BC no entrena un backbone nuevo: parte de modelos visuales y vision-lenguaje congelados (CLIP-B/16, CLIP-L/14, SigLIP2-B, DINOv2-B/14) y exporta adaptadores ligeros de dos tipos, LoRA y LayerNorm, entrenados con estrategias TTA en streaming (SAR, Tent, Proto, TCR). El mecanismo central es un atlas regularizado localmente que define una transformacion entre el espacio de embeddings del modelo adaptado y el espacio original congelado, aplicada mediante transporte adjunto (`map_t_to_0_adjoint`) y pullback canonico (`map_t_to_0`).

Los 14 checkpoints se exportaron con un preset fijo de hiperparametros (`γ = 0.65`, `κ_max = 3.0`, `M = 8`, `τ = 12.0`, `λ_g = 0.05`, `λ_l = 0.35`, `β = 0.95`, `K_NS = 20`, `γ_pb = 1.0`, `κ_pb = 6.0`, `ρ_rel = 2e-3`) y se verificaron con round-trip (`roundtrip_max_diff = 0.00e+00`, 56/56 sumas SHA256 correctas) en una RTX 3090. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Recuperacion de imagenes texto-imagen y imagen-imagen con indices vectoriales congelados.
- Adaptacion en tiempo de prueba en streaming (SAR, Tent, Proto, TCR) sobre distribuciones cambiantes.
- Compatibilidad hacia atras: transporte de consultas nuevas al espacio del indice antiguo sin reindexar.
- Pullback canonico para unificar multiples versiones del flujo o bancos de texto congelados.
- Integracion con backbones CLIP, SigLIP2 y DINOv2 sin reentrenar el backbone.
- Validacion con FAISS ANN (HNSW32, IVF1024-Flat, IVF1024-PQ64) sobre bases de 1M de distractores.
- No soporta generacion de texto, tool calling, agentes, vision generativa ni audio.

## Casos de uso

- Busqueda visual en produccion con indice historico: al desplegar un backbone adaptado a un dominio nuevo, `map_t_to_0_adjoint` permite seguir consultando el indice FAISS congelado sin reindexar millones de vectores.
- Recomendacion de producto en e-commerce con deriva de dominio: los checkpoints DomainNet CLIP-B/16 y SigLIP2-B/16 mantienen R@1 de 74,38% y 84,79% respectivamente bajo cambio de dominio, utiles cuando el catalogo cambia de estilo fotografico.
- Recuperacion fine-grained en catalogos biologicos o de moda: los checkpoints CUB-200-C (CLIP-L/14 con 74,51% R@1) sirven para busqueda de aves o categorias visualmente similares con clases poco frecuentes.
- Recuperacion texto-imagen en buscadores multimedia: los checkpoints Flickr30K-C y MSCOCO-5K-C con LoRA (TCR) alcanzan I2T 82,80/68,20 y 55,42/41,38, adecuados para consultas en lenguaje natural sobre bancos de imagenes.
- Deduplicacion y near-duplicate detection en flujos de ingesta: el transporte adjunto permite comparar embeddings nuevos contra un indice legacy sin recalcular toda la base.
- Sistemas de vigilancia o analisis satelital con cambios estacionales: la adaptacion streaming TTA mantiene el recall cuando la distribucion de imagenes evoluciona con el tiempo.
- Benchmarking academico de TTA en recuperacion: los 14 checkpoints y las semillas multiples (42/123/2026/7/99) permiten reproducir comparativas frente a metodos globales.

## Benchmarks y rendimiento

Resultados publicados en la model card (R@1 / mAP en %):

| Checkpoint | Backbone | Modo | R@1 / mAP | Tamano |
|---|---|---|---|---|
| domainnet_clip_b16_lora | CLIP-B/16 | LoRA (SAR) | 74,38 / 69,42 | 55,9 MB |
| domainnet_siglip2_b16_lora | SigLIP2-B | LoRA (SAR) | 84,79 / 78,21 | 124,6 MB |
| domainnet_dinov2_b14_lora | DINOv2-B/14 | LoRA (Proto) | 69,75 / 57,43 | 124,6 MB |
| domainnet_clip_l14_lora | CLIP-L/14 | LoRA (SAR) | 82,92 / 77,10 | 124,9 MB |
| domainnet_clip_b16_tent_ln | CLIP-B/16 | LN (Tent) | 71,29 / 57,88 | 55,2 MB |
| domainnet_clip_b16_sar_ln | CLIP-B/16 | LN (SAR) | 71,13 / 61,08 | 55,2 MB |
| cub200c_clip_b16_lora | CLIP-B/16 | LoRA (SAR) | 64,74 / 39,90 | 55,9 MB |
| cub200c_siglip2_b16_lora | SigLIP2-B | LoRA (SAR) | 67,31 / 44,71 | 124,6 MB |
| cub200c_clip_l14_lora | CLIP-L/14 | LoRA (SAR) | 74,51 / 54,03 | 124,9 MB |
| flickr30kc_clip_b16_lora | CLIP-B/16 | LoRA (TCR) | I2T 82,80 / 68,20 | 55,9 MB |
| mscoco5kc_clip_b16_lora | CLIP-B/16 | LoRA (TCR) | I2T 55,42 / 41,38 | 55,9 MB |
| roxford5kc_clip_b16_lora | CLIP-B/16 | LoRA (Proto) | 75,71 / 45,55 | 55,9 MB |
| roxford5kc_dinov2_b14_lora | DINOv2-B/14 | LoRA (Proto) | 92,86 / 67,61 | 124,6 MB |
| sopc_dinov2_b14_lora | DINOv2-B/14 | LoRA (Proto) | 58,15 / 37,80 | 124,6 MB |

Validacion adicional:

- Estabilidad 5 semillas (mAP %): DomainNet CLIP-B/16 secuencial 69,18 ± 0,32 frente a 67,64 ± 0,31 del baseline global; CUB-200-C CLIP-B/16 secuencial 39,70 ± 0,21 frente a 37,01 ± 0,19.
- FAISS ANN sobre 1M distractores: HNSW32 conserva 93,75% del Top-10 exacto (62,95% mAP@100 frente a 61,14% global, 14.733 QPS); IVF1024-PQ64 obtiene 52,36% frente a 51,07% con 1.273 QPS.
- Diagnostico de sobre-agrupamiento en SOP-C CLIP-B/16: el pullback canonico actua como fallback analitico (25,04 / 17,63).

## Requisitos de hardware

- Los checkpoints se validaron en una unica RTX 3090 (24 GB) con BF16; el backbone congelado (CLIP-B/16, CLIP-L/14, SigLIP2-B o DINOv2-B/14) domina el consumo de VRAM.
- Los adaptadores LoRA/Norm ocupan 55-125 MB por checkpoint, por lo que el coste marginal de cada uno es minimo.
- Cabe en GPUs de consumo como RTX 3090, RTX 4080/4090 y similares con al menos 8-12 GB de VRAM para CLIP-B/16 o DINOv2-B/14 en BF16; CLIP-L/14 requiere algo mas de margen.
- Despliegue: la model card solo muestra uso en PyTorch con `load_atlas_from_hub` y `extract_image_emb`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de recuperacion).
- Throughput ANN reportado con FAISS: 14.733 QPS en HNSW32 y 1.273 QPS en IVF1024-PQ64. No se publican latencias de inferencia del backbone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATLAS-BC (adaptadores sobre CLIP/SigLIP2/DINOv2) | Adaptadores 55-125 MB + backbone congelado | No aplica | R@1 58-93% segun benchmark | MIT | Hugging Face Sanicee/ATLAS-BC |
| CLIP-B/16 sin adaptar | ~150 M | No aplica | Referencia del propio paper (baseline global) | MIT | OpenAI / Hugging Face |
| SigLIP2-B sin adaptar | ~400 M | No aplica | Referencia del propio paper | Apache 2.0 | Google / Hugging Face |
| DINOv2-B/14 sin adaptar | ~86 M | No aplica | Referencia del propio paper | Apache 2.0 | Meta / Hugging Face |

No se dispone de comparativas frente a otros metodos TTA de recuperacion de imagenes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de recuperacion de imagenes; no genera texto ni soporta tareas de lenguaje.
- Bajo sobre-agrupamiento no supervisado destructivo (SOP-C CLIP-B/16 con 128 clusters sobre 11,3k clases) la adaptacion se vuelve no constructiva y el pullback canonico solo actua como diagnostico; los backbones de 768 dimensiones (DINOv2-B/14, SigLIP2-B, CLIP-L/14) se comportan mejor en ese escenario.
- El checkpoint `domainnet_clip_b16_lora` se exporto con `lr=3e-4` (trayectoria de deriva fuerte) y no coincide exactamente con la Tabla I del manuscrito (`lr=5e-5`); las diferencias con la Tabla I son de 0,00-0,02 pp en mAP por acumulacion BF16 y orden RNG.
- No se documentan sesgos conocidos ni riesgos de alucinacion (no aplica a un modelo discriminativo), pero los backbones subyacentes heredan los sesgos de sus datasets de preentrenamiento.
- La licencia MIT cubre los checkpoints, pero el uso comercial de CLIP, SigLIP2 y DINOv2 esta sujeto a las licencias de cada backbone (MIT, Apache 2.0 y Apache 2.0 respectivamente).
- Repositorio con 0 descargas y creado en diciembre de 2026: no hay evidencia de uso en produccion ni soporte de la comunidad.
- La informacion sobre idiomas, cuantizacion y parametros totales no esta disponible; la API de Hugging Face no asigna pipeline al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Sanicee/ATLAS-BC
- Repositorio GitHub: https://github.com/Sharizilla/ATLAS-BC
- DOI del codigo (Zenodo): https://doi.org/10.5281/zenodo.25118030
- DOI del preprint (Zenodo): https://doi.org/10.5281/zenodo.25123134
