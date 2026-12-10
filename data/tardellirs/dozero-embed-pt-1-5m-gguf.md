# tardellirs/DoZero-Embed-PT-1.5M-GGUF

## Resumen

DoZero-Embed-PT-1.5M-GGUF es la version en formato GGUF del modelo de embeddings DoZero-Embed-PT-1.5M, desarrollado por el usuario tardellirs. Se trata de un modelo de representacion de frases (sentence-similarity) entrenado desde cero especificamente para portugues, con un tamano de 3.033.984 parametros y una unica vista de vector unico mediante mean pooling. Su proposito es generar embeddings densos para tareas de similitud semantica y busqueda en portugues, empaquetados para su uso con llama.cpp.

La relevancia de esta publicacion radica en dos factores. Por un lado, es un modelo diminuto (del orden de 1,5 millones de parametros en su vista principal, segun la nomenclatura del autor) orientado a un idioma concreto, lo que lo hace atractivo para despliegues con recursos muy limitados. Por otro, emplea una arquitectura propia denominada `dozero` que no esta integrada en el llama.cpp upstream, de modo que requiere una version parcheada del runtime para cargarse.

El modelo se distribuye bajo licencia Apache-2.0, solo soporta portugues y esta pensado para inferencia local o servidores OpenAI-compatibles mediante llama-server. La model card advierte que la mejor calidad de busqueda se obtiene con la vista multi-vector (MaxSim), que no esta incluida en estos ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dozero (arquitectura propia, no integrada en llama.cpp upstream); encoder para embeddings con mean pooling |
| Parametros totales | 3.033.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun los ejemplos de uso con `-c 8192`) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings entrenado desde cero para portugues, con una arquitectura denominada `dozero` que el autor documenta en el paper arXiv:2612.13444. La vista incluida en estos GGUF es la de vector unico, que aplica mean pooling sobre las representaciones del encoder para producir un embedding normalizado por pasaje. El modelo base es tardellirs/DoZero-Embed-PT-1.5M, y esta version GGUF es una conversion cuantizada del mismo.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si indica que la tokenizacion de los ficheros GGUF incorpora un pequeno mapa de normalizacion (reglas de comillas y espacios Unicode) que replica el tokenizador de Hugging Face en 1.018 de 1.020 textos de prueba, con dos excepciones: la `İ` turca con punto y una secuencia de 300 caracteres de una misma letra. La fidelidad numerica respecto a PyTorch es de 0,999998 en F16 y 0,99981 en Q8_0 segun la similitud coseno reportada.

## Capacidades

- Generacion de embeddings de frases en portugues para tareas de similitud semantica.
- Representacion de vector unico mediante mean pooling, con normalizacion L2 configurable (`--embd-normalize 2`).
- Extraccion de caracteristicas (feature-extraction) por pasaje, con soporte de lotes grandes (`-b 8192`, `-ub 8192`).
- Servicio de endpoint compatible con OpenAI `/v1/embeddings` mediante `llama-server --embeddings`.
- Procesamiento de textos de hasta 8192 tokens de contexto.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un modelo de embeddings.
- Capacidad multilingue limitada al portugues.

## Casos de uso

- Busqueda semantica en corpus portugues: el modelo genera embeddings normalizados por pasaje que pueden indexarse en una base vectorial para recuperacion densa; su contexto de 8192 tokens permite indexar fragmentos largos sin truncar.
- Deduplicacion de documentos en portugues: comparando la similitud coseno entre embeddings de vector unico se pueden detectar parrafos casi identicos en pipelines de limpieza de datos.
- Clasificacion de textos por similitud a prototipos: calculando el embedding de un texto y comparandolo con embeddings de referencia de cada clase, sin necesidad de entrenar un clasificador adicional.
- Agrupamiento (clustering) de tickets o resenas en portugues: los embeddings sirven como entrada a algoritmos de clustering para agrupar consultas de soporte por tematica.
- Filtrado previo en sistemas RAG en portugues: como primera etapa de recuperacion de bajo coste antes de un re-ranking mas caro, aprovechando su velocidad de aproximadamente 400 pasajes por segundo en 4 vCPU.
- Despliegue en entornos con recursos minimos: al ocupar 3,6 MB en Q8_0 y 6,5 MB en F16, puede ejecutarse en contenedores pequenos o dispositivos de borde para tareas de embeddings en portugues.
- Generacion de caracteristicas para modelos downstream: los embeddings pueden alimentar clasificadores ligeros o modelos de similitud en aplicaciones de moderacion o recomendacion de contenido en portugues.

## Benchmarks y rendimiento

La model card reporta un resultado de calidad y varias metricas de velocidad, pero no una bateria completa de benchmarks estandar.

| Metrica | Resultado |
|---|---|
| MTEB-BR (vista de vector unico) | 46,0 |
| Similitud coseno vs. PyTorch (F16) | 0,999998 |
| Similitud coseno vs. PyTorch (Q8_0) | 0,99981 |
| Throughput en 4 vCPU AMD EPYC 7B12 (4 contextos, batch 1) | ~400 pasajes/s (~130 tokens cada uno) |
| Throughput PyTorch v1.1 (batches de 32, encoder puro) | 345 pasajes/s |
| Throughput via sentence-transformers (benchmark uniforme) | 390 pasajes/s |
| Fidelidad del tokenizador vs. Hugging Face | 1.018 de 1.020 textos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o generacion, ya que el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion; los ficheros ocupan 6,5 MB (F16) y 3,6 MB (Q8_0), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera; el modelo es lo bastante pequeno para ejecutarse en CPU. Una RTX 4090, A100 o H100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos pocos cientos de MB libres, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp parcheado (obligatorio, ya que la arquitectura `dozero` no esta en upstream), con `llama-embedding` para extraccion por lotes o `llama-server --embeddings` para un endpoint OpenAI-compatible. Ollama y LM Studio no pueden cargar estos ficheros con sus builds estandar.
- Latencia y throughput: aproximadamente 400 pasajes por segundo en 4 vCPU AMD EPYC 7B12 con 4 contextos de un solo hilo y batch 1, para pasajes de unos 130 tokens. La cuantizacion reduce el tamano del fichero pero no acelera la inferencia segun la model card.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de embeddings en portugues (parametros, contexto, rendimiento y licencia). La model card unicamente compara el modelo consigo mismo en su variante PyTorch y con la vista multi-vector MaxSim del mismo proyecto, sin ofrecer cifras de terceros.

| Modelo | Parametros | Contexto | MTEB-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-1.5M-GGUF | 3.033.984 | 8192 | 46,0 (vector unico) | Apache-2.0 | GGUF, requiere llama.cpp parcheado |
| Alternativas de embeddings en portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere una version parcheada de llama.cpp: las builds estandar, Ollama y LM Studio no pueden cargar la arquitectura `dozero`.
- Solo soporta portugues; no esta entrenado ni evaluado para otros idiomas.
- Es un modelo de embeddings, no de generacion: no produce texto, no razona y no soporta tool calling ni agentes.
- La vista incluida es la de vector unico (mean pooling); la vista multi-vector MaxSim, recomendada por el autor para la mejor calidad de busqueda, no esta en estos ficheros.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion; conviene validar umbrales en el dominio concreto.
- El tokenizador replica el de Hugging Face en 1.018 de 1.020 textos de prueba, con dos excepciones conocidas (la `İ` turca y secuencias largas de un mismo caracter), lo que puede introducir diferencias menores en casos limite.
- La cuantizacion Q8_0 reduce la fidelidad respecto a PyTorch a 0,99981 de similitud coseno; para maxima fidelidad debe usarse F16.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- El modelo tiene muy pocas descargas y likes (193 y 1 en el momento de la consulta), por lo que su validacion en produccion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M-GGUF
- Modelo base: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Paper: https://arxiv.org/abs/2612.13444
- Repositorio con el parche GGUF: https://github.com/tardellirs/dozero-embed/tree/main/gguf
- Repositorio del paquete dozero: https://github.com/tardellirs/dozero-embed
- llama.cpp: https://github.com/ggml-org/llama.cpp
