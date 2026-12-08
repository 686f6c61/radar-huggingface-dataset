# Sanicee/ATLAS-BC

## Resumen

ATLAS-BC (Adjoint Transport via Locally-Regularized Atlas for Streaming Backward-Compatible Image Retrieval) es una coleccion de 14 checkpoints pre-adaptados para recuperacion de imagenes compatible hacia atras en entornos de streaming. El autor, identificado como Sanicee (Sharizilla en GitHub), publica estos pesos junto a la base de codigo en abierto, y el trabajo esta enviado a IEEE Transactions on Image Processing en 2026.

El problema que resuelve es concreto: cuando un indice de recuperacion de imagenes se construye con un modelo congelado y posteriormente el modelo se adapta a nuevos dominios mediante test-time adaptation (TTA), las representaciones nuevas dejan de ser comparables con el indice antiguo. ATLAS-BC introduce un transporte adjunto que mapea las representaciones adaptadas al espacio del indice original sin reindexar, preservando la metrica de busqueda.

No es un modelo de lenguaje: es un conjunto de adaptadores (LoRA o ajustes de LayerNorm) sobre backbones de vision-lenguaje como CLIP ViT-B/16, CLIP ViT-L/14, SigLIP2-B/16 y DINOv2-B/14. Los checkpoints ocupan 1,3 GB en total y se exportan en formato safetensors con metadatos JSON asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA o ajuste de LayerNorm sobre backbones ViT (CLIP, SigLIP2, DINOv2) con modulo de transporte adjunto |
| Parametros totales | No disponible (depende del backbone; los checkpoints individuales pesan entre 55,2 MB y 124,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen fija segun backbone) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | No disponible (los backbones subyacentes CLIP y SigLIP2 son multilingues en texto, pero el uso principal es recuperacion visual) |
| Licencia | MIT |
| Formato de pesos | safetensors + metadatos JSON |

## Arquitectura y entrenamiento

Cada checkpoint combina un backbone visual congelado (CLIP ViT-B/16, CLIP ViT-L/14, SigLIP2-B/16 o DINOv2-B/14) con un adaptador ligero: LoRA en la mayoria de configuraciones, o ajuste de parametros de LayerNorm en los modos `tent` y `sar_sam`. Sobre esa base se anade un modulo ATLAS que implementa transporte adjunto entre el espacio adaptado y el espacio original del indice, mediante descomposicion polar y regularizacion local.

El entrenamiento se realiza en modo streaming TTA: el modelo se adapta a dominios objetivo sin etiquetas y sin reentrenar el backbone. Los checkpoints publicados se exportaron y verificaron con round-trip (`max_abs_diff < 1e-4`, coincidencia exacta de Recall@1 y mAP) en una unica RTX 3090 usando un preset unificado sin ajuste: `gamma = 0.65, kappa_max = 3.0, M = 8, tau = 12.0, lambda_g = 0.05, lambda_l = 0.35, beta = 0.95, K_NS = 20`. Los objetivos de entrenamiento documentados son `zeroshot_sar`, `pure_visual_proto`, `tent`, `sar_sam` y `crossmodal_tcr`.

## Capacidades

- Recuperacion de imagenes compatible hacia atras: permite consultar un indice congelado con embeddings generados por un modelo adaptado sin reindexar.
- Test-time adaptation en streaming: adaptacion continua a dominios nuevos sin etiquetas ni reentrenamiento del backbone.
- Transporte adjunto (`map_t_to_0_adjoint`): mapea representaciones adaptadas al espacio del indice original preservando la metrica.
- Pullback canonico (`map_t_to_0`): unifica multiples versiones de un flujo de datos contra un banco de texto congelado.
- Recuperacion multimodal imagen-texto e imagen-imagen (objetivos `crossmodal_tcr` en Flickr30k y MS-COCO 5k).
- Compatibilidad con cuatro familias de backbone: CLIP ViT-B/16, CLIP ViT-L/14, SigLIP2-B/16 y DINOv2-B/14.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representacion visual.

## Casos de uso

- Busqueda visual en produccion con indices historicos: una empresa que ya tiene un indice construido con CLIP ViT-B/16 puede desplegar los checkpoints ATLAS-BC para adaptarse a cambios de dominio (iluminacion, camaras, estilos) y seguir consultando el indice antiguo sin coste de reindexado.
- Vigilancia y monitorizacion de flujos de camaras: el modo streaming TTA permite adaptar el extractor a cada camara nueva y mapear las consultas al espacio del indice central mediante transporte adjunto.
- Comercio electronico: recuperacion de producto por imagen tolerante a cambios de catalogo y a variaciones de fotografia, manteniendo compatibilidad con el indice existente.
- Busqueda multimodal imagen-texto: los checkpoints `crossmodal_tcr` sobre Flickr30k y MS-COCO 5k permiten consultas texto-a-imagen e imagen-a-imagen con el banco de texto congelado.
- Investigacion en TTA: los 14 checkpoints sirven como referencia reproducible para comparar metodos de adaptacion (Tent, SAR, prototipos visuales) bajo un preset unificado.
- Reindexado incremental: el pullback canonico permite unificar versiones sucesivas de un flujo de datos sin reconstruir el indice completo, util en pipelines con ingestion continua.
- Recuperacion en dominios especializados: los checkpoints sobre CUB-200-C (aves), ROxford5k (edificios) y SOP (productos) cubren escenarios de grano fino donde el reindexado es caro.

## Benchmarks y rendimiento

Resultados publicados en la model card (Recall@1 / mAP) comparando el modo global `M=1` con ATLAS-BC verificado:

| Checkpoint | Benchmark | M=1 (R@1 / mAP) | ATLAS-BC (R@1 / mAP) |
|---|---|---|---|
| domainnet_clip_b16_lora | DomainNet | 73,61 / 67,80 | 74,38 / 69,42 |
| domainnet_siglip2_b16_lora | DomainNet | 82,53 / 72,52 | 83,86 / 78,01 |
| domainnet_dinov2_b14_lora | DomainNet | 68,98 / 56,02 | 69,75 / 57,43 |
| domainnet_clip_l14_lora | DomainNet | 83,03 / 75,68 | 82,81 / 77,06 |
| domainnet_clip_b16_tent_ln | DomainNet | 70,25 / 53,79 | 71,29 / 57,88 |
| domainnet_clip_b16_sar_ln | DomainNet | 69,92 / 57,22 | 71,13 / 61,08 |
| cub200c_clip_b16_lora | CUB-200-C | 59,08 / 34,25 | 59,42 / 36,04 |
| cub200c_siglip2_b16_lora | CUB-200-C | 63,39 / 38,37 | 63,84 / 39,97 |
| cub200c_clip_l14_lora | CUB-200-C | 71,49 / 48,89 | 73,47 / 52,13 |
| flickr30kc_clip_b16_lora | Flickr30k-C | I2T 81,10 / 63,85 | I2T 82,80 / 68,20 |
| mscoco5kc_clip_b16_lora | MS-COCO 5k-C | I2T 53,04 / 38,75 | I2T 55,42 / 41,38 |
| roxford5kc_clip_b16_lora | ROxford5k-C | 74,29 / 41,73 | 75,71 / 45,55 |
| roxford5kc_dinov2_b14_lora | ROxford5k-C | 92,86 / 67,59 | 92,86 / 67,63 |
| sopc_dinov2_b14_lora | SOP-C | 58,18 / 37,76 | 58,12 / 37,80 |

## Requisitos de hardware

- VRAM estimada: los checkpoints individuales pesan entre 55,2 MB y 124,9 MB, pero requieren cargar el backbone completo. Para CLIP ViT-B/16 en bfloat16 se estiman en torno a 1-2 GB; para CLIP ViT-L/14 y SigLIP2-B/16, en torno a 2-4 GB.
- GPU recomendadas: el autor verifico la exportacion en una RTX 3090. Cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia con los backbones base.
- Cabe en GPU de consumo: si, en RTX 3060, 4060, 4070, 4080, 4090 y equivalentes.
- Opciones de despliegue: el codigo oficial usa PyTorch y la funcion `load_atlas_from_hub` del paquete `core`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATLAS-BC | Adaptadores TTA + transporte adjunto | CLIP, SigLIP2, DINOv2 | No aplica | MIT | Hugging Face + GitHub |
| Tent (TTA clasico) | Adaptacion de LayerNorm | Cualquier backbone | No aplica | Codigo abierto | Repos academicos |
| SAR (Sharpness-Aware) | TTA con optimizacion robusta | Cualquier backbone | No aplica | Codigo abierto | Repos academicos |
| CLIP zero-shot | Recuperacion sin adaptacion | CLIP ViT | No aplica | MIT | Hugging Face |

Las alternativas academicas de TTA no ofrecen el mecanismo de transporte adjunto que preserva la compatibilidad con indices congelados, que es la aportacion central de ATLAS-BC. No se dispone de comparativas numericas directas con otros metodos de TTA en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- El paper esta enviado a IEEE TIP en 2026, pero no consta aceptado ni revisado por pares.
- Los checkpoints estan ligados al preset unificado documentado; cambiar los hiperparametros (`gamma`, `kappa_max`, `M`, `tau`, etc.) invalida la verificacion de round-trip.
- El modelo no genera texto ni razona: cualquier uso que requiera comprension semantica generativa queda fuera de su alcance.
- La adaptacion en streaming puede degradarse si la distribucion del dominio cambia de forma abrupta; no se documentan garantias de estabilidad.
- Riesgo de sesgo heredado de los backbones (CLIP, SigLIP2, DINOv2) y de los datasets de evaluacion (DomainNet, CUB, ROxford, SOP, Flickr30k, MS-COCO).
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los backbones subyacentes (CLIP y DINOv2 son MIT; SigLIP2 tiene licencia Apache 2.0).
- No se documentan idiomas soportados ni rendimiento fuera de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Sanicee/ATLAS-BC
- GitHub: https://github.com/Sharizilla/ATLAS-BC
- Paper (enviado a IEEE TIP): https://github.com/Sharizilla/ATLAS-BC (referencia de cita en la model card)
- Backbone CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Backbone CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Backbone SigLIP2-B/16: https://huggingface.co/google/siglip2-base-patch16-256
- Backbone DINOv2-B/14: https://huggingface.co/facebook/dinov2-base
