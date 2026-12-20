# rrivera1849/LUAR-CRUD

## Resumen

LUAR-CRUD es un modelo de extraccion de caracteristicas basado en LUAR (Learning Unsupervised Author Representations), disenado para generar embeddings de estilo de autor a partir de textos. Lo desarrolla rrivera1849 y se distribuye bajo licencia Apache 2.0 en Hugging Face. Su proposito principal es la atribucion y verificacion de autoria: dado un conjunto de documentos de un autor, produce un vector de 512 dimensiones que representa su estilo de escritura.

El modelo se entrena de forma no supervisada sobre un submuestreo del Pushshift Reddit Dataset, con 5 millones de usuarios y comentarios publicados entre enero de 2015 y octubre de 2019 por autores con al menos 100 comentarios en ese periodo. Con aproximadamente 82,5 millones de parametros, su tamano es contenido para la tarea, y el repositorio ocupa unos 0,7 GB. La salida es un embedding de 512 dimensiones que puede compararse mediante similitud coseno para determinar si dos conjuntos de textos pertenecen al mismo autor.

Es relevante porque aborda la estilometria y la atribucion de autoria con una arquitectura especifica (LUAR) que agrega informacion de multiples documentos de un mismo autor en un unico episodio, en lugar de tratar cada texto de forma aislada. El modelo requiere codigo personalizado (`trust_remote_code`) y esta pensado para extraccion de caracteristicas, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LUAR (transformer con agregacion de episodios de multiples documentos; codigo personalizado) |
| Parametros totales | 82.512.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por documento (max_length en los ejemplos); episodios de hasta 16 documentos por autor en los ejemplos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

LUAR es un modelo de representacion de estilo de autor que opera sobre episodios: cada episodio agrupa varios documentos presuntamente escritos por un mismo autor. El modelo procesa cada documento con un transformer y agrega las representaciones a nivel de episodio para producir un unico vector de 512 dimensiones por autor. La implementacion incluye atencion entre documentos del episodio, de modo que la salida depende del conjunto y no solo de un texto individual. El modelo expone las atenciones del transformer cuando se solicita `output_attentions=True`.

El entrenamiento es no supervisado y se realizo sobre un submuestreo del Pushshift Reddit Dataset (5 millones de usuarios, comentarios de enero de 2015 a octubre de 2019, autores con al menos 100 comentarios). No se dispone en la informacion proporcionada de datos sobre numero exacto de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO. La innovacion tecnica destacable es el enfoque de episodios multi-documento para capturar el estilo de un autor de forma agregada, frente a enfoques que embeben cada texto por separado.

## Capacidades

- Extraccion de embeddings de estilo de autor (vectores de 512 dimensiones) a partir de uno o varios documentos por episodio.
- Atribucion de autoria: comparar la similitud coseno entre embeddings para asignar textos a un autor.
- Verificacion de autoria: determinar si dos conjuntos de textos provienen del mismo autor.
- Analisis estilometrico: representaciones de estilo independientes del contenido.
- Procesamiento por lotes de multiples autores y multiples documentos por autor.
- Exposicion de mapas de atencion del transformer (`output_attentions=True`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Verificacion de autoria en foros y redes sociales: agrupar comentarios de un usuario en un episodio y comparar su embedding con el de textos sospechosos mediante similitud coseno para estimar si el mismo autor escribio ambos conjuntos.
- Deteccion de cuentas sockpuppet o suplantacion: generar embeddings de estilo de varias cuentas y buscar pares con alta similitud para priorizar revisiones manuales.
- Analisis forense de documentos: comparar el estilo de textos anonimos con el de autores conocidos en un corpus de referencia, usando el embedding de 512 dimensiones como huella estilometrica.
- Investigacion en estilometria: usar las representaciones de LUAR como features para entrenar clasificadores supervisados de autoria o para estudios comparativos de tecnicas de atribucion.
- Moderacion de contenido y trazabilidad: vincular contenido publicado por distintas cuentas cuando el estilo es consistente, como senal auxiliar en investigaciones de abuso.
- Construccion de pipelines de atribucion por lotes: el modelo admite procesamiento por lotes con `batch_size` y `episode_length` configurables, adecuado para procesar grandes volumenes de documentos en tareas de analisis offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 82,5 millones de parametros en precision completa el peso ronda los 330 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa CUDA si esta disponible y CPU en caso contrario.
- Cabe en GPU de consumo: si, por el tamano del modelo (82,5 M de parametros).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `torch` y `einops`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de atribucion de autoria o estilometria (parametros, contexto, rendimiento o licencia). No disponible.

## Limitaciones y advertencias

- El modelo esta entrenado y orientado a ingles; no hay soporte declarado para otros idiomas.
- La similitud coseno entre embeddings es una medida de similitud, no una probabilidad calibrada; no debe interpretarse como probabilidad de misma autoria sin calibracion adicional.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado; la model card recomienda revisar la revision fijada antes de habilitarlo.
- El entrenamiento se basa en un submuestreo de Reddit (2015-2019), por lo que puede heredar sesgos de esa plataforma y de esa ventana temporal.
- La longitud por documento esta limitada a 512 tokens en los ejemplos; los textos mas largos se truncan.
- No es un modelo generativo: no sirve para generacion de texto, razonamiento ni tool calling.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real en tareas de atribucion no esta cuantificado aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/LUAR-CRUD
- Paper LUAR (EMNLP 2021): https://aclanthology.org/2021.emnlp-main.70.pdf
- Repositorio de entrenamiento y evaluacion: https://github.com/llnl/luar
- Pagina del proyecto con paper, recursos y BibTeX: https://rrivera1849.github.io/research/luar/
