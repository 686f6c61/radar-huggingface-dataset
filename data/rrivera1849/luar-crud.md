# rrivera1849/LUAR-CRUD

## Resumen

LUAR-CRUD es un modelo de extraccion de caracteristicas basado en la arquitectura LUAR (Learning Universal Author Representations), disenado especificamente para la representacion de estilo de autor y la atribucion de autoria. Lo desarrolla el usuario rrivera1849, vinculado al repositorio de investigacion del Lawrence Livermore National Laboratory (LLNL), y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos de lenguaje generativos, su proposito es transformar una coleccion de documentos de un mismo autor en un vector de estilo de 512 dimensiones que captura su huella estilometrica.

El modelo se entreno sobre una submuestra del Pushshift Reddit Dataset con 5 millones de usuarios, usando comentarios publicados entre enero de 2015 y octubre de 2019 por autores con al menos 100 comentarios en ese periodo. Con 82.512.128 parametros, es un transformer compacto que procesa "episodios" (conjuntos de textos de un mismo autor) y devuelve un embedding agregado de dimension 512. Su relevancia actual radica en que ofrece una solucion lista para usar en tareas de atribucion de autoria, verificacion de autor y analisis estilometrico, problemas con aplicaciones en forense digital, deteccion de fraude y moderacion de contenido.

Aunque la model card menciona la variante LUAR-CRUD, los ejemplos de codigo de la propia model card referencian tambien el modelo LUAR-MUD, por lo que conviene revisar el repositorio para confirmar el checkpoint exacto. El modelo requiere `trust_remote_code=True` para cargar la arquitectura personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado (LUAR) con atencion sobre episodios de documentos |
| Parametros totales | 82.512.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos usan `max_length=32` por documento y episodios de 16 documentos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

LUAR es una arquitectura de transformer disenada para agregar multiples documentos de un mismo autor en un unico embedding de estilo. El modelo recibe un tensor tridimensional de forma `(batch_size, episode_length, max_token_length)`: cada elemento del batch es un episodio compuesto por varios textos del mismo autor, y la atencion se aplica tanto dentro de cada documento como entre documentos del episodio. La salida es un vector de 512 dimensiones por episodio, que representa el estilo del autor. El modelo expone ademas las matrices de atencion del transformer cuando se solicita `output_attentions=True`.

El entrenamiento se realizo sobre una submuestra de 5 millones de usuarios del Pushshift Reddit Dataset, con comentarios de enero de 2015 a octubre de 2019 y un minimo de 100 comentarios por autor. El objetivo de entrenamiento es de tipo contrastivo a nivel de autor: los episodios del mismo autor deben producir embeddings cercanos, mientras que los de autores distintos deben separarse. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de lo indicado. La innovacion principal es el mecanismo de agregacion a nivel de episodio, que permite obtener una representacion robusta de estilo a partir de varios textos cortos, algo que los modelos de embeddings de texto convencionales no ofrecen de forma nativa.

## Capacidades

- Extraccion de embeddings de estilo de autor de 512 dimensiones a partir de episodios de varios documentos.
- Atribucion de autoria: identificar al autor mas probable de un texto comparando su embedding con los de autores conocidos.
- Verificacion de autoria: determinar si dos conjuntos de textos pertenecen al mismo autor.
- Estilometria: analisis cuantitativo de caracteristicas de estilo de escritura.
- Procesamiento por lotes de episodios con formas tensoriales `(batch_size, episode_length, max_token_length)`.
- Exposicion de matrices de atencion para interpretabilidad (`output_attentions=True`).
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Forense digital y peritaje de documentos: dado un texto anonimo y un conjunto de textos atribuidos a un sospechoso, se generan los embeddings de ambos episodios y se calcula la similitud coseno para estimar la probabilidad de autoria. Es adecuado porque el modelo fue entrenado especificamente para separar estilos de autor.
- Deteccion de fraude en comunicaciones: en entornos donde un atacante suplanta a un empleado o cliente, se comparan los embeddings de los mensajes sospechosos con los historicos del usuario legitimo para detectar desviaciones de estilo.
- Moderacion de contenido y deteccion de cuentas coordinadas: agrupando embeddings de comentarios de multiples cuentas se pueden identificar clusters de estilo que sugieran operaciones de astroturfing o cuentas sockpuppet.
- Analisis academico en humanidades digitales: investigacion sobre evolucion estilistica de autores a lo largo del tiempo, comparando embeddings de episodios de distintas epocas.
- Verificacion de originalidad en publicaciones: detectar si un manuscrito o articulo mantiene un estilo consistente con el historial del autor declarado o si presenta secciones con estilo divergente.
- Sistemas de recomendacion basados en estilo: agrupar usuarios por similitud estilistica para sugerir comunidades o contenidos afines, usando los embeddings de 512 dimensiones como features en un pipeline de clustering.
- Clasificacion de autor en corpus Reddit o foros: el entrenamiento sobre Pushshift Reddit lo hace especialmente adecuado para datos de foros con textos cortos y multiples comentarios por autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 para los 82,5 millones de parametros, mas memoria para activaciones y tensores de entrada; en la practica, menos de 1-2 GB en GPU para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y no tiene pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo de la model card usa lotes de 32 autores x 16 documentos con `max_length=512`, lo que sugiere que el throughput es alto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUAR-CRUD | 82,5 M | por documento (ejemplos con 32 tokens) y episodios de 16 documentos | Embeddings de estilo de autor | Apache 2.0 | Hugging Face (transformers) |
| LUAR-MUD | no disponible en la informacion | no disponible | Embeddings de estilo de autor | no disponible | Hugging Face (mismo autor) |
| Modelos de embeddings de texto genericos (p. ej. sentence-transformers) | variable | variable | Embeddings semanticos | variable | Hugging Face |
| Clasificadores estilometricos clasicos (p. ej. basados en n-gramas) | no aplica | no aplica | Atribucion de autoria | variable | Implementaciones academicas |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y sobre datos de Reddit (2015-2019): el rendimiento puede degradarse en otros dominios (correo, literatura, codigo) o en otros idiomas.
- Sesgo de dominio: el estilo de Reddit no representa necesariamente el de otros generos textuales; conviene validar en el dominio objetivo antes de usarlo en produccion.
- Riesgo de falsos positivos en atribucion: la similitud entre embeddings no implica causalidad ni pruebas concluyentes; en contextos forenses debe usarse como evidencia complementaria.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; auditar el codigo antes de desplegarlo en entornos sensibles.
- La model card mezcla referencias a LUAR-CRUD y LUAR-MUD en los ejemplos, lo que puede generar confusion sobre el checkpoint exacto a cargar.
- No es un modelo generativo: no puede usarse para chat, generacion de texto ni tareas de razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (Pushshift Reddit) tiene sus propias condiciones de uso que deben revisarse por separado.
- No se documentan tecnicas de cuantizacion ni versiones GGUF, por lo que el despliegue en entornos sin PyTorch/transformers no esta soportado de forma oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/LUAR-CRUD
- Paper LUAR (EMNLP 2021): https://aclanthology.org/2021.emnlp-main.70.pdf
- Repositorio de entrenamiento y evaluacion LUAR (LLNL): https://github.com/llnl/luar
