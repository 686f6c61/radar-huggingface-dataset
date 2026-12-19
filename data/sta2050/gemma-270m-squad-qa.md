# STA2050/gemma-270m-squad-qa

## Resumen

`STA2050/gemma-270m-squad-qa` es un modelo de generacion de texto de 268 millones de parametros, resultado de un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-3-270m-it` de Google. Lo publica el usuario STA2050 en Hugging Face y, por el nombre del repositorio, esta orientado a tareas de question answering sobre el dataset SQuAD (Stanford Question Answering Dataset). Es un modelo conversacional pequeno, pensado para ejecutarse en hardware muy modesto.

El modelo hereda la arquitectura `gemma3_text` de la familia Gemma 3 de Google, con licencia Apache 2.0 y soporte exclusivo para ingles. Su relevancia practica radica en que demuestra el flujo de trabajo de fine-tuning ligero con Unsloth y TRL sobre un modelo de menos de 300 millones de parametros, lo que permite desplegar tareas de QA extractivo en CPU o en GPUs de consumo con requisitos minimos de memoria.

Al tratarse de un fine-tune de un modelo base ya publicado, la model card es muy escueta: no incluye detalles sobre el dataset de entrenamiento, hiperparametros, benchmarks ni evaluaciones. Toda la informacion tecnica disponible proviene de los metadatos del Hub y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, familia Gemma 3) |
| Parametros totales | 268.098.176 (~268 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `unsloth/gemma-3-270m-it` |
| Tamano del repositorio | 0.6 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `unsloth/gemma-3-270m-it`, que pertenece a la familia Gemma 3 de Google en su variante de 270 millones de parametros. La arquitectura es `gemma3_text`, un transformer decoder-only con atencion causal estandar, orientado a generacion de texto y conversacion. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto maxima en la documentacion proporcionada.

El entrenamiento se realizo con las librerias Unsloth y TRL de Hugging Face, segun indica la model card. El autor afirma que el entrenamiento fue "2x mas rapido" gracias a Unsloth, lo que sugiere el uso de tecnicas de fine-tuning eficiente en memoria (como LoRA o QLoRA), aunque no se especifica el metodo exacto, el dataset, el numero de pasos, la tasa de aprendizaje ni si hubo fases de RLHF o DPO. Tampoco se documenta la composicion del dataset de entrenamiento mas alla de la inferencia por el nombre del repositorio de que se uso SQuAD para tareas de question answering.

## Capacidades

- Generacion de texto en ingles con estilo conversacional, heredado del modelo base `gemma-3-270m-it`.
- Question answering sobre contexto, presumiblemente ajustado para el formato de SQuAD (respuestas extractivas a preguntas sobre un pasaje).
- Razonamiento basico y comprension lectora limitada por el tamano del modelo (268 M de parametros).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- **Question answering extractivo sobre documentos**: el modelo puede responder preguntas concretas cuyo contexto se proporciona en el prompt, aprovechando el ajuste sobre SQuAD. Es adecuado para extraer respuestas de fragmentos de texto en ingles dentro de pipelines de procesamiento documental.
- **Prototipado rapido de asistentes de lectura**: por su tamano reducido (268 M), permite iterar en local sobre tareas de comprension lectora antes de escalar a modelos mayores, con coste de inferencia minimo.
- **Clasificacion y extraccion en entornos con recursos limitados**: al caber en CPU y en GPUs de consumo, puede desplegarse en dispositivos edge o en servidores sin GPU para tareas de extraccion de informacion en ingles.
- **Generacion de respuestas en formularios y FAQs**: puede usarse para responder preguntas frecuentes cuando se le pasa el contexto relevante, con latencia baja gracias al reducido numero de parametros.
- **Evaluacion de pipelines de fine-tuning**: sirve como caso de estudio reproducible del flujo Unsloth + TRL sobre un modelo pequeno, util para equipos que quieran validar su infraestructura de entrenamiento.
- **Filtrado y preprocesado de datasets**: puede emplearse para generar respuestas candidatas o etiquetas preliminares en conjuntos de datos de QA en ingles, que luego se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni MMLU, ni HumanEval, ni exact match/F1 sobre SQuAD) ni comparaciones con el modelo base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en safetensors de 0.6 GB en precision de 16 bits, el modelo ocupa aproximadamente 0.5-0.6 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0.3 GB; en 4 bits, alrededor de 0.15-0.2 GB.
- **GPU recomendadas**: cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100 (estas ultimas muy sobredimensionadas para este modelo).
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU de consumo moderna, e incluso en CPU.
- **Opciones de despliegue**: transformers (libreria nativa del modelo), text-generation-inference (el modelo tiene el tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama si se convierte a GGUF, aunque no se documenta una version GGUF oficial.
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `STA2050/gemma-270m-squad-qa` | 268 M | no disponible | Apache 2.0 | Fine-tune de Gemma 3 270M-it para QA |
| `unsloth/gemma-3-270m-it` | 270 M | no disponible | Apache 2.0 | Modelo base instruct de Gemma 3 270M |
| Gemma 3 270M (Google) | 270 M | no disponible | Apache 2.0 | Modelo original de la familia |
| Otros modelos de ~300 M (p. ej. Qwen2.5-0.5B) | ~500 M | no disponible | Apache 2.0 | Alternativa de tamano similar, multilingue |

Los datos de contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y origen.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la model card; al derivar de Gemma 3, puede heredar sesgos del modelo base y del dataset de entrenamiento de SQuAD.
- **Riesgo de alucinacion**: alto en un modelo de 268 M de parametros, especialmente fuera del dominio de QA sobre contexto; no se han publicado evaluaciones de fidelidad.
- **Limitaciones de contexto e idioma**: solo ingles; la longitud de contexto no esta documentada, lo que supone un riesgo para tareas que requieran ventanas largas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `unsloth/gemma-3-270m-it` y de Gemma 3 de Google, ya que la licencia del fine-tune no anula las condiciones del modelo original.
- **Caveats para produccion**: no hay benchmarks, ni evaluacion de calidad, ni documentacion del dataset de entrenamiento; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en produccion sin una evaluacion propia.
- **Model card incompleta**: falta informacion sobre hiperparametros, metodo de fine-tuning y datos de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STA2050/gemma-270m-squad-qa
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset SQuAD (referencia por el nombre del repositorio): https://huggingface.co/datasets/rajpurkar/squad
