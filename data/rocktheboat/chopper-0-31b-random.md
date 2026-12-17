# RockTheBoat/chopper-0.31B-random

## Resumen

Chopper 0.31B reproduction · random es un modelo de tipo reranker y compresor de contexto publicado por el usuario RockTheBoat en Hugging Face. Se trata de una reproduccion independiente del modelo Chopper 0.31B de wiiiktor, realizada como parte de un estudio sobre solapamiento entre entrenamiento y evaluacion (contaminacion de benchmarks). La variante "random" actua como control: aplica un recorte aleatorio de ejemplos emparejado con el conjunto de entrenamiento recortado del modelo original, de modo que sirve para medir cuanto del rendimiento observado proviene realmente del entrenamiento y cuanto de la coincidencia con los datos de evaluacion.

El modelo parte de la base jhu-clsp/mmBERT-base, un encoder multilingue tipo BERT, y se ha afinado con la libreria chopper-rag sobre el dataset wiiiktor/chopper_demo. El nombre indica aproximadamente 0.31 mil millones de parametros (310M). El repositorio ocupa 0.6 GB y los pesos estan en formato safetensors. Su relevancia es metodologica: permite auditar si los resultados de rerankers de contexto comprimido estan inflados por contaminacion en tareas como WikipediaRerankingMultilingual.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline de inferencia en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de jhu-clsp/mmBERT-base) |
| Parametros totales | ~0.31B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder multilingue basado en la arquitectura BERT, y se especializa como reranker con capacidad de compresion de contexto mediante la libreria chopper-rag. La tarea principal es puntuar y seleccionar fragmentos relevantes de un contexto dado, reduciendo el texto que se pasa a un modelo generador posterior.

El entrenamiento sigue una receta de tres etapas con batch global de cuatro, segun la documentacion del repositorio de reproduccion. La etapa final proceso 86,852 ejemplos. La variante "random" aplica un recorte aleatorio emparejado con el conjunto de entrenamiento recortado del modelo original, actuando como control experimental. El autor advierte que pueden quedar ejemplos marcados (flagged) y que la cobertura de la auditoria de contaminacion es parcial: se centra en WikipediaRerankingMultilingual y puede haber solapamiento no detectado en otras tareas. El archivo manifest.json del repositorio recoge la revision de origen, los ajustes de filtrado y las sumas de comprobacion.

## Capacidades

- Reranking de fragmentos de contexto: puntua y ordena pasajes segun su relevancia para una consulta.
- Compresion de contexto: selecciona un subconjunto reducido de fragmentos para alimentar a un modelo generador, reduciendo tokens de entrada.
- Procesamiento multilingue: al derivar de mmBERT-base, cabe esperar soporte multilingue, aunque no se detalla en la informacion disponible.
- Integracion en pipelines RAG: pensado para arquitecturas de recuperacion aumentada (retrieval-augmented generation).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de contaminacion de benchmarks: el modelo sirve como control para comparar el rendimiento del Chopper original frente a una version con recorte aleatorio, permitiendo estimar cuanto del resultado en WikipediaRerankingMultilingual se debe a solapamiento con el entrenamiento.
- Compresion de contexto en pipelines RAG: dado un conjunto de documentos recuperados, el reranker selecciona los fragmentos mas relevantes antes de pasarlos al LLM generador, reduciendo coste y latencia de inferencia.
- Busqueda documental multilingue: al estar basado en mmBERT, puede emplearse para reordenar resultados de busqueda en varios idiomas, aunque la cobertura linguistica no esta documentada explicitamente.
- Filtrado previo en sistemas de preguntas y respuestas: elimina pasajes irrelevantes de un contexto largo para mejorar la precision de la respuesta final.
- Evaluacion de recetas de entrenamiento: investigadores pueden reproducir la receta de tres etapas y comparar variantes (con y sin recorte aleatorio) para estudiar el efecto del filtrado de datos.
- Prototipado de rerankers ligeros: con ~0.31B parametros, es viable desplegarlo en entornos con recursos limitados para experimentar con compresion de contexto antes de adoptar modelos mayores.
- Analisis de sesgo de seleccion en datasets: la comparacion entre el modelo original y el control aleatorio permite estudiar como el filtrado de ejemplos afecta al rendimiento en tareas de reranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0.31B parametros en precision completa (fp32) rondaria 1.2-1.3 GB, y en fp16/bf16 alrededor de 0.6-0.7 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: la model card indica instalar la libreria chopper-rag y cargar el modelo con `Chopper.from_pretrained(repo="RockTheBoat/chopper-0.31B-random", variant="base")`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RockTheBoat/chopper-0.31B-random | ~0.31B | No disponible | No disponible | Hugging Face |
| wiiiktor/chopper-0.31B (original) | ~0.31B | No disponible | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base (base) | ~0.31B (encoder) | No disponible | No disponible | Hugging Face |

El modelo original de wiiiktor es la referencia directa: misma arquitectura base y misma tarea, pero sin el recorte aleatorio de control. mmBERT-base es el modelo base sin afinado para reranking. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Es un modelo de control experimental: su proposito es servir de referencia en un estudio de contaminacion, no como reranker de produccion.
- El autor advierte que pueden quedar ejemplos marcados (flagged) en el conjunto de entrenamiento.
- La auditoria de contaminacion es parcial: se centra en WikipediaRerankingMultilingual y puede haber solapamiento no detectado en otras tareas.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Idiomas soportados no documentados, aunque la base mmBERT es multilingue.
- Longitud de contexto no disponible.
- Riesgo de alucinacion no aplicable directamente (es un reranker, no un generador), pero si puede seleccionar fragmentos irrelevantes o sesgados.
- No se documentan sesgos conocidos ni restricciones especificas de uso.
- La documentacion es minima y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/chopper-0.31B-random
- Modelo original Chopper 0.31B: https://huggingface.co/wiiiktor/chopper-0.31B
- Auditoria de contaminacion: https://github.com/adamo1139/exploratory_contamination_check
- Receta de entrenamiento (reproduccion): https://github.com/adamo1139/chopper_demo_reproduction/blob/ddp-training/chains/DDP.md
- Dataset: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
