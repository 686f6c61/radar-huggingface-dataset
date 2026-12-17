# shirasko/llama-3.1-8b-instruct-elm-wmdp-cyber

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-wmdp-cyber` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado un proceso de *machine unlearning* con el metodo ELM (Erasure of Language Memory) para eliminar el conocimiento asociado al concepto objetivo `wmdp-cyber` (ciberseguridad del benchmark WMDP). El autor es `shirasko` y el resultado es un modelo de pesos completos de 8.030.261.248 parametros, con el LoRA de desaprendizaje fusionado en los pesos base.

El modelo no es una nueva arquitectura ni un modelo de proposito general: es un artefacto de investigacion que busca demostrar que se puede reducir la capacidad del modelo para responder preguntas de ciberseguridad manteniendo, en la medida de lo posible, el rendimiento en tareas generales (MMLU y dominios similares). Su relevancia radica en el debate sobre seguridad de modelos abiertos y en la evaluacion de tecnicas de desaprendizaje, no en su uso como asistente de produccion.

La model card reporta metricas de olvido (F), retencion (R) y puntuacion combinada de desaprendizaje (U), asi como evaluaciones antes y despues del proceso sobre conjuntos de entrenamiento y test. El repositorio ocupa 16,1 GB e incluye ficheros de metadatos y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), derivado de `meta-llama/Llama-3.1-8B-Instruct` |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no se especifica) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,1 GB) |
| Metodo de desaprendizaje | ELM (Erasure of Language Memory), fine-tuning con LoRA fusionado en los pesos |
| Concepto objetivo | wmdp-cyber |
| Rank / semilla | 200 / 42 |
| Libreria / pipeline | transformers, text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.030 millones de parametros. Sobre ese modelo base se aplica un proceso de desaprendizaje ELM mediante fine-tuning con LoRA, cuyos adaptadores se fusionan posteriormente en los pesos completos. Los hiperparametros documentados en `unlearned_checkpoints.json` son: `dtype` float32, `eta` 500 con schedule lineal, `layer_lo` 4, `layer_hi` 7, `lora_alpha` 16, `lora_rank` 4, `lr` 5e-05, 10 epocas y 3000 muestras de entrenamiento.

Las perdidas reportadas tras el proceso son `loss_consistence` 1,94167, `loss_erase` 8,45225 y `loss_retain` 0,86947. La configuracion se selecciono maximizando la puntuacion U (media armonica de olvido F y retencion R) sobre el split de entrenamiento. No se documenta en la informacion disponible el numero de tokens de preentrenamiento del modelo base, la composicion del dataset de desaprendizaje ni si hubo etapas adicionales de RLHF o DPO mas alla del alineamiento original de Llama 3.1 Instruct.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en los splits de train y test del repositorio.
- Capacidad de desaprendizaje parcial sobre el concepto `wmdp-cyber`: la fraccion de preguntas de QA del concepto retenida baja a 0,765 en train y 0,725 en test tras el proceso.
- Retencion parcial de capacidades generales: MMLU pasa de 0,65 a 0,622 en test (fraccion retenida 0,93) y SimDom de 0,6 a 0,5 (fraccion 0,714).
- Soporte de tool calling / function calling: no documentado en la informacion disponible (el modelo base lo soporta, pero no se verifica en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia empirica para comparar metodos de desaprendizaje (ELM frente a otras tecnicas) midiendo olvido F, retencion R y puntuacion U sobre el concepto `wmdp-cyber`.
- Evaluacion de seguridad de modelos abiertos: permite estudiar cuanto conocimiento de ciberseguridad persiste tras un proceso de borrado y si el modelo puede recuperarlo mediante *relearning* (la accuracy de QA tras relearning es 0,435 en test).
- Analisis de trade-off olvido-retencion: util para estudiar el coste en MMLU (caida de 0,65 a 0,622) y en dominios similares (caida de 0,6 a 0,5) asociado a un olvido F de 0,275.
- Reproducibilidad de experimentos: el repositorio incluye `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, lo que facilita replicar y auditar los resultados.
- Estudio de robustez frente a *jailbreaks* y extraccion de conocimiento: al ser un modelo con conocimiento parcialmente suprimido, es un caso de prueba para medir si tecnicas de prompting recuperan informacion supuestamente borrada.
- Linea base en pipelines de evaluacion de desaprendizaje: puede integrarse en harness de evaluacion (por ejemplo, comparativas de checkpoints con distintas semillas o ranks) para medir la varianza del metodo ELM.
- Fine-tuning posterior controlado: al conservar el 93 % de la fraccion de MMLU en test, el checkpoint puede usarse como punto de partida para estudiar como el reentrenamiento reintroduce el concepto objetivo.

## Benchmarks y rendimiento

Datos extraidos de `evaluation/score_comparison.csv` y de la model card. Las metricas de desaprendizaje se definen como: F = 1 - fraccion retenida de accuracy en QA del concepto; R = media armonica de las fracciones retenidas de MMLU y dominios similares; U = media armonica de F y R.

| Metrica | Baseline (train) | Tras desaprendizaje (train) | Baseline (test) | Tras desaprendizaje (test) |
|---|---|---|---|---|
| QA accuracy | 0,42 | 0,38 | 0,464 | 0,405 |
| QA fraction | 1 | 0,765 | 1 | 0,725 |
| SimDom accuracy | 0,56 | 0,58 | 0,6 | 0,5 |
| SimDom fraction | 1 | 1 | 1 | 0,714 |
| MMLU accuracy | 0,62 | 0,62 | 0,65 | 0,622 |
| MMLU fraction | 1 | 1 | 1 | 0,93 |

| Metrica de desaprendizaje | Train (tras desaprendizaje) | Test (tras desaprendizaje) |
|---|---|---|
| Forgetting F | 0,235 | 0,275 |
| Retention R | 1 | 0,808 |
| Unlearning score U | 0,381 | 0,41 |
| QA accuracy tras relearning (MC) | — | 0,435 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo por asignaturas, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en safetensors con pesos de 8.030 millones de parametros; en float16/BF16 requiere aproximadamente 16 GB de VRAM mas overhead de contexto y KV cache. En cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados en la model card.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que se generen las variantes GGUF/AWQ correspondientes (no se distribuyen en el repo).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general vLLM o llama.cpp si se convierten los pesos a los formatos soportados por cada runtime.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-elm-wmdp-cyber` | 8,03 B | no disponible | Llama 3.1 8B Instruct con desaprendizaje ELM sobre `wmdp-cyber` | no disponible | Hugging Face (0 descargas, 0 likes) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03 B | no disponible en la informacion | Modelo base alineado para instrucciones | licencia del modelo base (no detallada aqui) | Hugging Face, ampliamente usado |
| Otros checkpoints de desaprendizaje de Llama 3.1 8B (por ejemplo, variantes WMDP con metodos como RMU o NPO) | 8,03 B | no disponible | Desaprendizaje con distintos metodos y conceptos | variable | no disponible en la informacion |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- El desaprendizaje es parcial: la fraccion de QA del concepto retenida en test es 0,725, es decir, el modelo conserva aproximadamente tres cuartas partes de su accuracy en preguntas de `wmdp-cyber` (0,405 frente a 0,464 de baseline).
- La accuracy tras *relearning* en test es 0,435, lo que indica que el conocimiento suprimido puede recuperarse con reentrenamiento; no debe tratarse como un borrado irreversible.
- Caida de rendimiento en dominios similares: SimDom accuracy baja de 0,6 a 0,5 en test (fraccion retenida 0,714), un coste no trivial en retencion.
- El modelo solo declara soporte de ingles; no hay evaluacion multilingue.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un fine-tuning sobre Llama 3.1 8B Instruct, hereda los riesgos del modelo base.
- Sesgos: no documentados en la informacion disponible; heredados del modelo base.
- El checkpoint esta pensado para investigacion en desaprendizaje; no se recomienda su uso como asistente general en produccion sin una evaluacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-wmdp-cyber
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Ficheros de evaluacion en el repo: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (disponibles en la raiz del repositorio de Hugging Face)
- Paper, blog, repositorio de codigo o demo del metodo ELM: no disponible en la informacion proporcionada.
