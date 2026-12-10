# SadikNawazAI/sadik-ai-ollama-nomic-embed-v1.5

## Resumen

Sadik AI Ollama Pack - Nomic Embed Text v1.5 es un repositorio que redistribuye el modelo de embeddings Nomic Embed Text v1.5, desarrollado originalmente por Nomic AI, en formato GGUF listo para su uso con Ollama, llama.cpp y LM Studio. El autor del repositorio, Sadik Nawaz, no ha entrenado, ajustado ni recuantizado el modelo: se limita a republicar el mismo blob GGUF que distribuye el proyecto Ollama bajo la etiqueta `nomic-embed-text:latest`, acompanado de un Modelfile, la licencia y un fichero de sumas de verificacion. El SHA-256 del fichero se documenta explicitamente para verificar la integridad.

El modelo resuelve el problema de generar representaciones vectoriales densas para busqueda semantica, clustering, clasificacion y generacion aumentada por recuperacion (RAG). Con 136,73 millones de parametros y una dimension de embedding de 768, es un modelo compacto pensado para ejecutarse en CPU o en GPU de gama baja. Su contexto nativo de entrenamiento es de 2.048 tokens, aunque la configuracion de Ollama lo amplia a 8.192 mediante escalado rotatorio.

Es relevante ahora porque empaqueta un modelo de embeddings ampliamente utilizado en un formato portable y verificable, lo que simplifica su despliegue en entornos locales y pipelines de RAG sin depender de infraestructura en la nube. No obstante, conviene subrayar que no es un modelo conversacional: no admite instrucciones ni genera texto, solo vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nomic BERT |
| Parametros totales | 136.727.040 (136,73 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens nativo; Ollama configura num_ctx 8.192 |
| Tipos de cuantizacion | F16 (unico fichero incluido) |
| Idiomas soportados | en (ingles; otros idiomas funcionan de forma desigual) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `nomic-embed-text-v1.5-f16.gguf`, 274.290.656 bytes) |
| Dimension de embedding | 768 |
| Tamano del repositorio | 0,3 GB |
| Modelo base | nomic-ai/nomic-embed-text-v1.5 |

## Arquitectura y entrenamiento

La arquitectura es Nomic BERT, un transformer encoder derivado de BERT con 136,73 millones de parametros y un tamano de hidden/embedding de 768. El modelo produce un unico vector por entrada mediante pooling (la model card cita `--pooling mean` en llama.cpp). Se trata de un modelo de extraccion de caracteristicas, no generativo: no dispone de cabeza de lenguaje ni de mecanismo de decodificacion.

No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio redistribuido tampoco detalla innovaciones de entrenamiento. El autor del repack declara explicitamente que no realizo entrenamiento, fine-tuning, pruning, merging ni recuantizacion; el fichero GGUF es byte a byte identico al que sirve Ollama. El modelo base emplea prefijos de tarea (`search_query: `, `search_document: `, `clustering: `, `classification: `) que deben anteponerse al texto para obtener la calidad de recuperacion esperada.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para busqueda semantica y recuperacion.
- Soporte de truncamiento Matryoshka de 64 a 768 dimensiones, siempre que se renormalice el vector acortado.
- Prefijos de tarea para condicionar el embedding segun el uso (query, documento, clustering, clasificacion).
- Compatibilidad con la API `/api/embed` de Ollama y con `llama-embedding` de llama.cpp.
- Carga en LM Studio mediante la vista de embeddings (ruta no ejecutada en la maquina de prueba del autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generacion de texto, vision, audio ni modo thinking.
- Capacidad multilingue limitada: entrenamiento centrado en ingles.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar los documentos con el prefijo `search_document: ` y las consultas con `search_query: `, almacenar los vectores de 768 dimensiones en una base vectorial y recuperar por similitud coseno. El modelo cabe en CPU, lo que abarata el indexado masivo.
- Generacion aumentada por recuperacion (RAG): usar el modelo para embeber fragmentos de conocimiento y consultas de usuario, alimentando un LLM generativo aparte con los pasajes recuperados. Su naturaleza de solo embeddings lo hace adecuado como componente de recuperacion dentro de un pipeline mayor.
- Clustering de textos: agrupar tickets de soporte, resenas o articulos aplicando el prefijo `clustering: ` y ejecutando k-means sobre los vectores resultantes. La dimension de 768 ofrece un equilibrio razonable entre calidad y coste de almacenamiento.
- Clasificacion de documentos por similitud: asignar categorias comparando el embedding de un texto con los embeddings de prototipos de cada clase, usando el prefijo `classification: `.
- Deduplicacion y deteccion de near-duplicates: calcular similitud coseno entre pares de documentos para identificar contenido repetido en corpus grandes.
- Despliegue local en entornos sin GPU: la prueba documentada se ejecuto en un Intel Core i5-6500T sin GPU, lo que lo hace apto para portatiles, estaciones de trabajo modestas o entornos de borde.
- Prototipado rapido de sistemas de recuperacion: al estar disponible via `ollama pull` desde el Hub, permite montar un prototipo de busqueda semantica en minutos sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es una comprobacion de cordura: similitud coseno de 0,8403 entre dos frases sobre un zorro, valor que el propio autor advierte que no constituye un benchmark de recuperacion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en F16 (fichero de 261,6 MiB); no requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es lo bastante pequeno para ejecutarse en CPU sin penalizacion significativa.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: Ollama (via `ollama pull hf.co/SadikNawazAI/sadik-ai-ollama-nomic-embed-v1.5` o mediante el Modelfile incluido), llama.cpp (build `b1-756aea7` probado con `llama-embedding` y `--pooling mean`), LM Studio (ruta no verificada por el autor).
- Latencia y throughput: no disponibles. La prueba del autor se realizo en CPU (Intel Core i5-6500T) sin GPU y devolvio vectores de 768 dimensiones, pero no se documentan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Nomic Embed Text v1.5 (este repack) | 136,73 M | 768 (Matryoshka 64-768) | 2.048 nativo; 8.192 en Ollama | Apache 2.0 | GGUF F16 |
| nomic-ai/nomic-embed-text-v1.5 (original) | 136,73 M | 768 | 2.048 | Apache 2.0 | safetensors |
| Alternativas de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros modelos de embeddings, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de chat ni sigue instrucciones: ejecutar `ollama run` sobre el no produce resultados utiles; debe llamarse a la API de embeddings.
- El contexto nativo de entrenamiento es de 2.048 tokens; la extension a 8.192 en Ollama depende del escalado rotatorio y puede degradar la calidad en entradas largas.
- El truncamiento Matryoshka exige renormalizar el vector acortado; omitir la renormalizacion invalida la similitud coseno.
- Entrenamiento centrado en ingles: el rendimiento en castellano u otros idiomas sera desigual.
- Las puntuaciones de similitud son especificas de cada modelo y no deben compararse entre distintos modelos de embeddings.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero la recuperacion puede devolver pasajes irrelevantes si se omite el prefijo de tarea adecuado.
- Licencia Apache 2.0 permite uso comercial, pero la atribucion y el copyright permanecen en Nomic AI; el repack no esta afiliado ni respaldado por Nomic AI ni por Ollama.
- Al ser un repack sin modificaciones, cualquier limitacion del modelo base aplica integramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-ollama-nomic-embed-v1.5
- Modelo base original: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Pagina del modelo en la libreria de Ollama: https://ollama.com/library/nomic-embed-text
- Showcase del autor: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos del autor: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
