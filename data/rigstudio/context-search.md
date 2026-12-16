# rigstudio/context-search

## Resumen

`rigstudio/context-search` es un repositorio de Hugging Face que contiene una copia sin modificar del export ONNX en fp32 del modelo de embeddings `intfloat/multilingual-e5-small`. Lo publica el usuario `rigstudio` como artefacto interno del motor de busqueda semantica de Editrig (editrig.app), que lo ejecuta con ONNX Runtime sobre GPU para indexar y consultar su indice de contexto. No es un modelo entrenado por Editrig: tanto los pesos como el tokenizador son copias exactas del repositorio oficial en la revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`.

El modelo subyacente es un encoder tipo transformer derivado de XLM-RoBERTa, con 118 millones de parametros, 384 dimensiones de embedding y una ventana maxima de 512 tokens. Su interes practico radica en que cubre 100 idiomas con un tamano reducido (unos 470 MB en fp32) y una licencia MIT permisiva, lo que lo convierte en una opcion sencilla para busqueda semantica multilingue en produccion sin depender de APIs externas.

Al tratarse de un reempaquetado de un modelo ya existente, la ficha debe leerse como documentacion del artefacto ONNX y del modelo base al que apunta, no como la descripcion de una arquitectura nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, SentencePiece) |
| Parametros totales | 118 millones (modelo base `multilingual-e5-small`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (este repositorio); el modelo base ofrece tambien otras variantes en su repo oficial |
| Idiomas soportados | 100 idiomas (multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 470.268.510 bytes) y tokenizador `tokenizer.json` (17.082.730 bytes) |
| Dimension de embedding | 384 |
| Libreria | ONNX Runtime |
| Tamano del repositorio | 0,5 GB |
| Revision upstream | `614241f622f53c4eeff9890bdc4f31cfecc418b3` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa con tokenizador SentencePiece, disenado para producir representaciones vectoriales de frases y parrafos (sentence embeddings) en lugar de generar texto. La salida es un vector de 384 dimensiones por secuencia, obtenido mediante pooling sobre la salida del encoder, con un limite de 512 tokens de entrada.

El entrenamiento corresponde al trabajo descrito en "Multilingual E5 Text Embeddings: A Technical Report" (arXiv:2402.05672, 2024), que documenta la familia E5 multilingue de Microsoft. Este repositorio concreto no anade entrenamiento ni ajuste alguno: es una copia byte a byte del export ONNX fp32 y del tokenizador del repositorio oficial `intfloat/multilingual-e5-small`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Capacidades

- Generacion de embeddings de texto multilingues (100 idiomas) con vectores de 384 dimensiones.
- Busqueda semantica y recuperacion de informacion por similitud coseno o producto escalar.
- Agrupamiento (clustering) y clasificacion zero-shot de textos mediante embeddings.
- Deteccion de duplicados y deduplicacion semantica de documentos.
- Soporte de inferencia en ONNX Runtime, con ejecucion en CPU o GPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de vision, audio ni ventana de contexto extendida mas alla de 512 tokens.

## Casos de uso

- Busqueda semantica en un indice de contexto: el modelo indexa fragmentos de documentos (hasta 512 tokens) como vectores de 384 dimensiones y permite recuperar los mas cercanos a una consulta en lenguaje natural, en cualquiera de los 100 idiomas soportados. Es el uso para el que Editrig lo emplea.
- Atencion al cliente multilingue: indexar articulos de ayuda y preguntas frecuentes en varios idiomas y recuperar la respuesta mas relevante para la consulta del usuario, sin necesidad de traduccion intermedia.
- Deduplicacion de contenidos: comparar embeddings de noticias, tickets o registros para detectar duplicados o casi duplicados dentro de un corpus grande.
- Clasificacion zero-shot de documentos: calcular la similitud entre el embedding de un texto y el de etiquetas descriptivas para asignar categorias sin entrenar un clasificador especifico.
- Recuperacion aumentada (RAG) en pipelines propios: usar el modelo como retriever en un sistema RAG que luego pase los fragmentos recuperados a un LLM generativo, aprovechando su baja huella de memoria.
- Moderacion y filtrado semantico: comparar mensajes entrantes contra una lista de patrones problematicos representados como embeddings para priorizar revisiones.
- Agrupamiento de feedback de usuarios: agrupar encuestas o resenas por similitud semantica para identificar temas recurrentes antes de analizarlos manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tabla de evaluacion propia; para metricas del modelo base habria que consultar la documentacion de `intfloat/multilingual-e5-small` y el informe tecnico arXiv:2402.05672.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos, mas el overhead de activaciones y del runtime (del orden de 1 a 2 GB en total segun el tamano de lote).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeno para ejecutarse comodamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien funciona en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (uso previsto por el autor), y en el ecosistema general el modelo base puede servirse con librerias compatibles con sentence-transformers o exportarse a otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia |
|---|---|---|---|---|---|
| `rigstudio/context-search` (E5 small ONNX) | 118 M | 512 tokens | 384 | 100 | MIT |
| `intfloat/multilingual-e5-base` | 278 M | 512 tokens | 768 | 100 | MIT |
| `intfloat/multilingual-e5-large` | 560 M | 512 tokens | 1024 | 100 | MIT |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 118 M | 128 tokens | 384 | 50+ | Apache 2.0 |

La comparativa se limita a datos de arquitectura y licencia; no se dispone de resultados de benchmarks en la informacion proporcionada para comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce embeddings; cualquier uso generativo requiere combinarlo con un LLM aparte.
- Ventana de 512 tokens: los documentos mas largos deben trocearse antes de indexarlos, lo que puede perder contexto entre fragmentos.
- Riesgo de recuperacion imprecisa: como cualquier modelo de embeddings, puede devolver resultados semanticamente proximos pero incorrectos; conviene combinarlo con filtros o reranking en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al estar entrenado con datos web multilingues es esperable un sesgo hacia idiomas con mas representacion.
- Restricciones de licencia: MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright correspondiente.
- Este repositorio es una copia de terceros: cualquier actualizacion o correccion debe buscarse en el repositorio oficial `intfloat/multilingual-e5-small`, no en `rigstudio/context-search`.
- El modelo base emplea prefijos `query:` y `passage:` en sus instrucciones de uso; omitirlos puede degradar la calidad de la recuperacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rigstudio/context-search
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Informe tecnico: https://arxiv.org/abs/2402.05672
- Sitio del autor: https://editrig.app
