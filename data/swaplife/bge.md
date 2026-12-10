# SwAplife/Bge

## Resumen
SwAplife/Bge es una conversión a ONNX del modelo de embeddings BAAI/bge-small-zh-v1.5, publicada por el usuario SwAplife con el objetivo de hacerlo compatible con Transformers.js y, por extensión, con la inferencia en el navegador o en entornos JavaScript sin backend Python. El modelo original es un codificador BERT pequeno orientado a la extraccion de caracteristicas (feature-extraction) y a la generacion de embeddings de frases en chino, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) dentro de la familia BGE (BAAI General Embedding).

La relevancia de esta ficha es limitada como modelo en si: se trata de un artefacto derivado, no de un entrenamiento nuevo. Su interes practico reside en que permite ejecutar busquedas semanticas, similitud de textos y RAG ligero directamente en el cliente mediante Transformers.js, sin necesidad de infraestructura de servidor. El repositorio ocupa 0,3 GB y contiene unicamente pesos ONNX derivados del modelo base.

No se dispone de informacion publicada sobre licencia propia, idiomas declarados en el repo ni resultados de benchmarks especificos de esta conversion. Los datos tecnicos que se detallan a continuacion provienen del modelo base BAAI/bge-small-zh-v1.5 y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-zh-v1.5) |
| Parametros totales | no disponible (el modelo base bge-small se situa en el rango de ~24M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base bge-small-zh-v1.5 admite hasta 512 tokens, dato no confirmado aqui) |
| Tipos de cuantizacion | pesos ONNX; el repo incluye variantes cuantizadas segun la etiqueta base_model:quantized:BAAI/bge-small-zh-v1.5 |
| Idiomas soportados | no disponibles (el modelo base esta orientado al chino, segun su nombre zh) |
| Licencia | no disponible |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer encoder de tipo BERT en su variante "small", tal como indica el nombre del modelo base BAAI/bge-small-zh-v1.5. La familia BGE de BAAI se entrena con objetivos de representacion de frases orientados a recuperacion de informacion y similitud semantica, e incorpora en el modelo original una instruccion de consulta para tareas de retrieval. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta publicacion concreta no entrena ningun modelo: se limita a exportar los pesos del modelo base a formato ONNX y a estructurarlos en una subcarpeta `onnx`, siguiendo la convencion recomendada por el equipo de Transformers.js para modelos web-ready. La model card indica explicitamente que mantener repositorios separados para pesos ONNX es una solucion temporal hasta que WebML gane adopcion, y recomienda a los autores convertir con Optimum y replicar esta estructura.

## Capacidades
- Extraccion de caracteristicas (feature-extraction): genera embeddings vectoriales a partir de texto, aptos para similitud coseno y busqueda semantica.
- Busqueda semantica y recuperacion densa: adecuado para motores de retrieval y pipelines RAG en el navegador.
- Clasificacion y clustering de textos por similitud de embeddings.
- Deduplicacion y agrupamiento de documentos mediante distancia vectorial.
- Ejecucion en JavaScript via Transformers.js, sin backend Python.
- Soporte de cuantizacion ONNX para reducir el tamano del modelo en el cliente.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingues: no confirmadas; el modelo base esta orientado al chino.

## Casos de uso
- Busqueda semantica en el navegador: indexar un corpus pequeno de documentos en chino y calcular embeddings en el cliente con Transformers.js, evitando enviar texto a un servidor y reduciendo la latencia de red.
- RAG ligero en aplicaciones web: generar embeddings de consultas y fragmentos de documentacion para recuperar los pasajes mas relevantes antes de pasarlos a un LLM generativo.
- Deduplicacion de registros: calcular embeddings de entradas de una base de datos y agrupar las que superen un umbral de similitud coseno para consolidar duplicados.
- Clasificacion zero-shot por prototipos: construir centroides de embeddings por categoria y asignar etiquetas a textos nuevos por vecino mas cercano, sin entrenamiento adicional.
- Moderacion y filtrado por similitud: comparar mensajes entrantes con una lista de patrones problematicos previamente embebidos.
- Recomendacion de contenido: embeber articulos o productos y sugerir items similares a partir del historial del usuario.
- Procesamiento en entornos sin servidor: integrar la extraccion de embeddings en extensiones de navegador o aplicaciones Electron donde no es viable desplegar Python.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias y la model card se limita a documentar el uso con Transformers.js.

## Requisitos de hardware
- El repositorio completo ocupa 0,3 GB, lo que sugiere pesos ONNX en precision completa o mixta; las variantes cuantizadas reduciran sustancialmente ese tamano.
- Inferencia en CPU es viable para un encoder pequeno de este tipo; no se requieren GPU dedicadas para lotes pequenos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas, dado el reducido numero de parametros del modelo base.
- Despliegue principal mediante Transformers.js en Node.js o navegador; tambien es posible cargar los pesos ONNX con ONNX Runtime en Python.
- No se dispone de datos de latencia ni throughput medidos para esta conversion.
- Para servidores con alto volumen de peticiones, se recomienda usar el modelo base original con vLLM, TGI o sentence-transformers en lugar de esta conversion ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SwAplife/Bge | no disponible (base small) | no disponible | no disponible (base orientada a chino) | no disponible | ONNX |
| BAAI/bge-small-zh-v1.5 | no disponible en esta ficha | no disponible | chino | no disponible | safetensors / PyTorch |
| Xenova/bge-small-zh-v1.5 | equivalente al base | no disponible | chino | no disponible | ONNX |
| BAAI/bge-small-en-v1.5 | no disponible en esta ficha | no disponible | ingles | no disponible | safetensors / PyTorch |

La comparativa se limita a variantes de la misma familia BGE porque no se dispone de datos suficientes para contrastar con otros encoders de embeddings en la informacion proporcionada.

## Limitaciones y advertencias
- Es un artefacto derivado sin entrenamiento propio: cualquier limitacion del modelo base BAAI/bge-small-zh-v1.5 se hereda integramente.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base antes de desplegarlo en produccion.
- El modelo base esta orientado al chino; su rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Al ser un encoder de embeddings, no genera texto: no puede sustituir a un LLM en tareas generativas.
- La longitud de contexto del modelo base es limitada (tipicamente 512 tokens en encoders BERT), por lo que textos largos deben fragmentarse.
- La cuantizacion ONNX puede degradar ligeramente la calidad de los embeddings; conviene validar la variante elegida con un conjunto de evaluacion propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso o validacion por parte de la comunidad.
- La model card advierte de que la separacion de repositorios ONNX es una solucion temporal; la estructura podria quedar obsoleta si cambian las convenciones de Transformers.js.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SwAplife/Bge
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paquete NPM de Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Documentacion de Optimum: https://huggingface.co/docs/optimum/index
