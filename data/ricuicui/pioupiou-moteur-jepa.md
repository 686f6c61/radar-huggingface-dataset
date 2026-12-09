# Ricuicui/pioupiou-moteur-jepa

## Resumen

Pioupiou moteur JEPA es un motor de inferencia escrito en Rust para codificadores de texto basados en la arquitectura JEPA (Joint Embedding Predictive Architecture), disenado para ejecutarse exclusivamente en CPU. Lo desarrolla el autor independiente Ricuicui y se distribuye bajo licencia MIT. No se trata de un modelo entrenado, sino de la infraestructura de ejecucion: los pesos reales se cargan como ficheros GGUF que el motor interpreta.

El repositorio de Hugging Face no contiene ningun modelo entrenado publicado; la propia model card indica explicitamente que "no trained model is published here yet" y que los modelos Pioupiou no estan incluidos. Por tanto, la ficha describe el motor y su formato de despliegue, no un conjunto de pesos concreto con parametros o contexto definidos.

Su relevancia actual reside en la propuesta de servir embeddings y reranking en CPU con un servidor compatible con la API de OpenAI y un rendimiento declarado de unas 12 microsegundos por frase en un nucleo y 390.000 frases por segundo en 12 nucleos sobre Apple silicon. Esto lo situa como alternativa a motores de embeddings acelerados por GPU en escenarios donde el coste energetico o la disponibilidad de hardware son limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) para codificadores de texto |
| Parametros totales | no disponible (no se publican pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q4_0 |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El motor implementa la inferencia de codificadores de texto JEPA, una familia de arquitecturas que aprenden representaciones prediciendo embeddings en un espacio latente en lugar de reconstruir la entrada token a token. El motor esta escrito en Rust y opera unicamente sobre CPU, sin dependencia de CUDA ni de aceleradores dedicados. Soporta tensores en F32, F16, BF16, Q8_0 y Q4_0, lo que permite ajustar el equilibrio entre precision y consumo de memoria.

No se dispone de informacion sobre el entrenamiento de los modelos que el motor esta pensado para ejecutar: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card tampoco documenta innovaciones de decodificacion especulativa ni atencion lineal. La aportacion tecnica declarada es el propio motor: una API C estable (jepa.h), bindings de Python, herramienta de linea de comandos y un servidor compatible con los endpoints de OpenAI.

## Capacidades

- Generacion de embeddings de texto mediante el endpoint `/v1/embeddings`.
- Reranking de documentos mediante `/v1/rerank`.
- Busqueda semantica mediante `/v1/search`.
- Prediccion en el espacio latente JEPA mediante `/v1/jepa/predict`.
- Exposicion de metricas en `/metrics` para monitorizacion.
- Interfaz de linea de comandos para procesamiento por lotes.
- API C estable para integracion en otros lenguajes.
- Bindings de Python para uso desde ecosistema cientifico.
- Soporte de cuantizacion en cinco formatos de tensor.
- Idiomas declarados: frances e ingles.

## Casos de uso

- Servicio de embeddings en CPU para busqueda semantica: el motor expone `/v1/embeddings` compatible con OpenAI, lo que permite sustituir un backend basado en GPU por uno de CPU sin cambiar el codigo cliente, con 390.000 frases por segundo en 12 nucleos.
- Reranking en pipelines de recuperacion aumentada (RAG): el endpoint `/v1/rerank` permite reordenar candidatos recuperados por un buscador vectorial, ejecutandose en el mismo host que la base de datos sin necesidad de GPU.
- Despliegue en entornos sin acelerador: al funcionar solo en CPU, es adecuado para servidores de bajo coste, contenedores sin acceso a CUDA o dispositivos edge donde no hay GPU disponible.
- Procesamiento por lotes de corpus en frances e ingles: la herramienta de linea de comandos permite generar embeddings de grandes volumenes de documentos en un solo paso, con cuantizacion Q8_0 o Q4_0 para reducir memoria.
- Integracion en aplicaciones Rust nativas: la API C estable (`jepa.h`) y el propio motor en Rust permiten enlazar la inferencia dentro de servicios escritos en Rust o C sin capas intermedias.
- Busqueda semantica multilingue fr-en: con idiomas declarados frances e ingles, el motor puede servir un indice de busqueda comun para documentacion bilingue.
- Experimentacion en Python: los bindings permiten usar el motor desde notebooks o scripts sin levantar el servidor, util para evaluar codificadores JEPA en tareas de similitud semantica.

## Benchmarks y rendimiento

La model card solo declara metricas de rendimiento del motor, no de calidad de modelos:

| Metrica | Valor declarado |
|---|---|
| Latencia por frase (1 nucleo) | ~12 microsegundos |
| Throughput (12 nucleos, Apple silicon) | 390.000 frases por segundo |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni metricas de recuperacion como MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el motor funciona exclusivamente en CPU y memoria RAM del sistema.
- GPU recomendadas: no aplica; no se documenta soporte de GPU.
- Cabe en CPU consumer: si, al no requerir acelerador; el consumo de RAM dependera del tamano del fichero GGUF y del formato de tensor (Q4_0 es el mas compacto).
- Opciones de despliegue: servidor HTTP propio compatible con OpenAI, herramienta de linea de comandos, API C (`jepa.h`) y bindings de Python.
- Latencia y throughput: ~12 microsegundos por frase en un nucleo y 390.000 frases por segundo en 12 nucleos sobre Apple silicon, segun el autor.
- No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ya que el motor es propio.

## Comparativa con modelos similares

| Motor | Tipo | Aceleracion | Formatos | Licencia | Estado |
|---|---|---|---|---|---|
| Pioupiou moteur JEPA | Inferencia de codificadores JEPA | Solo CPU | GGUF (F32, F16, BF16, Q8_0, Q4_0) | MIT | Motor publicado, sin pesos |
| llama.cpp | Inferencia LLM y embeddings | CPU y GPU | GGUF | MIT | Maduro, amplio ecosistema |
| ONNX Runtime | Inferencia generica | CPU y GPU | ONNX | MIT | Maduro, soporte amplio |
| Text Embeddings Inference (Hugging Face) | Servidor de embeddings y reranking | CPU y GPU | safetensors, ONNX | Apache 2.0 | Maduro, compatible con OpenAI |

La comparativa es estructural: no existen pesos Pioupiou publicados, por lo que no es posible comparar calidad de embeddings ni parametros frente a alternativas.

## Limitaciones y advertencias

- No hay ningun modelo entrenado publicado en el repositorio; el motor no es utilizable sin pesos GGUF compatibles que el usuario debe obtener por su cuenta.
- No se documentan parametros, longitud de contexto ni calidad de representacion, lo que impide evaluar su idoneidad frente a codificadores establecidos.
- La cuantizacion Q4_0 y Q8_0 puede degradar la calidad de los embeddings; no se publican evaluaciones de esta degradacion.
- Solo se declaran frances e ingles como idiomas; el rendimiento en castellano no esta documentado.
- El rendimiento declarado se midio en Apple silicon; no se aportan cifras para x86 ni para ARM de servidor.
- La licencia MIT permite uso comercial, pero al no haber pesos publicados no se puede verificar la licencia de los modelos que el motor ejecute.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Ricuicui/pioupiou-moteur-jepa
- Codigo fuente: https://github.com/ricuicui/pioupiou-moteur-jepa
- Sitio web: https://ricuicui.com/modeles/pioupiou-moteur-jepa
