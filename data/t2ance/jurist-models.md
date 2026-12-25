# t2ance/jurist-models

## Resumen

JURIST (anteriormente DAJ / CodeRM) es un archivo consolidado publicado por el usuario t2ance que reúne 70 repositorios de modelos y adaptadores por pasos de entrenamiento, con pesos en formato safetensors y licencia Apache 2.0. El repositorio no contiene un modelo único listo para inferencia, sino un volcado histórico de experimentos de ajuste fino (SFT, DPO, KTO, ORPO y GRPO) sobre modelos base de 1.7B, 2B, 7B y 14B orientados a generación y selección de código y razonamiento matemático.

El propósito declarado es la preservación sin pérdida de checkpoints intermedios y módulos aprendidos de una línea de trabajo de investigación (incluyendo ejecuciones de tipo rebuttal para NAACL), eliminando únicamente tensores del optimizador AdamW. El repositorio ocupa 384.4 GB y utiliza una estructura de carpetas por bucket (`online_grpo_1.7b`, `dpo_kto_orpo_7b_14b`, `full_param_grpo`, `rebuttal_naacl`, `base_models`) con manifiestos (`ARCHIVE_MANIFEST.json`) que mapean cada snapshot a su repositorio original y su revisión fijada.

Es relevante ahora porque documenta de forma verificable un conjunto amplio de ablaciones de entrenamiento por refuerzo (GRPO offline y online, selección, control de dominio, cambios de metadatos) con pesos y adaptadores LoRA recuperables, lo que permite reproducir o auditar cada etapa. No obstante, su uso práctico requiere seleccionar un checkpoint concreto y un modelo base compatible, ya que el repositorio no define un pipeline de inferencia por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformers de tipo decoder-only (inferida de los tamaños 1.7B, 2B, 7B y 14B citados); arquitectura exacta no disponible |
| Parámetros totales | Múltiples: checkpoints de 1.7B, 2B, 7B y 14B según el repositorio de origen |
| Parámetros activos | No aplica (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, adaptadores LoRA (`lora/`, `adapter_config.json`), `reweighting.pt`, `extracted_learned_modules.pt` |

## Arquitectura y entrenamiento

El archivo agrupa pesos resultantes de varias estrategias de ajuste: SFT-Warmup (con tres modelos base en `base_models/`), DPO, KTO, ORPO sobre modelos de 7B y 14B (`dpo_kto_orpo_7b_14b/`), GRPO con actualización completa de parámetros (`full_param_grpo/`) y GRPO online sobre modelos de 1.7B (`online_grpo_1.7b/`). También incluye una rama de experimentos de rebate para NAACL (`rebuttal_naacl/`) que varía señales de dominio, metadatos, semillas de entrenamiento y controles de tasa de aprendizaje.

La política de preservación elimina los tensores del optimizador AdamW (`optimizer.pt`, `optim_*.pt`, `training_state.pt`), pero conserva los módulos aprendidos `value_head` y `explicit_upper` cuando aparecen en `training_state.pt`, extrayéndolos a `extracted_learned_modules.pt`. Se mantienen íntegros `reweighting.pt`, el directorio `lora/`, el directorio `ref/` y los `adapter_config.json` byte a byte. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la arquitectura interna exacta de cada modelo base.

## Capacidades

- Generación y selección de código: los repositorios de origen (`CodeRM-*`) apuntan a modelos de recompensa y selección de respuestas de código.
- Razonamiento matemático: la línea incluye repositorios etiquetados `MATH-v2` en el archivo consolidado.
- Ajuste por preferencias y refuerzo: checkpoints entrenados con DPO, KTO, ORPO y GRPO (offline y online).
- Adaptadores LoRA reutilizables: se preservan `adapter_config.json` y los pesos de adaptador para aplicar sobre el modelo base correspondiente.
- Módulos de valor: se conservan `value_head` y `explicit_upper` para tareas de puntuación o recompensa.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RLHF/GRPO: seleccionar un checkpoint concreto (por ejemplo, `online_grpo_1.7b/CodeRM-OnlineGRPO-Selection-1.7B-Domain/`), cargar el modelo base y los adaptadores LoRA preservados, y replicar la evaluación descrita en el repositorio de datasets.
- Auditoría de ablaciones: comparar `rev_<sha8>_<label>` de distintos commits para aislar el efecto de cambios de dominio, metadatos o semilla en el rendimiento de selección de código.
- Entrenamiento de modelos de recompensa para código: usar los checkpoints `CodeRM-*` junto con `reweighting.pt` y `value_head` extraídos para puntuar candidatos generados por otro modelo.
- Investigación sobre estabilidad de GRPO: los checkpoints intermedios por paso permiten analizar curvas de entrenamiento sin volver a ejecutar el pipeline completo.
- Evaluación de adaptadores LoRA: aplicar los adaptadores preservados sobre los modelos base en `base_models/` para medir el efecto de cada etapa de SFT-Warmup.
- Archivado y cumplimiento de reproducibilidad: usar `ARCHIVE_MANIFEST.json` para verificar la correspondencia entre cada snapshot y su revisión original fijada, útil en revisiones de artículos o auditorías internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; orientativamente, un modelo de 1.7B en fp16 requiere alrededor de 4 GB de pesos y un modelo de 14B alrededor de 28 GB, sin contar caché KV ni sobrecarga de runtime.
- GPU recomendadas: no disponibles; para los checkpoints de 1.7B y 2B bastaría una GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB); para 7B y 14B se requerirían GPU de centro de datos (A100, H100) o cuantización.
- Cabe en GPU consumer: previsiblemente los checkpoints de 1.7B y 2B; no confirmado para 7B/14B.
- Opciones de despliegue: no documentadas en la información disponible; al estar en safetensors y con adaptadores LoRA, serían compatibles con cargadores estándar de la librería `transformers` y con `peft`, aunque no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 384.4 GB, por lo que se recomienda descargar únicamente la carpeta del checkpoint de interés.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t2ance/jurist-models (archivo) | 1.7B a 14B según checkpoint | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 384.4 GB |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos directamente comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio es un archivo histórico, no un modelo listo para usar: no incluye pipeline, tokenizador documentado ni instrucciones de inferencia.
- No se documenta la arquitectura exacta, el contexto máximo ni los idiomas soportados de los modelos subyacentes.
- No hay benchmarks ni evaluaciones publicadas en la información disponible, por lo que no se puede verificar el rendimiento real.
- El tamaño total (384.4 GB) implica costes de almacenamiento y descarga elevados si se clona el repositorio completo.
- Algunos módulos aprendidos solo están disponibles si estaban presentes en `training_state.pt`; en caso contrario, no se conservan.
- Los tensores del optimizador AdamW se han eliminado, por lo que no es posible reanudar el entrenamiento exactamente desde el estado original.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes pueden tener sus propias licencias que no se detallan aquí.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de mantenimiento o soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t2ance/jurist-models
- Datasets asociados: https://huggingface.co/datasets/t2ance/jurist-datasets
- Manifiesto de archivo: `ARCHIVE_MANIFEST.json` dentro del repositorio
- Papers, blogs, repositorios de código o demos adicionales: no disponibles en la información proporcionada
