# ovi-distill/gemma3-distillation-students

## Resumen

`ovi-distill/gemma3-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje. No se trata de un modelo único, sino de una colección de ejecuciones de entrenamiento (runs) que contienen estudiantes destilados de la familia Gemma 3, con tamaños de 1B y 4B parámetros, destilados a partir de un profesor Gemma 3 12B en variantes de texto. El objetivo del proyecto es comparar el método propuesto, denominado OVI en su variante densa, frente a líneas base como GKD (Generalized Knowledge Distillation) con divergencia forward-KL y top-128.

Los estudiantes se obtienen sobre checkpoints previamente ajustados con SFT (tanto modelos `-pt-sft` como modelos `-it` de Google), y se evalúan en dos dominios concretos: problemas matemáticos de GSM8K y un conjunto de matemáticas denominado `math`. Cada ejecución se identifica con el esquema `<grupo>__<celda>__s<semilla>`, lo que permite reproducir y reevaluar los experimentos con múltiples semillas y configuraciones de tasa de aprendizaje.

El repositorio es relevante ahora porque documenta de forma estructurada experimentos de destilación on-policy con pesos en formato Hugging Face (safetensors), metadatos de entrenamiento FSDP y LoRA, y una comparación explícita entre OVI denso y GKD. Sin embargo, el propio autor advierte de que son artefactos de investigación no ajustados para uso en producción, y el tamaño del repositorio (302,9 GB) refleja la acumulación de múltiples runs con checkpoints intermedios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (estudiantes derivados de Gemma 3 1B y 4B) |
| Parámetros totales | 1B y 4B según la ejecución (dos tamaños de estudiante) |
| Parámetros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face; LoRA fusionada cuando existe `lora_merged.json`) |

## Arquitectura y entrenamiento

Los estudiantes son modelos transformer densos de la familia Gemma 3 en tamaños de 1B y 4B parámetros. El profesor utilizado en todas las ejecuciones es un Gemma 3 12B en variante de texto (`gemma-3-12b-it-text`). Los puntos de partida de los estudiantes varían según el grupo experimental: `google/gemma-3-1b-it`, `gemma-3-1b-pt-sft-lr1e-4-e3`, `gemma-3-4b-it-text` y `gemma-3-4b-pt-sft`, lo que permite aislar el efecto de partir de un checkpoint SFT frente a uno instruct.

El entrenamiento emplea destilación on-policy. Se comparan dos métodos: OVI en variante densa (con hiperparámetro `eta1`) y GKD con divergencia forward-KL y truncamiento top-128 (`gkd_fkl_top128`). Las ejecuciones se organizan en grupos (`Gemma3`, `Gemma3_lr`, `Gemma3_main`, `Gemma3SFT`, `Gemma3SFT1B_lr`, `Gemma3SFT1B_main`, `Gemma3SFT_lr`, `Gemma3SFT_main`) y celdas que combinan dominio (`gsm8k` o `math`), tamaño de estudiante (1b o 4b), profesor (t12b), método y tasa de aprendizaje (por ejemplo `lr1e-4`, `lr3e-4`, `lr3e-5`, `lr3e-6`). Cada configuración se repite con semillas `s0`, `s1` y `s2` en los grupos principales.

Los artefactos incluyen, por cada ejecución, la carpeta `global_step_<N>/actor/huggingface/` con el estudiante en formato Hugging Face en el paso N (con LoRA fusionada cuando está presente `lora_merged.json`), además de `data.pt`, `fsdp_config.json` y `lora_train_meta.json` como metadatos de entrenamiento. El uso de FSDP y LoRA indica un pipeline de entrenamiento distribuido con adaptadores de bajo rango.

## Capacidades

- Generación de texto y razonamiento matemático, evaluado específicamente en GSM8K y en un conjunto de matemáticas (`math`).
- Destilación on-policy como técnica de entrenamiento; los estudiantes heredan capacidades del profesor Gemma 3 12B en el dominio matemático.
- Punto de partida instructivo en las ejecuciones basadas en `gemma-3-1b-it` y `gemma-3-4b-it-text`, lo que implica capacidad de seguir instrucciones conversacionales.
- Punto de partida SFT en las ejecuciones basadas en `gemma-3-1b-pt-sft-lr1e-4-e3` y `gemma-3-4b-pt-sft`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reevaluación de experimentos de destilación: el repositorio permite reproducir las comparativas entre OVI denso y GKD forward-KL top-128 cargando cada checkpoint `global_step_<N>/actor/huggingface/` y ejecutando la evaluación sobre GSM8K y `math` con las mismas semillas.
- Estudio de sensibilidad a la tasa de aprendizaje: los grupos `Gemma3_lr`, `Gemma3SFT_lr` y `Gemma3SFT1B_lr` varían el learning rate entre `3e-6`, `3e-5`, `1e-4` y `3e-4`, lo que permite analizar la estabilidad del entrenamiento on-policy en estudiantes de 1B y 4B.
- Comparación de puntos de partida SFT frente a instruct: las ejecuciones `Gemma3_*` parten de `gemma-3-1b-it` o `gemma-3-4b-it-text`, mientras que `Gemma3SFT_*` parten de checkpoints SFT; esto sirve para medir cuánto aporta el SFT previo antes de la destilación.
- Análisis de la influencia del tamaño del estudiante: comparar estudiantes de 1B y 4B destilados del mismo profesor 12B en los mismos dominios y configuraciones.
- Investigación sobre el método OVI: el hiperparámetro `eta1` en la variante `ovi_dense_eta1` y la ausencia de truncamiento top-128 frente a GKD permiten estudiar el efecto de la divergencia utilizada en la destilación.
- Reutilización de metadatos de entrenamiento: los ficheros `fsdp_config.json`, `lora_train_meta.json` y `data.pt` sirven para auditar la configuración de FSDP, LoRA y los datos empleados en cada run.
- Base para experimentos derivados: los checkpoints intermedios en formato Hugging Face pueden cargarse con `transformers` para continuar el entrenamiento o aplicar evaluaciones adicionales en dominios matemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene únicamente los artefactos de entrenamiento y las tablas de ejecuciones (run, estudiante, profesor), sin métricas de evaluación reportadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia de orden de magnitud, un modelo de 1B en safetensors en fp16 requiere aproximadamente 2 GB de pesos, y uno de 4B aproximadamente 8 GB, sin contar overhead de activaciones ni caché KV.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no disponible de forma documentada; por tamaño, los estudiantes de 1B y 4B son compatibles en principio con GPUs consumer de gama alta, pero no se indica en el repositorio.
- Opciones de despliegue: los pesos están en formato Hugging Face (`transformers`, safetensors), por lo que el despliegue natural es mediante `transformers`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 302,9 GB por la acumulación de múltiples runs y checkpoints; la descarga selectiva de una carpeta `global_step_<N>/actor/huggingface/` es la vía práctica para obtener un estudiante concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/gemma3-distillation-students | 1B y 4B (estudiantes densos) | No disponible | Sin benchmarks publicados | gemma | Hugging Face, artefacto de investigación |
| google/gemma-3-1b-it | 1B | No disponible en esta ficha | No disponible en esta ficha | gemma | Hugging Face, modelo oficial |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | No disponible en esta ficha | gemma | Hugging Face, modelo oficial |
| Profesor gemma-3-12b-it-text | 12B | No disponible en esta ficha | No disponible en esta ficha | gemma | Uso interno del proyecto |

La comparativa se limita a los modelos referenciados en la propia model card (estudiantes, puntos de partida y profesor). No hay datos de benchmarks ni de contexto en la información proporcionada para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que los modelos se suben para permitir la reevaluación de experimentos y que no están ajustados para ningún uso.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia es `gemma`, lo que implica las condiciones de uso de la familia Gemma de Google; debe revisarse antes de cualquier uso comercial.
- Caveat de producción: los checkpoints corresponden a pasos intermedios (`global_step_<N>`) de runs de investigación, con LoRA fusionada solo cuando existe `lora_merged.json`; no hay garantía de convergencia ni de calidad final.
- Tamaño del repositorio: 302,9 GB, lo que dificulta su descarga completa y su integración en pipelines automatizados.
- Metadatos de entrenamiento: la presencia de `data.pt` y ficheros de configuración FSDP/LoRA puede exponer detalles internos del pipeline; conviene revisarlos antes de redistribuir.
- Sin métricas publicadas: no es posible verificar el rendimiento de los estudiantes sin ejecutar evaluaciones propias sobre GSM8K y `math`.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/gemma3-distillation-students
- Modelo base referenciado (punto de partida instruct): https://huggingface.co/google/gemma-3-1b-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
