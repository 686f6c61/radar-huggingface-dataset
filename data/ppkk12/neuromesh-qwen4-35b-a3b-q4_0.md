# ppkk12/neuromesh-qwen4-35b-a3b-q4_0

## Resumen

NeuroMesh Qwen4-35B-A3B Q4_0 es un paquete de pesos del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una version "abliterated" (con los mecanismos de rechazo eliminados mediante intervencion en las direcciones de activacion) del modelo Qwen4-35B-A3B del equipo Qwen. El paquete lo publica el usuario ppkk12 y no es un checkpoint convencional de transformers ni un GGUF: es un formato propietario del runtime NeuroMesh, pensado para cargarse en navegador o en un nodo distribuido que reparte las capas entre varios dispositivos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La conversion a Q4_0 reduce los pesos a unos 19 GB de shards, a los que se suma una tabla n-gram de unos 20 GB que solo se lee por filas bajo demanda, nunca entera. El repositorio ocupa 41,7 GB repartidos en 46 ficheros, cada uno verificado por SHA-256 al cargar.

La relevancia de esta ficha es doble: por un lado documenta un modelo sin censura (uncensored) que respondera a peticiones que el original rechazaria, con las implicaciones legales y eticas que ello conlleva; por otro, ilustra un formato de empaquetado poco habitual (NeuroMesh) que no encaja en los pipelines estandar de inferencia. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (shards por capa); tabla n-gram adicional de 20 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NeuroMesh (shards Q4_0 + manifest.json con SHA-256 por shard); no es safetensors ni GGUF |
| Tamano del repositorio | 41,7 GB en 46 ficheros (38,81 GiB) |
| Modelo base | huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (revision ab982bc) |
| Libreria | neuromesh |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo se activa una fraccion pequena de los parametros por token (unos 3.000 millones de 35.000 millones). Esta configuracion busca el equilibrio entre la capacidad de un modelo grande y el coste de inferencia de uno mucho mas pequeno. El autor de este paquete no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se ha proporcionado.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el empaquetado. La conversion a NeuroMesh genera shards Q4_0 por capa y un manifest.json que fija el SHA-256 de cada shard; ademas incluye una tabla n-gram de 20 GB con paginacion de 16 KiB verificada por hash, disenada para leerse fila a fila desde el dispositivo que consulta, sin cargarla completa en memoria. El runtime NeuroMesh descarga los shards desde la URL resolve/main/ del repositorio y reparte las capas entre varios dispositivos. La abliteration, por su parte, es una intervencion post-entrenamiento que elimina la direccion de activacion asociada al rechazo, de modo que el modelo deja de negarse a ciertas peticiones.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen4-35B-A3B.
- Generacion de codigo y matematicas, asumiendo las capacidades del modelo base (no verificadas en esta ficha).
- Respuestas sin rechazo: al estar abliterated, el modelo atendera peticiones que el original denegaria.
- Carga distribuida entre varios dispositivos mediante el runtime NeuroMesh.
- Verificacion de integridad de pesos al cargar (SHA-256 por shard y por pagina de la tabla n-gram).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como cambia el comportamiento al eliminar la direccion de rechazo, comparando respuestas con el modelo base original en experimentos controlados.
- Despliegue en navegador o en nodos ligeros: el formato NeuroMesh y el reparto de capas entre dispositivos permiten ejecutar un MoE de 35.000 millones en entornos donde no cabe un checkpoint completo, leyendo la tabla n-gram bajo demanda.
- Pruebas de robustez y red teaming: al no rechazar peticiones, sirve para generar casos adversarios y evaluar filtros de seguridad en pipelines propios, siempre en un entorno aislado.
- Generacion de contenido creativo sin filtros: escritura de ficcion o guiones que aborden temas sensibles y que otros modelos rechazarian, con revision humana posterior.
- Evaluacion de formatos de empaquetado: util para desarrolladores que quieran probar el runtime NeuroMesh frente a vLLM, llama.cpp u Ollama en terminos de latencia y gestion de memoria.
- Docencia sobre cuantizacion: los shards Q4_0 y la tabla n-gram separada permiten explicar de forma practica como se reduce y se pagina un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 19 GB para los shards Q4_0; la tabla n-gram de 20 GB se lee por filas y no requiere cargarse entera, pero anade latencia de acceso a disco o red.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU con 24 GB o mas (RTX 4090, A100, H100) seria el punto de partida razonable para los shards, aunque el reparto entre dispositivos del runtime NeuroMesh podria permitir configuraciones menores.
- Cabe en GPU de consumo: probablemente en una RTX 4090 de 24 GB para los shards, sujeto a la sobrecarga del runtime; no confirmado por el autor.
- Opciones de despliegue: exclusivamente el runtime NeuroMesh (navegador o nodo); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint transformers ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NeuroMesh Qwen4-35B-A3B Q4_0 (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | NeuroMesh (Q4_0 + n-gram) | Hugging Face, runtime NeuroMesh |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache-2.0 | transformers (presumiblemente) | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | transformers | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no aplica los rechazos del original, por lo que puede generar contenido danino, ilegal o inseguro; el usuario es responsable del uso.
- No es un checkpoint estandar: no funciona con transformers, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime NeuroMesh.
- La tabla n-gram de 20 GB anade dependencia de acceso a disco o red y puede degradar la latencia si el almacenamiento no es rapido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta conversion.
- Idiomas y contexto: no documentados en la informacion disponible, lo que impide garantizar cobertura multilingue o ventanas largas.
- Sesgos: no documentados; la abliteration puede amplificar sesgos al eliminar filtros de rechazo.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; conviene revision legal antes de produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, lo que aumenta el riesgo de errores en la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ppkk12/neuromesh-qwen4-35b-a3b-q4_0
- Manifest del paquete: https://huggingface.co/ppkk12/neuromesh-qwen4-35b-a3b-q4_0/resolve/main/manifest.json
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
