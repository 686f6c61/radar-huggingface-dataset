# zenvex-hf/bge-span-segmenter

## Resumen

`bge-span-segmenter` es un modelo auxiliar (sidecar) desarrollado por zenvex-hf que actua como puntuador neuronal de fronteras para pipelines de ingestion RAG. En lugar de limitarse a trocear documentos con ventanas fijas de tokens, predice puntos de corte semanticos entre frases o tokens, de modo que los chunks resultantes respetan unidades de significado antes de pasar al indexado vectorial.

Tecnicamente es una cabeza MLP/lineal compacta que opera directamente sobre los vectores de embedding de 384 dimensiones generados por el backbone `BAAI/bge-small-en-v1.5`, sin duplicar los pesos del modelo base. La salida es una probabilidad de frontera por token o frase y un conjunto de indices de span deterministas, lo que facilita la reproducibilidad del pipeline.

Su relevancia practica es doble: por un lado reduce el coste de almacenamiento y computo al no replicar el backbone, y por otro mejora la calidad del chunking en RAG, un factor que afecta directamente a la recuperacion. El repositorio incluye scripts de entrenamiento (`train.py`), verificacion offline de invariantes (`test.py`) y subida al Hub (`push_to_hub.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MLP/lineal sobre embedding del backbone BGE (no duplica pesos del backbone) |
| Parametros totales | No disponible (cabeza compacta; el backbone `BAAI/bge-small-en-v1.5` aporta sus propios parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone `bge-small-en-v1.5` y del pipeline de ingestion) |
| Tipos de cuantizacion | No disponible (checkpoint en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint PyTorch (`pytorch`, `config.json` + pesos) |

## Arquitectura y entrenamiento

La arquitectura es una cabeza de clasificacion binaria (MLP/lineal) cuya entrada es el vector de embedding de 384 dimensiones producido por el backbone `BAAI/bge-small-en-v1.5`. La tarea es "binary boundary scoring": para cada token o frase se estima la probabilidad de que sea una frontera de span, y a partir de esas probabilidades se derivan los indices de corte. El checkpoint se sirve en `fp32` estándar de PyTorch junto con `config.json`.

El repositorio documenta los scripts de entrenamiento, verificacion y subida, pero la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO. No se han publicado detalles adicionales sobre innovaciones tecnicas (por ejemplo, tecnicas de decodificacion especulativa o atencion lineal) en la informacion disponible.

## Capacidades

- Segmentacion de spans: prediccion de fronteras semanticas entre frases o tokens para chunking de documentos.
- Generacion de probabilidades de corte deterministas y de indices de span listos para el indexado.
- Integracion directa con pipelines RAG que usen `BAAI/bge-small-en-v1.5` como backbone de embeddings.
- Flujo reproducible con scripts de entrenamiento, verificacion de contratos (formas de salida, valores finitos, invariantes de split) y publicacion en el Hub.
- No se describe soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Ingestion RAG de documentacion tecnica: dividir manuales y guias por unidades semanticas en lugar de ventanas de 512 tokens, de modo que cada chunk contenga una idea completa y la recuperacion mejore.
- Chunking de contratos y documentos legales: situar los cortes en cambios de articulo o clausula, evitando partir condiciones y sus excepciones entre chunks distintos.
- Pipeline de preguntas sobre registros de atencion al cliente: segmentar conversaciones multi-turno en spans por tema antes de indexarlas, para recuperar el hilo relevante en lugar de fragmentos arbitrarios.
- Preprocesado de articulos largos para bases de conocimiento: generar indices de span deterministas que permitan reindexar sin recalcular todo el corpus cuando cambia la politica de chunking.
- Ingenieria de contexto para agentes: construir chunks de tamano variable segun la densidad semantica del documento, optimizando la ventana disponible del LLM de generacion.
- Sistemas de busqueda hibrida en corpus academicos: separar por secciones (resumen, metodo, resultados) aprovechando las fronteras detectadas, lo que simplifica el filtrado posterior por metadatos derivados del span.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; la cabeza MLP/lineal es muy pequena, pero el backbone `bge-small-en-v1.5` (384 dimensiones de embedding) es necesario para producir las entradas.
- GPU recomendadas: no se indican; por el tamano del backbone, una GPU consumer de gama media (por ejemplo, RTX 3060 o superior) resulta suficiente.
- Caben en GPU consumer: si, el backbone `bge-small-en-v1.5` es de tamano reducido; no hay datos de vram exactos en la model card.
- Opciones de despliegue: PyTorch nativo (la model card no menciona vLLM, llama.cpp, Ollama ni TGI). El checkpoint se descarga con `hf download` y se carga con `torch` y `config.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han indicado modelos comparables en la informacion proporcionada. Como referencia, el backbone subyacente es `BAAI/bge-small-en-v1.5` (licencia Apache 2.0, embeddings de 384 dimensiones), pero la model card no ofrece comparativas con otras soluciones de chunking.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bge-span-segmenter` | Cabeza MLP/lineal sobre BGE | No disponible (cabeza compacta) | No disponible | apache-2.0 | Hugging Face (zenvex-hf) |
| `BAAI/bge-small-en-v1.5` | Backbone de embeddings | No disponible en la fuente | No disponible en la fuente | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento, por lo que no se puede evaluar el sesgo de forma cuantitativa.
- Riesgo de alucinacion: la cabeza produce probabilidades de frontera; no genera texto, pero errores en los cortes pueden degradar la recuperacion en RAG.
- No se especifican los idiomas soportados; el backbone `bge-small-en-v1.5` tiene un nombre que sugiere ingles, lo que puede limitar el rendimiento en otros idiomas.
- El checkpoint se distribuye en `fp32`; no se documentan formatos cuantizados ni requisitos de entorno.
- El repo reporta 0.0 GB de tamano, por lo que conviene verificar los artefactos descargados antes de usar en produccion.
- No se describe el contrato de salida con precisión (formas exactas, umbrales de frontera), por lo que es necesario aplicar los scripts de verificacion incluidos (`test.py`).
- No hay informacion sobre limitaciones de contexto o de idioma mas alla de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece informacion sobre garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/bge-span-segmenter
- Modelo base: `BAAI/bge-small-en-v1.5` (referenciado en la model card; no se incluye URL directa en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
