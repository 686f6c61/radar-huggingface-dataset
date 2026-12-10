# Shmuma/xlm-base

## Resumen

Shmuma/xlm-base es un modelo de embeddings de frases (sentence transformer) construido sobre la arquitectura XLM-RoBERTa y publicado en Hugging Face por el usuario Shmuma. Su funcion es transformar oraciones y parrafos en vectores densos de 768 dimensiones, pensados para tareas de similitud semantica, busqueda semantica, mineria de parafrasis, clasificacion de texto y clustering. El modelo cuenta con 278.043.648 parametros y una longitud maxima de secuencia de 512 tokens.

La relevancia de este modelo es limitada dentro del ecosistema: registra cero descargas y cero likes en el momento de la consulta, no dispone de model card completa (los campos de dataset de entrenamiento, idioma y licencia estan comentados o vacios) y no se ha publicado informacion sobre su proceso de entrenamiento ni resultados de evaluacion. Se trata, por tanto, de un artefacto de uso potencialmente interno o experimental mas que de un modelo consolidado para produccion.

A nivel tecnico, emplea pooling sobre el token final (last token pooling) con normalizacion por similitud coseno, una eleccion poco habitual frente al pooling medio que predomina en la familia sentence-transformers. La arquitectura subyacente es XLMRobertaModel, lo que en principio habilita capacidades multilingues, aunque el autor no documenta que idiomas se cubrieron durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer sobre XLMRobertaModel (transformer encoder) |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (la base XLM-RoBERTa es multilingue, pero el ajuste no esta documentado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Funcion de similitud | similitud coseno |
| Pooling | last token pooling (pooling_mode_lasttoken: true) |
| Libreria | sentence-transformers 5.3.0 |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo es un SentenceTransformer de dos modulos: un encoder transformer XLMRobertaModel con longitud maxima de 512 tokens y un modulo de pooling que opera sobre el ultimo token de la secuencia (last token pooling), con `include_prompt` activado y sin pooling medio, CLS ni max. La salida es un vector denso de 768 dimensiones que se compara mediante similitud coseno. El tokenizador es el de XLM-RoBERTa, con `do_lower_case` desactivado.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los pares o tripletas, ni sobre si se aplicaron tecnicas de RLHF, DPO o aprendizaje contrastivo especifico. La model card no incluye la seccion de detalles de entrenamiento mas alla de las versiones del framework (Python 3.14.10, Sentence Transformers 5.3.0, Transformers 5.15.1, PyTorch 2.15.0, Accelerate 1.16.0, Tokenizers 0.22.2). Tampoco se documenta el modelo base exacto, ya que el campo aparece comentado como "Unknown". No se identifican innovaciones tecnicas destacables mas alla del uso de last token pooling.

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones para similitud semantica.
- Busqueda semantica sobre corpus documentales mediante indexacion vectorial.
- Mineria de parafrasis y deteccion de duplicados textuales.
- Clasificacion de texto por similitud con prototipos o ejemplos etiquetados.
- Clustering y agrupamiento semantico de documentos.
- Extraccion de caracteristicas (feature-extraction) para pipelines downstream.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un encoder de embeddings.
- Capacidad multilingue potencial por herencia de XLM-RoBERTa, no verificada ni documentada por el autor.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de manuales o wikis en un almacen vectorial usando los embeddings de 768 dimensiones y recuperar los pasajes mas similares a una consulta en lenguaje natural; la ventana de 512 tokens encaja con fragmentos de parrafo.
- Deduplicacion de registros en bases de datos: calcular la similitud coseno entre embeddings de titulos o descripciones para detectar entradas duplicadas o casi duplicadas antes de consolidar tablas.
- Clustering de tickets de soporte: agrupar incidencias por tematica a partir de sus embeddings para priorizar y enrutar automaticamente a los equipos correspondientes, sin necesidad de etiquetas previas.
- Filtrado de contenido y moderacion por similitud: comparar mensajes entrantes contra un conjunto de embeddings de referencia de contenido prohibido y marcar los que superen un umbral de similitud.
- Recomendacion de articulos o productos: generar embeddings de catalogo y de historial de usuario para recuperar items semanticamente afines mediante busqueda por vecino mas cercano.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre el texto generado y una referencia para detectar desviaciones de significado, como metrica auxiliar en pipelines de evaluacion.
- Construccion de un RAG ligero: usar el modelo como recuperador en un sistema de generacion aumentada, siempre que el corpus se fragmente en trozos de menos de 512 tokens y se acepte la ausencia de garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278 M de parametros), mas activaciones y overhead del runtime; en la practica, entre 1,5 y 2,5 GB para lotes pequenos.
- En FP16/BF16: alrededor de 0,6 GB de pesos; en INT8: aproximadamente 0,3 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volumenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con text-embeddings-inference; para desarrollo, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: sentence-transformers (referencia), Hugging Face Text Embeddings Inference (tag text-embeddings-inference), transformers con pooling manual, y exportacion a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 278 M de parametros con secuencias de hasta 512 tokens, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shmuma/xlm-base | 278 M | 512 | 768 | no disponible | Hugging Face, 0 descargas |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | ~278 M | 128 (config. habitual) | 768 | Apache 2.0 | Hugging Face, ampliamente usado |
| intfloat/multilingual-e5-base | ~278 M | 512 | 768 | MIT | Hugging Face, muy usado |
| BAAI/bge-m3 | ~568 M | 8192 | 1024 | MIT | Hugging Face, muy usado |

La comparacion se limita a parametros, contexto, dimension y licencia, ya que no hay resultados de evaluacion publicados para Shmuma/xlm-base que permitan contrastar calidad. Frente a las alternativas citadas, la principal desventaja es la ausencia de licencia declarada y de documentacion de entrenamiento, lo que complica su adopcion en entornos comerciales o regulados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial; es un riesgo legal directo para produccion.
- Sin model card completa: se desconoce el dataset de entrenamiento, los idiomas cubiertos y el modelo base exacto, lo que impide evaluar sesgos y cobertura linguistica.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa de calidad.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de recuperacion irrelevante: sin benchmarks, no hay garantia de que los embeddings separen bien dominios especializados (legal, medico, tecnico).
- Longitud de contexto de 512 tokens: los documentos largos deben fragmentarse, con el riesgo de perder contexto entre fragmentos.
- Pooling sobre el ultimo token: estrategia menos comun que el pooling medio; puede comportarse de forma distinta a lo esperado si se reutilizan pipelines ajustados a otros modelos.
- Idiomas no documentados: aunque la base XLM-RoBERTa es multilingue, el ajuste puede haber degradado el rendimiento en lenguas no incluidas en el entrenamiento.
- Sin garantias de mantenimiento: el repositorio se creo y actualizo en la misma fecha, sin historial posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shmuma/xlm-base
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos sentence-transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
