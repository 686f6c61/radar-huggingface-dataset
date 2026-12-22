# NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed42

## Resumen

NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed42 es un ajuste fino de parametros completos de meta-llama/Llama-3.2-3B-Instruct, publicado por NexaNLP, orientado a la clasificacion de relaciones temporales (temporal relation classification) sobre texto clinico con instrucciones. El modelo recibe como entrada el texto del dataset con instrucciones y genera como salida una de cuatro etiquetas: BEFORE, AFTER, OTHER o NONE. Se entreno sobre los datasets fahmidiqbal/tlink_paraphrased_training y fahmidiqbal/tlink_paraphrased_gen_datasets, con semilla 42.

El modelo parte de la arquitectura Llama 3.2 3B Instruct, con 3.212.749.824 parametros y un repositorio de 6,4 GB en formato safetensors. Su relevancia es acotada: no es un modelo de proposito general nuevo, sino un artefacto experimental de investigacion para evaluar el rendimiento de un LLM pequeno en una tarea de extraccion de relaciones temporales clinicas bajo condiciones de parafraseo. El autor indica que los datos originales y el texto clinico crudo no se redistribuyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, un transformer autoregresivo denso de 3.212.749.824 parametros. No se introducen cambios arquitectonicos: se conserva la estructura del modelo base y se reentrena el conjunto de pesos para una tarea de generacion de etiquetas.

El entrenamiento se realizo sobre los datasets fahmidiqbal/tlink_paraphrased_training y fahmidiqbal/tlink_paraphrased_gen_datasets, con semilla 42, en un esquema autoregresivo completo. La tarea consiste en mapear una instruccion mas texto clinico a una de las cuatro clases temporales BEFORE, AFTER, OTHER o NONE. El autor remite a training_summary.json y al directorio evaluation/ para los detalles de entrenamiento y las siete condiciones de test separadas. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva en formato instruccion, heredada de Llama 3.2 3B Instruct.
- Clasificacion de relaciones temporales clinicas en cuatro clases: BEFORE, AFTER, OTHER y NONE.
- Seguimiento de instrucciones en una unica pasada de generacion para producir la etiqueta objetivo.
- Capacidades conversacionales generales del modelo base, aunque el ajuste fino esta especializado en la tarea TLINK.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de relaciones temporales en informes clinicos: el modelo recibe pares de eventos o menciones con su contexto y devuelve la etiqueta BEFORE/AFTER/OTHER/NONE, util para construir lineas temporales de historiales medicos.
- Evaluacion de robustez ante parafraseo: al haberse entrenado sobre datos parafraseados, sirve para medir cuanto degrada un LLM de 3B su precision en clasificacion temporal cuando cambia la formulacion de la instruccion.
- Baseline de investigacion en NLP clinico: permite comparar un ajuste fino completo de 3B frente a modelos mayores o enfoques clasicos en la tarea TLINK.
- Anotacion asistida de corpus: el modelo puede preetiquetar relaciones temporales en lotes para que un anotador humano revise y corrija, reduciendo el coste de construccion de datasets.
- Filtrado de pares de eventos en pipelines de extraccion de informacion: se usa como clasificador de segunda etapa para descartar pares sin relacion temporal (clase NONE) antes de un modulo de razonamiento mas costoso.
- Analisis de coherencia temporal en resumenes clinicos: permite comprobar si el orden de eventos generado por otro sistema respeta las relaciones BEFORE/AFTER detectadas en el texto fuente.
- Estudio de reproducibilidad: al estar fijada la semilla (seed42), sirve como referencia reproducible para replicar experimentos de ajuste fino en tareas clinicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un directorio evaluation/ con siete condiciones de test separadas, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y evaluacion; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con el pipeline text-generation; el formato safetensors es directamente compatible con vLLM y TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed42 | 3.212.749.824 | no disponible | Clasificacion de relaciones temporales clinicas | llama3.2 | Hugging Face (41 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en la informacion | Instruccion general | llama3.2 | Hugging Face |
| Modelos de clasificacion TLINK basados en BERT | no disponible | no disponible | Clasificacion de relaciones temporales | variable | variable |

La comparativa se limita al modelo base y a enfoques clasicos de la tarea, ya que no se dispone de datos de rendimiento de este ajuste fino ni de alternativas concretas con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un ajuste fino especializado en una tarea muy concreta (clasificacion TLINK en cuatro clases); su uso fuera de ese dominio no esta validado.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que no se puede afirmar su calidad frente al modelo base ni frente a alternativas.
- Riesgo de alucinacion: al ser un modelo generativo que debe emitir una etiqueta entre cuatro, puede producir etiquetas fuera del conjunto o texto adicional si no se restringe la decodificacion.
- El autor indica que los datos originales y el texto clinico crudo no se redistribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- La licencia llama3.2 impone las condiciones de uso de la familia Llama 3.2, incluida la politica de uso aceptable de Meta; es necesario revisarlas antes de un uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del ajuste fino.
- El numero de descargas (41) y de likes (0) sugiere un uso muy limitado y poca validacion por parte de la comunidad.
- Al tratarse de texto clinico, cualquier uso en produccion exige revision humana y cumplimiento normativo de proteccion de datos de salud.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed42
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_training
- Dataset de generacion: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_gen_datasets
