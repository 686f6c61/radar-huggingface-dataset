# zenvex-hf/rank1-rome-model-surgery

## Resumen

`rank1-rome-model-surgery` es un artefacto de investigacion publicado por el usuario zenvex-hf en Hugging Face que implementa una tecnica de edicion de pesos sobre las capas `down_proj` de un transformer. No es un modelo de lenguaje entrenado de forma convencional, sino un checkpoint pequeno (117.440.512 parametros, aproximadamente 0,2 GB en safetensors) que empaqueta una arquitectura personalizada (`SurgicallyPatchedLLM`) junto con un motor de "cirugia" de pesos basado en ROME (Rank-One Model Editing). El objetivo declarado es modificar asociaciones clave-valor en las representaciones internas sin reentrenamiento, sin retropropagacion y sin estados de optimizador.

La propuesta tecnica se articula en dos pasos por pasada quirurgica: una sanitizacion espectral que sustituye entradas `NaN`/`Inf` y limita valores singulares dominantes mediante SVD truncada, y una edicion Rank-1 en forma cerrada que aplica un producto externo sobre `down_proj` para que una activacion clave se proyecte hacia una representacion de salida deseada. El autor indica que el diseno esta pensado para presupuestos de memoria muy ajustados, citando una GPU de 8 GB de VRAM (RTX 2060) con pesos en `float16` y acumulacion en `float32`.

Su relevancia actual es acotada pero concreta: se enmarca en la linea de trabajo de edicion de modelos (model editing) orientada a corregir hechos o comportamientos sin reentrenar, y aporta un componente poco habitual como es la reparacion de matrices de pesos corruptas. No obstante, el repositorio no incluye model card con datos de entrenamiento, idiomas ni evaluacion de capacidades generativas, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con parcheo quirurgico (`SurgicallyPatchedLLM`, `MLPBlock` personalizado); edicion Rank-1 sobre capas `down_proj` |
| Parametros totales | 117.440.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor menciona pesos en `float16` con acumulacion en `float32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con `config.json` y `auto_map` para codigo remoto |

## Arquitectura y entrenamiento

La arquitectura es un transformer con una implementacion propia (`SurgicallyPatchedConfig`, `MLPBlock`, `SurgicallyPatchedLLM` heredando de `PreTrainedModel`) que incorpora `post_init()` y un registro `surgical_audit_log` en la configuracion. El mecanismo central no es el entrenamiento sino la edicion post-hoc: `repair_corrupted_matrix` aplica `torch.nan_to_num` y recorta valores singulares dominantes por encima de `max_singular_ratio` mediante SVD truncada, mientras que `apply_rank1_edit` calcula un producto externo (ΔW = u·vᵀ) sobre `down_proj` para forzar que una activacion clave genere una representacion de salida objetivo. No se documenta ningun proceso de preentrenamiento, ajuste fino, RLHF ni DPO, ni se especifica el numero de tokens, la composicion del dataset ni el modelo base sobre el que se aplico la cirugia.

La innovacion tecnica destacable es la combinacion de reparacion espectral de matrices corruptas con edicion Rank-1 en forma cerrada, ejecutable en un presupuesto de 8 GB de VRAM. El repositorio incluye utilidades de verificacion: `test_surgery.py` comprueba pesos finitos, error objetivo y alineacion coseno, localidad del control y paridad tras recarga; `smoketest.sh` valida la recarga en frio y el forward pass contra el paquete exportado.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation` y el forward pass devuelve logits, pero no hay evidencia publicada de calidad generativa.
- Edicion de asociaciones clave-valor en capas MLP `down_proj` sin retropropagacion.
- Reparacion de matrices de pesos con entradas `NaN`/`Inf` y valores singulares dominantes anómalos.
- Auditoria de cada pasada quirurgica mediante `config.surgical_audit_log`.
- Exportacion de pesos y `config.json` con `auto_map` para recarga autonoma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Correccion de hechos en modelos desplegados: aplicar una edicion Rank-1 sobre `down_proj` para redirigir una activacion clave hacia una salida factual corregida, sin reentrenar ni recolectar un dataset incremental.
- Reparacion de checkpoints corruptos: usar `repair_corrupted_matrix` para sanear pesos con `NaN`/`Inf` y limitar valores singulares desproporcionados antes de reanudar la inferencia o el ajuste fino.
- Investigacion en edicion de modelos: servir como banco de pruebas reproducible para comparar ROME y tecnicas afines con auditoria por pasada y verificacion de localidad.
- Entornos con VRAM limitada: ejecutar la cirugia en una GPU de 8 GB (RTX 2060) gracias al diseno en `float16` con acumulacion `float32`, lo que permite experimentar sin infraestructura dedicada.
- Validacion en CI de pipelines de edicion: integrar `test_surgery.py` y `smoketest.sh` como pruebas de regresion que verifiquen pesos finitos, alineacion coseno y paridad tras recarga.
- Prototipado de sanitizacion espectral: emplear el recorte por `max_singular_ratio` como etapa previa en flujos de cuantizacion o fusion de pesos donde aparecen matrices mal condicionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor cita un objetivo de 8 GB de VRAM para la pasada quirurgica; el checkpoint ocupa aproximadamente 0,2 GB en safetensors, por lo que la inferencia en `float16` requiere un margen adicional para activaciones y contexto.
- GPU recomendadas: NVIDIA RTX 2060 (8 GB) como minimo declarado; GPUs con mayor VRAM (RTX 3090, RTX 4090, A100, H100) no aportan ventaja especifica documentada.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 2060 de 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el script `run_surgery_and_export.py` registra tiempos y pico de VRAM por pasada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenvex-hf/rank1-rome-model-surgery | 117.440.512 | no disponible | Edicion Rank-1 (ROME) + sanitizacion espectral sobre `down_proj` | Apache 2.0 | Hugging Face |
| Modelos base tipo GPT-2 small | ~124 M | 1.024 tokens | Transformer decoder preentrenado | MIT / Apache 2.0 segun variante | Amplia |
| Herramientas de model editing (p. ej. implementaciones de ROME/MEMIT) | depende del modelo base | depende del modelo base | Edicion de hechos post-entrenamiento | variable | Repositorios de investigacion |

La comparacion directa con modelos de lenguaje de proposito general no es significativa: este artefacto no documenta entrenamiento ni evaluacion generativa, y su valor esta en el mecanismo de edicion y reparacion de pesos, no en el rendimiento en tareas de NLP.

## Limitaciones y advertencias

- No hay model card con datos de entrenamiento, dataset, numero de tokens ni modelo base, lo que impide evaluar su procedencia y reproducibilidad.
- No se publican benchmarks de generacion, razonamiento, codigo ni matematicas; no hay evidencia de calidad en tareas de NLP.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor del repositorio; conviene auditar `surgery_engine.py` y `modeling_surgically_patched.py` antes de desplegarlo.
- La edicion Rank-1 es local por diseno; el propio autor incluye pruebas de "control locality", lo que sugiere que los efectos pueden no generalizar fuera de la activacion objetivo.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el modelo base subyacente impide verificar obligaciones heredadas.
- Cero descargas y cero likes en el momento de redactar la ficha: no hay validacion por parte de la comunidad.
- Fecha de creacion declarada en el repositorio (2026-12-06), posterior a la fecha de esta ficha; conviene verificar la integridad y autoria del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/rank1-rome-model-surgery
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
