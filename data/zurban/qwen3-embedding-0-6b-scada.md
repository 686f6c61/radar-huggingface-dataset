# Zurban/qwen3-embedding-0.6b-scada

## Resumen

Zurban/qwen3-embedding-0.6b-scada es un modelo de embeddings de frases (sentence-similarity) obtenido por ajuste fino supervisado de Qwen/Qwen3-Embedding-0.6B, el modelo de embeddings de 0,6 mil millones de parametros de la familia Qwen3. Lo desarrolla el usuario Zurban en el marco de la competicion White Circle Halo Competition (pista de post-entrenamiento ft-hf) y esta especializado en una tarea muy concreta: mapear familias de etiquetas SCADA de plantas solares y eolicas a un catalogo fijo de pares medida||equipo, ordenando el catalogo completo por similitud.

El problema que resuelve es la normalizacion semantica de nombres de etiquetas industriales, que suelen estar abreviados, en varios idiomas o escritos de forma inconsistente entre fabricantes. El modelo no genera texto: produce representaciones vectoriales que permiten recuperar la medida y el equipo estandar correspondientes a una etiqueta cruda. Es relevante porque demuestra que un modelo de embeddings de 0,6 B puede adaptarse con exito a un dominio tecnico muy especifico con un conjunto de datos relativamente pequeno (36.471 tripletas anonimizadas) y sin apenas recursos.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B); pooling del ultimo token |
| Parametros totales | 595.776.512 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (la model card menciona etiquetas "posiblemente en otro idioma", sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; libreria sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un encoder transformer de la familia Qwen3 orientado a embeddings de texto. El ajuste fino se realizo con la herramienta Halo (version 1.3.0) mediante el script `scripts/training/embedding.py` y la configuracion `examples/embedding/qwen3/embedding-qwen3-0.6b-scada.yaml`. La funcion de perdida es MNRL (Multiple Negatives Ranking Loss) con un unico negativo duro, pooling del ultimo token, tamano de lote 64 con el muestreador `no_duplicates` y tasa de aprendizaje 2e-5 con decaimiento coseno. El entrenamiento se ejecuto en una sola GPU RTX PRO 6000 y finalizo en el paso 819, cuando el muestreador agoto los lotes sin duplicados; el checkpoint publicado es el 800.

Los datos de entrenamiento son 36.471 tripletas anonimizadas del dataset Zurban/scada-tag-embedding-train. La evaluacion se realiza con Zurban/scada-tag-reader-eval. Segun la model card, la semilla no tiene efecto porque el muestreador se autoinicializa y el modelo no usa dropout. La tarea se formula como recuperacion sobre un catalogo fijo: la consulta es un texto de instruccion seguido del patron de la etiqueta y ejemplos, y los documentos son los pares medida||equipo escritos en texto (por ejemplo, "Active Power (inverter)"). El modelo ordena todo el catalogo y no puede abstenerse.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline sentence-similarity).
- Mapeo de etiquetas SCADA crudas a pares medida||equipo de un catalogo fijo mediante ranking del catalogo completo.
- Manejo de etiquetas abreviadas, con variaciones de formato y potencialmente en otros idiomas (segun la model card).
- Uso como modelo de recuperacion en pipelines de text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta abstenerse: siempre devuelve el par mejor puntuado del catalogo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente de embeddings.

## Casos de uso

- Normalizacion de etiquetas en plataformas SCADA: dada una etiqueta cruda de una planta solar o eolica, recuperar el par medida||equipo estandar para alimentar el modelo de datos y los cuadros de mando.
- Integracion de nuevas plantas en un sistema central: el modelo permite mapear automaticamente etiquetas de fabricantes distintos a un catalogo comun, reduciendo el trabajo manual de configuracion.
- Enriquecimiento de series temporales: al asociar cada etiqueta a una medida y un equipo canonicos, se habilitan analiticas agregadas entre plantas y fabricantes.
- Busqueda semantica sobre inventarios de etiquetas: indexar el catalogo como documentos y consultar con etiquetas crudas para localizar la medida y el equipo correspondientes.
- Preprocesamiento para pipelines de monitorizacion y mantenimiento: la salida del modelo sirve como clave de union para cruzar datos operativos con sistemas de gestion de activos.
- Despliegue como endpoint de embeddings: al ser compatible con text-embeddings-inference, puede servirse como servicio HTTP para que otras aplicaciones consulten el mapeo sin cargar el modelo localmente.
- Evaluacion y control de calidad de catalogos: detectar etiquetas que se mapean con baja confianza (aunque el modelo no pueda abstenerse, la puntuacion permite priorizar revision manual).

## Benchmarks y rendimiento

Recall@1 por etiqueta sobre 45 plantas fuera del split de entrenamiento, comparando el modelo base con el ajustado (ambos medidos en la imagen Halo):

| Conjunto | Familias totales (base → ajustado) | Patrones de etiqueta no vistos en entrenamiento (base → ajustado) |
|---|---|---|
| Solar | 0,062 → 0,913 | 0,025 → 0,725 |
| Eolica | 0,361 → 0,955 | 0,420 → 0,958 |

La model card indica ademas que la misma receta ejecutada en cuatro GPU distintas produjo resultados entre 0,725 y 0,753 en las etiquetas solares no vistas. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 595,8 M de parametros, en fp16 el peso ocupa aproximadamente 1,2 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000; para inferencia es suficiente cualquier GPU consumer moderna con al menos unos pocos GB de VRAM.
- Cabe en GPU consumer: si, dado el tamano del modelo; no se especifican modelos concretos en la informacion proporcionada.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el repo incluye el tag correspondiente y `endpoints_compatible`). No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zurban/qwen3-embedding-0.6b-scada | 595,8 M | no disponible | Etiquetas SCADA (solar/eolica) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B (aproximado) | no disponible | Embeddings generales | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de embeddings de ~0,5-1 B | no disponible | no disponible | Embeddings generales | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otras alternativas especializadas en el mismo dominio. Los resultados de recall@1 de la tabla de benchmarks corresponden a la comparacion base frente a ajustado.

## Limitaciones y advertencias

- El modelo no puede abstenerse: siempre devuelve el par medida||equipo mejor puntuado del catalogo, aunque la etiqueta de entrada no tenga correspondencia clara.
- Esta disenado para un catalogo fijo de pares medida||equipo; cambiar el catalogo requiere reindexar los documentos y puede degradar el rendimiento si las categorias difieren de las de entrenamiento.
- El rendimiento cae en patrones de etiqueta no vistos en entrenamiento: recall@1 de 0,725 en etiquetas solares no vistas frente a 0,913 en el conjunto completo.
- Los datos de entrenamiento son 36.471 tripletas anonimizadas de un dominio concreto (plantas solares y eolicas); no hay evidencia de generalizacion a otros dominios industriales.
- No se documentan sesgos conocidos, riesgos de alucinacion en generacion (no genera texto) ni limitaciones de idioma mas alla de la mencion generica a etiquetas en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B debe verificarse por separado; su licencia no se detalla en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se dispone de informacion sobre cuantizaciones, longitud de contexto ni latencia, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zurban/qwen3-embedding-0.6b-scada
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Zurban/scada-tag-embedding-train
- Dataset de evaluacion: https://huggingface.co/datasets/Zurban/scada-tag-reader-eval
- Entrada puntuada de la competicion (modelo relacionado): https://huggingface.co/Zurban/qwen3.5-4b-scada-tag-reader
