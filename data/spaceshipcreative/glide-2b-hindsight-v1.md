# SpaceshipCreative/GLiDE-2B-hindsight-v1

## Resumen

GLiDE-2B-hindsight-v1 es un ajuste fino mediante LoRA del modelo fastino/GLiDE-2B, desarrollado por SpaceshipCreative para la carga de trabajo System One (`/v1/systemone`) del sistema de memoria de agentes Hindsight. GLiDE-2B es un modelo de decisión de aproximadamente 1.880 millones de parámetros construido sobre una arquitectura híbrida Qwen3.5, con 24 capas que combinan atención completa no causal y Gated DeltaNet recurrente, y una cabeza de lectura (readout) de 255 vías congelada que permite seleccionar entre opciones de decisión en llamadas listwise de alto N.

El modelo resuelve problemas concretos de decisión en pipelines de memoria de agentes: sesgo de falso negativo en la decisión de refrescar páginas (`impact`), insuficiencia de evidencia en el modo Reflect de tres vías (`sufficient`), triaje de consolidación (`relation`/`touches`/cambios de hecho) y predicción de umbrales adaptativos de recuperación (`depth`). El ajuste preserva las capacidades generales del modelo base mediante repetición de anclaje con objetivos suaves (soft-target anchor replay), manteniendo la calibración con una deriva mínima.

Es relevante porque aborda un nicho poco cubierto: modelos pequeños y especializados para decisiones estructuradas dentro de sistemas de memoria de agentes, donde la latencia y el coste importan, y donde un modelo generalista de gran tamaño no es viable. La versión v1 se conserva por reproducibilidad, ya que el autor recomienda la v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 capas (6 de atención completa no causal + 18 de Gated DeltaNet lineal recurrente), con cabeza de lectura de 255 vías |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en bfloat16; el adaptador LoRA es de ~34 MB) |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | fastino-community (licencia "other") |
| Formato de pesos | safetensors (checkpoint fusionado bfloat16 + `readout.safetensors` + adaptador PEFT en `lora/`) |

## Arquitectura y entrenamiento

El modelo base GLiDE-2B emplea una arquitectura no estándar que combina atención completa bidireccional no causal en 6 capas (3, 7, 11, 15, 19, 23) con Gated DeltaNet recurrente en las 18 capas de atención lineal restantes. La cabeza de lectura de 255 vías permanece congelada en el token final `"("` con relleno a la izquierda, lo que preserva la invariancia de orden de opciones en llamadas listwise de ranking de alto N. El ajuste LoRA (r=16, lora_alpha=32, dropout=0.05, 16,8 M de parámetros entrenables, 0,89 % del total) apunta a las 12 proyecciones lineales sin fusionar del backbone híbrido: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` en las capas lineales; `q_proj`, `k_proj`, `v_proj` y `o_proj` en las de atención completa; y `gate_proj`, `up_proj` y `down_proj` en las 24 capas MLP.

El entrenamiento usó 14.525 ejemplos de entrenamiento y 2.035 de validación, sin datos privados ni filtración de benchmarks. Los datos públicos (10.590/1.310) provienen de HotpotQA, SQuAD 2.0, MultiNLI, ANLI, BoolQ, SciQ, AG News y OpenBookQA, anclados a las probabilidades suaves del GLiDE-2B base. Los escenarios sintéticos ficticios de Hindsight (3.935/725) cubren 540 paquetes multilingües en 8 idiomas con renombrados de servicios, alias posteriores, dependencias transitivas, omisiones duras de refresco y consolidaciones con fechas. La pérdida es compuesta: KL de destilación con objetivos suaves sobre repetición general, KL con suavizado ordinal más MSE de nivel esperado en tareas de puntuación (`sufficient`, `depth`), entropía cruzada con suavizado de etiquetas (0,02) y permutación de orden de opciones en tareas de elección, más un término auxiliar BCE de compuerta `0.25 × BCE(1 - P(no), y_keep)` en `impact`. Se entrenó en 2× RTX 3090 con DDP, bf16, lr=1e-4, decaimiento coseno, 2 épocas, mejor checkpoint en el paso 450/496.

## Capacidades

- Clasificación y decisión estructurada en 5 operaciones de Hindsight: `impact` (refresco de página), `sufficient` (suficiencia de evidencia en tres niveles: not/partly/fully), `relation`/`touches` (triaje de consolidación y cambios de hecho), `depth` (umbral adaptativo de recuperación) y `rank` (ranking listwise de opciones).
- Selección entre opciones en llamadas listwise de alto N gracias a la cabeza de lectura de 255 vías congelada e invariancia de orden de opciones.
- Razonamiento multi-hop sobre evidencia parcial (entrenado con HotpotQA y SQuAD 2.0).
- Detección de contradicciones y actualizaciones que reemplazan hechos previos (entrenado con MultiNLI y ANLI).
- Capacidades multilingües en 8 idiomas: inglés, chino, español, francés, alemán, portugués, japonés y coreano.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Integración con el stack Docker de Hindsight y compatibilidad con endpoints.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá de su rol como motor de decisión dentro de Hindsight.

## Casos de uso

- Memoria de agentes en producción: el modelo actúa como System One de Hindsight para decidir si una nueva memoria debe refrescar una página existente, resolviendo alias y renombrados de servicios que el modelo base omitía (82/82 llamadas omitidas en un caso de servicio renombrado).
- Triaje de consolidación de conocimiento: clasifica si una nueva entrada contradice, reemplaza o complementa un hecho previo, usando el entrenamiento en MultiNLI y ANLI para reducir contradicciones no detectadas en bases de conocimiento vivas.
- Recuperación adaptativa en RAG: predice el umbral exacto de relevancia (`depth`) sobre listas rankeadas, permitiendo cortar resultados de recuperación de forma dinámica en lugar de usar un top-k fijo.
- Verificación de suficiencia de evidencia: en pipelines de pregunta-respuesta multi-hop, decide si la evidencia recuperada es insuficiente, parcial o completa antes de generar una respuesta, reduciendo respuestas no fundamentadas.
- Ranking listwise de candidatos: selecciona entre hasta 255 opciones manteniendo invariancia al orden, útil en reranking de documentos o selección de herramientas en agentes.
- Despliegue en estaciones de trabajo con GPU de consumo: al ser un modelo de ~1,88 mil millones de parámetros en bfloat16, cabe en GPUs como RTX 3090 o RTX 4090, permitiendo ejecutar el motor de decisión en local junto a otros modelos del stack (Inkling-2-Mini, Harrier-0.6B, Jina Reranker v3.5).
- Escenarios multilingües de memoria de agentes: los 540 paquetes sintéticos en 8 idiomas permiten desplegar el modelo en equipos con documentación en español, francés, alemán, portugués, japonés, coreano o chino sin reentrenar.

## Benchmarks y rendimiento

La model card menciona la versión v2 con métricas (99,5 % en revisiones de Wikipedia, 99,5 % en nuevos hechos capturados, 98,9 % en refrescos omitidos, 96,2 % de media en Hindsight de 7 columnas y 91,8–92,8 de media global en 8 columnas con calibración T=0,95), pero no se proporcionan resultados numéricos completos para esta v1 en la información disponible. Se citan cifras del modelo base y del estado previo: GLiDE-2B base obtiene 60,65 en Decision Index 0.3 frente a 42,6 de hs-decide-1-flash; el base tenía `refresh_pages` al 75,0 %, precisión de evidencia parcial multi-hop en torno al 60 % medio (con techo de 67,8 % en el benchmark Reflect de SQuAD 2.0 y HotpotQA), triaje de consolidación en ~79–80 % y `depth` en 65,1 %.

| Metrica | GLiDE-2B base | GLiDE-2B-hindsight-v1 |
|---|---|---|
| Decision Index 0.3 | 60,65 | No disponible |
| Refresh pages | 75,0 % | No disponible |
| Evidencia parcial multi-hop (Reflect) | ~60 % medio (techo 67,8 %) | No disponible |
| Triaje de consolidación | ~79–80 % | No disponible |
| Depth (umbral de recuperación) | 65,1 % | No disponible |

No se han publicado resultados de benchmarks completos de esta v1 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4 GB para los pesos (~1,88 mil millones de parámetros × 2 bytes), más overhead de activaciones y del adaptador LoRA (~34 MB).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, RTX PRO 6000 Blackwell (la usada por el autor), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y tarjetas con al menos 8 GB de VRAM en bfloat16; en cuantizaciones de menor precisión cabría en GPUs con 6 GB o menos, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `Glide.from_pretrained(...)` con transformers, stack Docker de Hindsight (recetas y Dockerfiles en github.com/SpaceshipCreative/hindsight-models), endpoints compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en 2× RTX 3090 con DDP, lo que da una idea del orden de magnitud del coste de ajuste, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-2B-hindsight-v1 | ~1,88 B | No disponible | Decisión estructurada para memoria de agentes (fine-tune LoRA) | fastino-community | Hugging Face |
| fastino/GLiDE-2B (base) | ~1,88 B | No disponible | Decisión generalista | fastino-community | Hugging Face |
| hs-decide-1-flash | No disponible | No disponible | Decisión para Hindsight | No disponible | Referenciado en benchmarks de Hindsight |
| GLiDE-2B-hindsight-v2 | ~1,88 B | No disponible | Versión mejorada del mismo fine-tune | fastino-community | Hugging Face |

El modelo base GLiDE-2B obtiene 60,65 en Decision Index 0.3 frente a 42,6 de hs-decide-1-flash, lo que sitúa a la familia GLiDE por delante en decisiones generales dentro de este ecosistema. La v2 reporta mejoras sustanciales sobre la v1 en las métricas de Hindsight, por lo que la v1 queda como referencia de reproducibilidad.

## Limitaciones y advertencias

- Es un modelo especializado en decisiones estructuradas de Hindsight; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación en tareas generativas: aunque el pipeline declarado es `image-text-to-text`, el entrenamiento se centra en clasificación y ranking, no en generación libre de texto.
- Sesgos conocidos: el modelo base mostraba un sesgo de falso negativo hacia `"no"` en la decisión `impact` (omitía refrescos en renombrados y dependencias); la v1 lo mitiga con un término auxiliar de compuerta, pero no se documenta su eliminación completa.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide garantizar el comportamiento en secuencias largas.
- Restricciones de licencia: licencia `fastino-community` (categoría "other"); es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que no se detallan los términos.
- Dependencia del ecosistema Hindsight: el modelo está diseñado para el stack Docker de Hindsight y su carga `/v1/systemone`; su uso fuera de ese stack requiere adaptación.
- Repositorio con muy poca tracción (6 descargas, 0 likes en el momento de la consulta) y versión v1 ya reemplazada por v2; para producción se recomienda evaluar la v2.
- Entrenado con datos sintéticos ficticios para los escenarios de Hindsight; la transferencia a dominios reales no está validada más allá de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Versión v2 recomendada: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Repositorio de recetas, Dockerfiles, benchmarks y código de entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Modelo de embeddings complementario: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Repositorio de Hindsight: https://github.com/hindsightai/hindsight
- Benchmarks de Hindsight: https://benchmarks.hindsight.ai/models
- Licencia: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1/blob/main/LICENSE
- Paper referenciado (arXiv:2611.26509): https://arxiv.org/abs/2611.26509
