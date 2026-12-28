# t2ance/jurist-models

## Resumen

`t2ance/jurist-models` es un repositorio de archivo consolidado que agrupa 70 repositorios de modelos de la familia JURIST (anteriormente DAJ y CodeRM), junto con sus adaptadores por paso de entrenamiento y pesos base de calentamiento SFT. Lo publica el usuario `t2ance` bajo licencia Apache 2.0 y ocupa 494,4 GB en el Hub de Hugging Face. No es un modelo único, sino un archivo post-hoc de múltiples checkpoints y variantes organizados en buckets (`dpo_kto_orpo_7b_14b`, `full_param_grpo`, `online_grpo_1.7b`, `rebuttal_naacl`, etc.).

La familia cubre modelos de 1.7B, 7B y 14B parámetros entrenados con técnicas de optimización por preferencias y refuerzo: DPO, KTO, ORPO y GRPO (tanto offline como online), aplicadas a tareas de selección y verificación de código (CodeRM, Code Reward Model) y matemáticas (MATH-v2). El interés actual del repositorio es de preservación reproducible: conserva cada carpeta `checkpoint-*` y cada instantánea de pesos distinta de repositorios sobrescritos en múltiples commits, con alias de blobs idénticos registrados en `ARCHIVE_MANIFEST.json`.

La model card no documenta arquitectura base, longitud de contexto ni idiomas, por lo que la evaluación técnica de estos pesos requiere consultar los repositorios originales mapeados en el manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los nombres de repositorio indican modelos transformer de 1.7B, 7B y 14B; no se detalla en la model card) |
| Parametros totales | no disponible como dato único; el archivo contiene variantes de 1.7B, 7B y 14B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `adapter_config.json`, `reweighting.pt`, `extracted_learned_modules.pt` y `ARCHIVE_MANIFEST.json`) |

## Arquitectura y entrenamiento

La model card describe un archivo consolidado de 70 repositorios no basura (se descartaron 4 repositorios de smoke test, prueba o vacíos). Los modelos se organizan por bucket de entrenamiento: `dpo_kto_orpo_7b_14b` (variantes DPO, KTO y ORPO sobre modelos de 7B y 14B), `full_param_grpo` (GRPO con actualización completa de parámetros, 1.7B), `online_grpo_1.7b` (GRPO online en 1.7B con distintas configuraciones de selección, dominio y metadatos) y `rebuttal_naacl` (checkpoints de ablación para réplica de revisión).

Las técnicas de entrenamiento documentadas son DPO (Direct Preference Optimization), KTO (Kahneman-Tversky Optimization) y ORPO (Odds Ratio Preference Optimization) para alineamiento por preferencias, y GRPO (Group Relative Policy Optimization) en modalidad offline y online. Los nombres de repositorio indican variantes de selección (`Selection-Baseline`, `Selection-Heuristic`, `Selection-Instance-Table`, `Selection-Domain`) y de control (`Control-LR2e5`, `Control-S2`, `CrossDomain`, `SmallMeta`, `WeakMeta`, `FrozenDomain`, `NoShift`).

La política de preservación elimina tensores del optimizador AdamW (`optimizer.pt`, `optim_*.pt`, `training_state.pt`) pero extrae módulos aprendidos no nulos (`value_head`, `explicit_upper`) a `extracted_learned_modules.pt`, y conserva íntegros `reweighting.pt`, `lora/`, `ref/` y `adapter_config.json`. Los tres modelos base de calentamiento SFT se incluyen en `base_models/`. No se documentan datos de entrenamiento (número de tokens, composición del dataset) en la model card.

## Capacidades

- Selección y verificación de respuestas de código (CodeRM, Code Reward Model) en pipelines de generación y filtrado.
- Entrenamiento y evaluación de modelos de recompensa para RLHF/RLVR sobre código y matemáticas.
- Alineamiento por preferencias con DPO, KTO y ORPO sobre modelos de 7B y 14B.
- Optimización de política con GRPO offline y online en modelos de 1.7B.
- Adaptadores LoRA y pesos de reweighting reutilizables para experimentos de ablación.
- Reproducción de experimentos de revisión (bucket `rebuttal_naacl`) con checkpoints intermedios por paso.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la model card.

## Casos de uso

- Reproducción de experimentos de alineamiento: el archivo conserva cada `checkpoint-*` y cada instantánea de pesos distinta, lo que permite reconstruir curvas de entrenamiento y comparar variantes DPO/KTO/ORPO sin pérdida de pasos históricos.
- Investigación en modelos de recompensa para código: las variantes CodeRM permiten entrenar y evaluar selectores de respuestas generadas por LLM en tareas de programación, con configuraciones de selección baseline, heurística y por tabla de instancias.
- Ablación de metadatos en GRPO online: los checkpoints `SmallMeta`, `WeakMeta`, `CrossDomain` y `FrozenDomain` permiten estudiar el efecto del tamaño y la composición de metadatos en el rendimiento del entrenamiento por refuerzo.
- Auditoría de reentrenamiento: `ARCHIVE_MANIFEST.json` y los alias de blobs idénticos facilitan verificar qué pesos corresponden a qué commit original y detectar duplicados entre repositorios sobrescritos.
- Reutilización de adaptadores LoRA: los directorios `lora/` y `adapter_config.json` permiten aplicar adaptadores entrenados sobre los modelos base de 1.7B, 7B y 14B sin reentrenar.
- Estudio de módulos aprendidos auxiliares: `extracted_learned_modules.pt` expone `value_head` y `explicit_upper` para analizar cómo contribuyen al cálculo de recompensa en los modelos de recompensa.
- Base para réplica de resultados NAACL: el bucket `rebuttal_naacl` agrupa checkpoints de control y ablación destinados a responder a revisores con configuraciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia por tamaño de modelo en precisión BF16, un modelo de 1.7B requiere aproximadamente 3,4 GB de pesos, uno de 7B unos 14 GB y uno de 14B unos 28 GB, más overhead de activaciones y KV cache.
- GPU recomendadas: no documentadas. Por tamaño, las variantes de 1.7B caben en GPU de consumo (RTX 3090, RTX 4090) en BF16; las de 7B caben en RTX 4090 en cuantización de 8 bits y en A100/H100 en BF16; las de 14B requieren A100 40GB/80GB o H100 en BF16.
- Almacenamiento: el repositorio completo ocupa 494,4 GB, por lo que la descarga selectiva por bucket o por checkpoint es imprescindible en entornos con disco limitado.
- Opciones de despliegue: no documentadas en la model card. Los pesos en safetensors son compatibles con cargadores estándar de Hugging Face Transformers, vLLM y TGI; no se confirman soportes específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni publica métricas que permitan una comparación con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es un modelo único sino un archivo de 70 repositorios; no hay un pipeline ni un punto de entrada claro para inferencia directa.
- La model card no documenta arquitectura base, contexto, idiomas ni datos de entrenamiento, lo que impide evaluar el rendimiento sin consultar los repositorios originales.
- Los tensores del optimizador AdamW se han eliminado; no es posible reanudar el entrenamiento exactamente desde los checkpoints archivados sin reconstruir el estado del optimizador.
- El tamaño de 494,4 GB y la estructura por buckets implican riesgo de descargar variantes redundantes o no deseadas.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de pesos derivados de modelos base no identificados en la model card, conviene verificar la licencia de cada modelo base antes de uso en producción.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es 2026-12-25; se recomienda validar la integridad de los pesos antes de reutilizarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t2ance/jurist-models
- Dataset complementario: https://huggingface.co/datasets/t2ance/jurist-datasets
- Manifiesto de archivo: `ARCHIVE_MANIFEST.json` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
