# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r34

## Resumen

salad-chaski-frontier-9b-op1-r34 es un adaptador LoRA de la familia salad-chaski-frontier, publicada por SZLHOLDINGS dentro de su infraestructura interna de evaluación de modelos ("estate"). No se trata de un modelo base entrenado desde cero, sino de un adaptador de rango bajo (r34) construido sobre Qwen3.5-9B, según declara la model card. Su propósito es participar en un proceso interno de selección ("frontier rung") donde cada candidato se somete a una batería cerrada de evaluaciones y se compara contra el modelo en producción.

La model card es, en la práctica, una tarjeta de veredicto: documenta que el candidato r34 fue evaluado el 7 de diciembre de 2026 con el módulo eval_gate_v3 y obtuvo una puntuación global de 0,9322, por debajo del umbral, lo que resultó en un veredicto RED y en la retención del incumbente (salad-chaski-frontier-9b-op1-r20-shrink25). Es relevante como ejemplo de gobernanza de modelos con trazabilidad criptográfica (hashes SHA-256 de adaptadores, conjuntos de probes y módulos de scoring), más que como artefacto listo para uso general.

No se publican pesos, tokenizador ni configuración de inferencia en Hugging Face: la doctrina del autor ("zero-spend") mantiene los binarios en una máquina GPU privada y solo expone metadatos verificables. No hay información sobre arquitectura interna del adaptador, datos de entrenamiento, idiomas o cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r34) sobre modelo base Qwen3.5-9B (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | no disponible (el base se denomina "9B"; el adaptador LoRA no reporta recuento) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | no disponible (adaptador LoRA; pesos no alojados en Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA identificado como "r34" (run dir r34_20261207T125040Z), con SHA-256 del adaptador fed06dbc7d9523db986a28054fb6779467e6acdb2144acca7c3d1e6aa96449cd, montado sobre Qwen3.5-9B. La model card no especifica rango, alpha, módulos objetivo, número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. El identificador "op1" y el sufijo "r34" sugieren una convención interna de versionado de operaciones y de iteración del adaptador, pero su significado exacto no se documenta.

La innovación destacable no es arquitectónica sino de proceso: el autor aplica una doctrina de evaluación "fail-closed" con artefactos verificables. El gate eval_gate_v3 se ejecutó el 2026-12-07T12:53:47Z sobre un conjunto de probes con SHA-256 2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097 (n=46) y un módulo de scoring con SHA-256 67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4. El candidato no superó el umbral y fue rechazado en favor del incumbente r20-shrink25.

## Capacidades

- No se documentan capacidades funcionales propias del adaptador en la información disponible.
- El modelo base declarado es Qwen3.5-9B, por lo que las capacidades genéricas (generación de texto, razonamiento, código) dependerían del base, no verificadas aquí.
- La evaluación interna mide explícitamente comportamiento de abstención: heldout_abstention, authority_poison, factual_trap y unanswerable, lo que indica que el adaptador se orienta a respuestas seguras y rechazo de premisas falsas.
- Se evalúa también paired_discrimination (capacidad de discriminar entre pares de respuestas) y control_pass.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Auditoría de pipelines de evaluación de modelos: el repositorio sirve como referencia de cómo estructurar gates con hashes verificables de probes, módulos de scoring y adaptadores; útil para equipos que diseñan procesos de promoción de modelos con trazabilidad.
- Investigación sobre abstención y robustez ante premisas falsas: los sub-scores (authority_poison 0,75, factual_trap 1,0, unanswerable 0,875) ofrecen un punto de partida para estudiar cómo se comporta un ajuste LoRA frente a preguntas sin respuesta o con autoridad simulada.
- Reproducción de metodologías fail-closed: el esquema de veredicto RED con retención del incumbente es replicable en organizaciones que necesitan criterios objetivos de promoción.
- Formación en gobernanza de IA: la ficha de veredicto es un ejemplo didáctico de documentación de decisiones de despliegue con evidencia criptográfica.
- Integración en un registro interno de modelos: como entrada de catálogo que enlaza a receipts externos (dataset SZLHOLDINGS/wave-logs) sin alojar binarios.
- No es adecuado como modelo de producción para aplicaciones de usuario final: no hay pesos descargables, ni tokenizador, ni licencia clara para uso comercial.

## Benchmarks y rendimiento

Los únicos datos publicados son los del gate interno eval_gate_v3 (2026-12-07), no comparables con benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica (eval_gate_v3) | Resultado |
|---|---|
| Overall (locked gate) | 0,9322 |
| balanced_score candidato | 0,875 |
| heldout_abstention | 0,875 (authority_poison 0,75; factual_trap 1,0; unanswerable 0,875) |
| factual_trap_corrected | 1,0 |
| control_pass | 0,875 |
| paired_discrimination | 0,75 |
| train_seen_abstention | 0,8333 |

Nota: la model card presenta cifras ligeramente distintas entre el resumen del veredicto y la sección de sub-scores (por ejemplo, heldout_abstention 0,95 frente a 0,875; paired_discrimination 0,8 frente a 0,75); se reproducen ambas tal como aparecen. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; para el base Qwen3.5-9B, una estimación orientativa en FP16 sería de aproximadamente 18-20 GB, y en cuantización de 4 bits en torno a 5-6 GB, pero son cálculos genéricos no confirmados por el autor.
- GPU recomendadas: no especificadas; la card menciona únicamente una "estate GPU box" privada.
- Viabilidad en GPU de consumo: no confirmada; dependería del base y de la cuantización elegida.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no se mencionan).
- Latencia y throughput: no disponibles.
- Los pesos no se distribuyen: el adaptador reside en infraestructura privada con verificación por SHA-256.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas públicas. El único punto de comparación documentado es el incumbente interno:

| Modelo | Rol | Estado | Evidencia |
|---|---|---|---|
| salad-chaski-frontier-9b-op1-r34 | Candidato LoRA (r34) sobre Qwen3.5-9B | Rechazado (RED) | balanced_score 0,875; adapter sha256 fed06db... |
| salad-chaski-frontier-9b-op1-r20-shrink25 | Incumbente retenido | En producción interna | adapter sha256 ca858ea1... |

Para alternativas externas de la misma categoría (adaptadores LoRA sobre modelos de ~9B): no disponible.

## Limitaciones y advertencias

- El modelo fue rechazado por su propio gate de evaluación: no debe promoverse a producción según la doctrina del autor.
- Los pesos no están publicados; el repositorio solo contiene metadatos y una tarjeta de veredicto. No es usable directamente.
- La licencia "other" no incluye texto legal, por lo que se desconoce si se permite uso comercial o derivados.
- Idiomas, sesgos y tasas de alucinación no documentados.
- Las métricas publicadas son internas, con n=46 probes, y no son comparables con benchmarks públicos; el tamaño muestral limita la significación estadística.
- Existen inconsistencias numéricas entre secciones de la propia model card (ver sección de benchmarks), lo que reduce la fiabilidad de las cifras sin acceso a los receipts completos.
- El identificador y la fecha de creación (2026-12-09) y las referencias a Qwen3.5-9B deben tratarse con cautela: no se han podido verificar de forma independiente en la información proporcionada.
- No hay garantías de soporte, mantenimiento ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r34
- Dataset de receipts mencionado: SZLHOLDINGS/wave-logs (referenciado en la model card; no se proporciona URL directa)
- Repositorio de código, paper o demo: no disponible
