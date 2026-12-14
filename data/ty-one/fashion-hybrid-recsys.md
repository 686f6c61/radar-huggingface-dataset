# Ty-one/fashion-hybrid-recsys

## Resumen

Fashion Hybrid Recommendation System es un sistema de recomendación híbrido en tres etapas desarrollado por Ty-one (repositorio `hoangtrieusp/fashion-hybrid-recsys`) para comercio electrónico de moda omnicanal. No es un modelo de lenguaje: es un pipeline de recuperación, ranking y reordenación que combina seis backbones de retrieval (autoencoders lineales, EASE, RP3beta, Markov temporal y regresión kernel multimodal) con un ranker LightGBM y una capa de reordenación MMR con guardarraíles de stock.

El sistema sirve cuatro superficies de merchandising coherentes (feed personalizado, similares en PDP, cross-sell de carrito y trending para usuarios fríos) sobre un catálogo de 300 SPU, con causalidad estricta punto en el tiempo y latencia p99 inferior a 7,1 ms en CPU. Su propuesta diferencial es el tratamiento explícito del arranque en frío multimodal mediante embeddings visuales de 768 dimensiones y un calibrador de puntuaciones específico para ítems no vistos.

La relevancia actual reside en que demuestra que un stack clásico de recuperación y ranking, sin GPU en inferencia y con un bundle de 6,55 MB, puede superar a un ancla de popularidad con significación estadística en un test bloqueado, manteniendo un coste de servicio de nivel gratuito. La información disponible es la model card pública; no hay pipeline declarado en Hugging Face ni resultados de benchmarks de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrido de 3 etapas: 6 backbones de retrieval (TD_EDLAE, Directed_Temporal_EASE, Hierarchical_MultiChannel_EASE, RP3beta, HOTD_Markov, Visual_KRR_CSLS) + ranker LightGBM `rank_xendcg` + reordenación MMR con guardarraíles |
| Parámetros totales | no disponible (el artefacto es un bundle de 6,55 MB / 6.863.720 B en 14 ficheros verificados con SHA-256) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (sistema de recomendación, no modelo de secuencia) |
| Tipos de cuantización | no aplica; artefactos LightGBM y matrices del bundle de producción |
| Idiomas soportados | no disponible (la model card no declara idiomas; el catálogo y los canales son WEB, SHOPEE, POS y TIKTOK) |
| Licencia | MIT |
| Formato de pesos | bundle propietario en `artifacts/production_bundle/` (14 ficheros con verificación SHA-256); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La etapa 1 ejecuta seis backbones ortogonales de recuperación sobre un catálogo de 300 SPU: TD_EDLAE (autoencoder lineal con decaimiento temporal, `half_life_days=45.0`, `lambda_reg=50.0`, `dropout_p=0.1`, `repeat_boost=0.6`), Directed_Temporal_EASE (autoencoder temporal asimétrico con máscara de descubrimiento, `lambda_reg=50.0`, `hist_half_life=45.0`), Hierarchical_MultiChannel_EASE (contracción jerárquica por canal, `tau_shrink=0.5`), RP3beta (difusión en grafo bipartito con amortiguación de popularidad, `alpha_norm=0.6`, `beta_pop=0.35`, `topk=30`), HOTD_Markov (Markov de orden superior con decaimiento temporal y co-ocurrencia de cesta) y Visual_KRR_CSLS (regresión kernel ridge multimodal con All-but-the-Top, PCA y CSLS sobre embeddings visuales L2-normalizados de 768 dimensiones). Se añade un ancla `M0_Anchor` de popularidad con decaimiento temporal y recompra.

La etapa 2 construye 35 features float32 punto en el tiempo: 14 de puntuaciones y consenso de los backbones, 6 de recencia y recompra usuario-ítem, 6 de velocidad de ítem y momento por canal, 5 de afinidad visual y de catálogo (precio, categoría) y 4 de devoluciones, reseñas y contexto de canal causales. Sobre ellas se entrena `LGBM_DiscoveryWeighted` con objetivo `rank_xendcg`, `label_gain = [0, 1, 2]` y `best_iteration = 73`, usando ventanas expansivas internas W1–W3 y selección en W4. Un `ColdAwareScoreCalibrator` (`cold_gate.json`) eleva los SPU estrictamente no vistos vía `s1_visual_krr` sin alterar el orden relativo de ítems cálidos (0,0 de distorsión declarada). La etapa 3 aplica `MMRReranker` (lambda = 0,95, top_m = 40) sobre similitud visual, degradación en tres niveles por stock (`StockGuardrail`, `never_empty_k10 = True`), amortiguación monótona del Size Availability Ratio (`BrokenSizeSARGuardrail`) y un hook de velocidad de demanda en vivo (`Model2LiveVelocityHook`) activo solo con `serving_date >= 2026-12-12`.

El entrenamiento usa 51.497 pedidos omnicanal (train 36.840, val 8.603, test 6.054) con ranking exacto sobre las 300 SPU y desempate determinista `blake2b` (semilla 42). La causalidad se declara estricta con `day_strict_t_minus_1` en zona `Asia/Ho_Chi_Minh` (+07:00), cero uso de `user_events` y cero fugas causales verificadas. No se documentan fases de RLHF ni DPO, por tratarse de un sistema de ranking supervisado.

## Capacidades

- Recuperación y ranking personalizado de moda sobre catálogo de 300 SPU con cuatro superficies de servicio diferenciadas.
- Feed personalizado de inicio (S1) con enrutado automático de usuario frío hacia S4.
- Similares en ficha de producto (S2) con pureza de categoría declarada de 1,0000 y exclusión del ancla.
- Cross-sell de carrito (S3) con tasa de categoría cruzada de 1,0000 y exclusión de anclas de carrito.
- Trending sensible a canal para usuarios fríos (S4) con `never_empty_k10 = True`.
- Arranque en frío multimodal mediante embeddings visuales de 768 dimensiones y calibración específica (`StrictCold7`).
- Filtrado de agotados con degradación en tres niveles y amortiguación de tallas incompletas.
- Ajuste de diversidad vía MMR sobre similitud visual (mejora de `ILD@10`).
- Refuerzo de velocidad de demanda en vivo limitado a fechas de servicio posteriores al 2026-12-12.
- No se declaran capacidades de generación de texto, tool calling, agentes ni multilingüismo conversacional.

## Casos de uso

- Feed de inicio personalizado en tienda online: S1 combina señales colaborativas y de recompra con latencia p99 de 5,78 ms en CPU, adecuado para renderizar la home en cada petición sin caché obligatoria.
- Recomendación de sustitutos en ficha de producto: S2 garantiza pureza de categoría de 1,0000 y excluye el propio ancla, lo que evita recomendaciones triviales en páginas de detalle.
- Cross-sell en carrito: S3 fuerza categoría cruzada (tasa de 1,0000) y excluye los ítems ya presentes, útil para módulos de estilismo complementario antes del pago.
- Arranque en frío de catálogo: los embeddings visuales de 768 dimensiones y el calibrador `ColdAwareScoreCalibrator` permiten recomendar SPU recién introducidos sin historial interactivo, con `StrictCold7 NDCG@10 = 0,43447`.
- Fallback para usuarios sin historial: S4 sirve trending por canal con garantía de no devolver listas vacías, apropiado para tráfico anónimo o primeras visitas.
- Servicio en infraestructura de coste cero: el bundle de 6,55 MB y un RSS de 201,34 MB (pico 212,57 MB) permiten desplegar en una instancia CPU de nivel gratuito con SLA declarado de menos de 15 MB de artefacto y menos de 512 MB de memoria.
- Gestión de roturas de stock: `StockGuardrail` y `BrokenSizeSARGuardrail` filtran agotados y penalizan tallas incompletas, reduciendo la exposición de SKU no vendibles en escaparates de moda con alta rotación.
- Analítica de merchandising omnicanal: la integración de canales WEB, SHOPEE, POS y TIKTOK en un único ranking permite comparar el comportamiento de las cuatro superficies con la misma base causal.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test bloqueado (6.054 pedidos), con ranking exacto sobre 300 SPU:

| Métrica | Resultado | Delta frente a M0_Anchor | Significación |
|---|---|---|---|
| NDCG@10 (test) | 0,24714 | +0,03601 | p < 0,0005 |
| Discovery NDCG@10 | 0,14043 | +0,04503 | p < 0,0005 |
| StrictCold7 NDCG@10 | 0,43447 | +0,24228 | p < 0,0005 |
| Purity@10 (S2) | 1,0000 | no disponible | no disponible |
| CrossCat_Rate@10 (S3) | 1,0000 | no disponible | no disponible |
| never_empty_k10 (S4) | True | no disponible | no disponible |

Latencia p99 en CPU por superficie: S1 5,78 ms, S2 1,77 ms, S3 7,05 ms, S4 0,83 ms; máximo global 7,1 ms frente a SLA de 15 ms. Memoria: 201,34 MB de RSS actual y 212,57 MB de pico frente a SLA de 512 MB. No se han publicado resultados de benchmarks comparativos con otros sistemas de recomendación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el sistema se sirve íntegramente en CPU, sin GPU en producción.
- GPU recomendadas: ninguna necesaria; no se documenta uso de GPU ni en entrenamiento ni en servicio en la información disponible.
- Cabe en GPU de consumo: no aplica; el requisito es memoria de sistema, con pico de 212,57 MB de RSS.
- Opciones de despliegue: bundle de producción propio con endpoints HTTP `POST /recommend/s1-home`, `/s2-similar`, `/s3-cross-sell` y `/s4-trending`; la librería declarada es LightGBM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: p99 de 5,78 ms (S1), 1,77 ms (S2), 7,05 ms (S3) y 0,83 ms (S4) en CPU; no se declara throughput (peticiones por segundo) en la información disponible.
- Almacenamiento: 6,55 MB de artefacto, con SLA de menos de 15 MB.

## Comparativa con modelos similares

| Sistema | Tipo | Catálogo | Contexto | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fashion Hybrid RecSys (Ty-one) | Híbrido retrieval + LightGBM + MMR | 300 SPU | no aplica | NDCG@10 test 0,24714 | MIT | Hugging Face, bundle 6,55 MB |
| M0_Anchor (incluido en el bundle) | Popularidad temporal + recompra | 300 SPU | no aplica | NDCG@10 test 0,21113 (implícito por delta) | MIT (mismo bundle) | Incluido en el bundle |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros sistemas de recomendación de moda comparables en la información proporcionada; la única referencia cuantitativa es el ancla interna M0_Anchor.

## Limitaciones y advertencias

- Catálogo reducido: el sistema está diseñado y evaluado sobre 300 SPU; no se documenta su comportamiento con catálogos de decenas de miles de referencias.
- Dominio específico: las features, guardarraíles y superficies están pensados para moda omnicanal; su transferencia a otros verticales no está validada.
- Dependencia de embeddings visuales de 768 dimensiones: la calidad del arranque en frío depende del extractor visual, que no se detalla en la model card.
- Causalidad estricta acoplada a configuración temporal: el pipeline asume `day_strict_t_minus_1` en zona `Asia/Ho_Chi_Minh`; cambiar la zona horaria o la política de corte puede invalidar las garantías declaradas.
- Hook de demanda en vivo limitado por fecha: `Model2LiveVelocityHook` solo se activa con `serving_date >= 2026-12-12`; antes de esa fecha el comportamiento en producción difiere del evaluado.
- Riesgo de bucle de popularidad: pese a la amortiguación (`beta_pop=0.35`) y a MMR, un catálogo pequeño con señales de popularidad dominantes puede concentrar la exposición en pocos SPU.
- Sin datos de sesgo demográfico ni de equidad: no se documentan análisis de sesgo por género, talla o precio en la información disponible.
- Licencia MIT: permite uso comercial y modificación con atribución y conservación del aviso de copyright; no se declaran restricciones adicionales.
- Ausencia de benchmarks de terceros: los resultados proceden únicamente de la model card del autor y no han sido replicados de forma independiente en la información disponible.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ty-one/fashion-hybrid-recsys
- Repositorio GitHub: https://github.com/hoangtrieusp/fashion-hybrid-recsys
- Release v1.0.0: https://github.com/hoangtrieusp/fashion-hybrid-recsys/releases/tag/v1.0.0
- Licencia MIT del repositorio: https://github.com/hoangtrieusp/fashion-hybrid-recsys/blob/main/LICENSE
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
