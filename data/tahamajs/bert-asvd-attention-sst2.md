# tahamajs/bert-asvd-attention-sst2

## Resumen

`tahamajs/bert-asvd-attention-sst2` es una variante preentrenada de `bert-base-uncased` en la que los 12 bloques de atención multi-cabeza estandar se han sustituido por el mecanismo `asvd_attention` de la librería NeuralOps. El modelo está ajustado para clasificación de sentimiento binaria (SST-2, integrado en GLUE) y ha sido destilado con el protocolo de destilación en dos etapas de NeuralOps sobre una NVIDIA RTX 3090.

El autor es Taha Majlesi (Hoosha AI) y la ficha se publica bajo licencia MIT, con solo inglés como idioma declarado. El interés práctico reside en que combina una arquitectura de atención subcuadrática con un proceso de destilación que recupera casi por completo la precisión del profesor original (91,28 % frente a 91,63 % en la validación de SST-2), lo que permite evaluar el coste y el beneficio real de sustituir atención estándar por atención subcuadrática en tareas de clasificación de texto.

El repositorio ocupa 0,5 GB, con 42 descargas y 0 likes en el momento de la consulta, y se distribuye a través del Hub de Hugging Face con código personalizado (`trust_remote_code=True`) y la API de NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con bloques de atención `asvd_attention` (sustitución de los 12 bloques MHA estándar) |
| Parametros totales | No disponible en la información proporcionada (el modelo base `bert-base-uncased` tiene ~110 M, pero la variante no declara cifra propia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de PyTorch/safetensors servidos por el Hub (el formato exacto no se declara; tamaño de repo 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza los 12 bloques de atención multi-cabeza estándar por el mecanismo `asvd_attention` de NeuralOps, una atención de tipo subcuadrática. La cabeza de clasificación se ajusta para la tarea SST-2 (dos clases: negativo y positivo).

El entrenamiento se realizó con el protocolo "NeuralOps 2-Stage Cached Representation Distillation Protocol", que cachea las representaciones del profesor de forma offline para evitar su VRAM durante el ajuste. El currículo de destilación consta de una etapa 1 de alineamiento de estados ocultos (coseno + MSE en subespacio) y una etapa 2 de KL sobre logits de secuencia más entropía cruzada de la tarea. La destilación se ejecutó en una RTX 3090 de 24 GB del clúster Sharif HPC durante 50,2 s y 200 pasos, con un throughput de 32 633,1 tokens/s y un pico de VRAM de 8 487 MB.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre inglés.
- Codificación de representaciones contextuales mediante atención subcuadrática `asvd_attention`.
- Inferencia con `AutoModelForSequenceClassification` y `AutoTokenizer` de Transformers (requiere `trust_remote_code=True`), y carga mediante `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Integración con la API modular de pesos quirúrgicos de NeuralOps.
- No se declaran capacidades de generación, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o de servicios: el modelo emite un logit de dos clases directamente utilizable en un pipeline de enriquecimiento de catálogo o de monitorización de opiniones en inglés; su cabeza SST-2 alcanza 91,28 % de precisión en validación.
- Moderación rápida de comentarios en inglés: la inferencia de clasificación binaria sobre secuencias cortas y el reducido tamaño del checkpoint permiten desplegarlo en un servicio HTTP interno sin GPU dedicada.
- Filtrado previo en pipelines de datos: usar el modelo como clasificador económico para etiquetar grandes volúmenes de texto antes de pasarlos a un modelo generativo o a un clasificador más caro.
- Evaluación comparativa de atención subcuadrática: el checkpoint sirve como referencia reproducible de qué precisión se obtiene al sustituir la atención de BERT por `asvd_attention` con destilación; útil en experimentos de investigación sobre eficiencia.
- Prueba de integración con NeuralOps: sirve para validar que el pipeline de carga quirúrgica (`load_surgeried_model`) y el zoo de atención `attention_type="asvd_attention"` funcionan en un entorno de desarrollo antes de adoptarlos en modelos mayores.
- Base para fine-tuning ligero en tareas de clasificación binaria en inglés (por ejemplo, detección de spam o de quejas), reutilizando las representaciones del modelo ajustado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (baseline) | Estudiante pre-KD | Modelo destilado | Delta vs pre-KD |
|---|---:|---:|---:|---:|
| SST-2 Accuracy | 91,63 % | 82,80 % | 91,28 % | +8,49 pp |
| Validation Loss | 0,2428 | No disponible | 0,3088 | No disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: el pico declarado durante el entrenamiento/destilación fue de 8 487 MB en una RTX 3090 de 24 GB; el requisito de inferencia con pesos en precisión completa o fp16 no se publica, pero por tamaño de repositorio (0,5 GB) es del orden de varios cientos de MB a ~2 GB según precisión.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia en fp32; la RTX 3090 es la GPU usada en el proceso de destilación.
- Cabe en GPU de consumo (GTX 1060 o superior, RTX 2060, RTX 3060, RTX 4090) y también en CPU para lotes pequeños, siempre que la latencia no sea crítica.
- Despliegue: Transformers con `trust_remote_code=True` (pipeline `text-classification`), API de NeuralOps (`load_surgeried_model`, `load_pretrained_bert`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento conocido: 32 633,1 tokens/s de throughput durante la destilación en RTX 3090; no hay datos publicados de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-asvd-attention-sst2` | No declarado (base BERT-base) | No disponible | 91,28 % | MIT | Hugging Face, código personalizado |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | No disponible en la ficha | 91,63 % (baseline de la card) | Apache-2.0 (según el modelo original) | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (clásico fine-tune SST-2) | ~110 M | No disponible | No disponible | No disponible | Hugging Face |
| `google/bert_uncased_L-12_H-768_A-12` | ~110 M | 512 tokens | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al profesor declarado por el autor y a referencias de la misma familia; no hay datos de benchmark de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier uso en castellano u otros idiomas queda fuera del entrenamiento declarado.
- La tarea es clasificación binaria de sentimiento; el modelo no es un generador y no debe usarse para generación de texto.
- La precision cae 0,35 pp respecto al profesor (91,28 % frente a 91,63 %): la sustitución por atención subcuadrática no es idéntica en rendimiento al BERT original.
- Riesgo de sesgos y de alucinación en las etiquetas: como clasificador, el modelo puede reproducir sesgos presentes en SST-2 (por ejemplo, en expresiones negativas o neutras); no se documenta ninguna evaluación de sesgo.
- La carga requiere `trust_remote_code=True` y la librería NeuralOps, lo que implica código personalizado de terceros en el entorno de producción; conviene auditar el repositorio de NeuralOps antes de desplegar.
- La model card incluye dos mandos/disclaimers con URL de organización (`Hooshaai`) distintas a la del repositorio (`tahamajs`), lo que puede generar confusión sobre el origen y el mantenimiento del modelo.
- No hay información sobre longitud máxima de secuencia efectiva con `asvd_attention`, ni sobre cuantización o compatibilidad con runtimes estándar (ONNX, TensorRT, vLLM).
- Uso comercial: la licencia MIT permite uso comercial, pero al depender del código de NeuralOps conviene revisar la licencia de la librería.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-asvd-attention-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue (subconjunto `sst2`)
