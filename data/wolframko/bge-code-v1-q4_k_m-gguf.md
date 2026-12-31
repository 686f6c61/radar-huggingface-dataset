# wolframko/bge-code-v1-Q4_K_M-GGUF

## Resumen

`wolframko/bge-code-v1-Q4_K_M-GGUF` es una cuantizacion en formato GGUF (Q4_K_M) del modelo de embeddings `BAAI/bge-code-v1`, desarrollado originalmente por BAAI (Instituto de Inteligencia Artificial de Pekin). No es un modelo generativo: es un modelo de codificacion de frases y codigo orientado a similitud semantica y extraccion de caracteristicas (`sentence-similarity`, `feature-extraction`), pensado para tareas de recuperacion de informacion y busqueda semantica sobre repositorios de codigo.

La relevancia de esta build concreta es practica: permite ejecutar el modelo en local con llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin depender de GPU de gama alta ni de infraestructura en la nube. Con 1.543.301.120 parametros totales y un repositorio de 1,0 GB en Q4_K_M, cabe en equipos de consumo y en servidores modestos.

La cuantizacion la realizo el usuario `wolframko` (Roman Khomutov) mediante el Space oficial `GGUF-my-repo` de ggml.ai, bajo la misma licencia Apache-2.0 del modelo base. Soporta los idiomas chino e ingles segun los metadatos del Hub y ha registrado 429 descargas y 2 likes desde su creacion el 21 de mayo de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings tipo transformer encoder (base: BAAI/bge-code-v1); datos de arquitectura interna no disponibles |
| Parametros totales | 1.543.301.120 (1,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`bge-code-v1-q4_k_m.gguf`) |
| Tamano del repositorio | 1,0 GB |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | sentence-transformers (metadatos); ejecutable con llama-cpp |
| Modelo base | BAAI/bge-code-v1 |
| Fecha de creacion | 2025-05-21 |
| Descargas / likes | 429 / 2 |

## Arquitectura y entrenamiento

Se trata de una cuantizacion de un modelo de embeddings de codigo y texto de BAAI, cargado en el Hub con la libreria `sentence-transformers` y el pipeline `sentence-similarity`. La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de posicional encoding) ni el proceso de entrenamiento (tokens, composicion del dataset, uso de contrastive learning, RLHF/DPO). La model card del repositorio cuantizado remite explicitamente a la model card de `BAAI/bge-code-v1` para el formato de consulta y la extraccion de embeddings, por lo que esos detalles deben consultarse alli.

La innovacion tecnica de esta build es la conversion a GGUF Q4_K_M con llama.cpp a traves del Space `gguf-my-repo` de ggml.ai, que reduce el peso del modelo a 1,0 GB y permite inferencia en CPU y GPU de consumo. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento; el modelo no es generativo y no emplea etiquetas think.

## Capacidades

- Generacion de embeddings de codigo y texto para similitud semantica y recuperacion.
- Extraccion de caracteristicas (`feature-extraction`) a partir de secuencias de entrada.
- Busqueda semantica y ranking de fragmentos de codigo por relevancia.
- Soporte multilingue limitado a chino e ingles segun los metadatos.
- Ejecucion local mediante llama.cpp (`llama-server`, `llama-cli`) y runtimes compatibles con GGUF.
- No es un modelo generativo: no produce texto libre, no razona de forma multi-paso y no implementa tool calling ni function calling.
- No dispone de capacidades de vision, audio ni modo de pensamiento.
- No se documenta soporte de agentes; su uso es como componente de recuperacion dentro de pipelines mayores.

## Casos de uso

- Recuperacion de codigo en repositorios internos: indexar funciones y ficheros como embeddings y recuperar los fragmentos mas similares a una consulta en lenguaje natural o a un snippet, reduciendo el coste frente a busqueda por palabras clave.
- Asistentes de programacion con RAG: usar el modelo para seleccionar contexto relevante del repositorio antes de pasarlo a un LLM generativo, gracias a su especializacion en codigo y a su tamano reducido que permite ejecutarlo en la misma maquina.
- Duplicados y similitud entre ficheros: detectar codigo duplicado o casi duplicado en un monorepo calculando la similitud coseno entre embeddings de funciones.
- Clasificacion y etiquetado de issues o consultas: agrupar tickets, preguntas o descripciones de bugs por similitud semantica para enrutarlos automaticamente al equipo correspondiente.
- Busqueda en documentacion tecnica bilingue (ingles/chino): construir un indice vectorial sobre documentacion en ambos idiomas y recuperar pasajes relevantes con un unico modelo.
- Deduplicacion y clustering de fragmentos para analisis de datos: agrupar descripciones, comentarios o registros textuales por similitud semantica en pipelines de analitica.
- Despliegue en entornos sin GPU: al ocupar 1,0 GB en Q4_K_M, puede ejecutarse en servidores CPU o portatiles para indexacion y consulta offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de evaluacion (por ejemplo, MTEB, CSN, AdvTest) y remite a la model card del modelo base `BAAI/bge-code-v1` para detalles de uso; no se dispone de cifras verificables para esta build Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB para cargar los pesos Q4_K_M en memoria, mas el overhead de contexto (no disponible cifra exacta del autor).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y cualquier runtime compatible con GGUF (Ollama, entre otros). La model card muestra ejemplos con `llama-server --hf-repo ... -c 2048` y `llama-cli`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Instalacion en macOS/Linux via Homebrew: `brew install llama.cpp`; compilacion desde fuente con `LLAMA_CURL=1 make` (y `LLAMA_CUDA=1` para NVIDIA en Linux).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wolframko/bge-code-v1-Q4_K_M-GGUF (este) | 1,54 B | No disponible | GGUF Q4_K_M | Apache-2.0 | Cuantizacion local de BAAI/bge-code-v1 |
| BAAI/bge-code-v1 (base) | 1,54 B | No disponible | Pesos originales (safetensors) | Apache-2.0 | Modelo original de BAAI; requiere sentence-transformers |
| Otros modelos de embeddings de codigo cuantizados en GGUF | No disponible | No disponible | GGUF | Variable | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion entre esta build y su modelo base.

## Limitaciones y advertencias

- Al ser una cuantizacion Q4_K_M, puede perder algo de precision respecto al modelo base en tareas de similitud; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Solo soporta chino e ingles segun los metadatos; el rendimiento en otros idiomas, incluido el espanol, no esta documentado.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir vecinos poco relevantes en dominios muy alejados del entrenamiento.
- La longitud de contexto no esta documentada para esta build; el ejemplo de la model card usa 2048 tokens, por lo que secuencias mas largas pueden requerir ajuste y no hay garantia de calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` conforme a la seccion 4(d) y dar atribucion tanto a `BAAI/bge-code-v1` como a `wolframko/bge-code-v1-Q4_K_M-GGUF` si se redistribuye.
- Para produccion se recomienda seguir la model card del modelo base para el formato de consulta y la extraccion de embeddings; usar `llama-cli` con un prompt generico no es el uso previsto.
- El repositorio tiene solo 429 descargas y 2 likes: es una build comunitaria con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wolframko/bge-code-v1-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-code-v1
- Space de cuantizacion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/wolframko
- GitHub del autor: https://github.com/Wolframko
