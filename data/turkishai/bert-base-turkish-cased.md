# turkishai/bert-base-turkish-cased

## Resumen

BERTurk en su variante cased es un modelo BERT base para turco desarrollado originalmente por el equipo MDZ Digital Library (dbmdz) de la Biblioteca Estatal de Baviera. Esta ficha corresponde a una copia redistribuida por turkishai (publicada el 24 de diciembre de 2026) que conserva los pesos originales de `dbmdz/bert-base-turkish-cased` bajo licencia MIT, acompanada de material divulgativo en turco sobre la importacion de mayusculas y minusculas en la tokenizacion.

El modelo resuelve el problema de disponer de un encoder de proposito general para turco, un idioma de morfologia aglutinante y rico en sufijos donde los modelos multilingues genericos rinden peor. Con 111 millones de parametros, arquitectura transformer tipo encoder y una ventana de 512 tokens, es la base estandar para tareas de comprension: clasificacion de texto, etiquetado de secuencias (NER, PoS), respuesta a preguntas extractiva y similitud semantica, ya sea por fine-tuning o como extractor de embeddings.

Su relevancia actual es practica: sigue siendo la referencia de partida para PNL turca en produccion, con pesos en safetensors/PyTorch, TensorFlow y JAX y un vocabulario de 32.000 tokens construido sobre un corpus de 35 GB y mas de 44.000 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas) |
| Parametros totales | 111.243.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar BERT; no se especifica en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en precision completa; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Arquitectura BERT base: encoder transformer de 12 capas con atencion bidireccional, objetivo de preentrenamiento de masked language modeling y next sentence prediction, en version cased (distingue mayusculas y minusculas, por ejemplo "Gul" como nombre frente a "gul" como flor). El vocabulario turco se construye con WordPiece y contiene alrededor de 32.000 tokens.

El corpus de entrenamiento procede de una version filtrada y segmentada por frases del corpus OSCAR en turco, un volcado reciente de Wikipedia, varios corpus OPUS y un corpus adicional cedido por Kemal Oflazer. En total, 35 GB y 44,04,976,662 tokens. El entrenamiento se ejecuto durante 2 millones de pasos sobre un TPU v3-8 facilitado por el TensorFlow Research Cloud de Google. No se documenta uso de RLHF ni DPO, algo esperable en un encoder preentrenado solo con objetivos auto-supervisados. Esta copia de turkishai no modifica los pesos: solo anade tarjetas explicativas y demos sobre tokenizacion.

## Capacidades

- Codificacion de texto turco bidireccional para tareas de comprension, no generacion libre.
- Clasificacion de texto y analisis de sentimiento mediante cabecera de clasificacion sobre el token [CLS].
- Etiquetado de secuencias: NER, PoS tagging y chunking con cabeceras token-level.
- Respuesta a preguntas extractiva (SQuAD-style) con cabeceras de inicio y fin de span.
- Similitud semantica y recuperacion de informacion usando embeddings de frase o token.
- Distincion de mayusculas y minusculas en la tokenizacion, util para entidades nombradas y nombres propios.
- No dispone de tool calling, capacidades de agente, modo de razonamiento, vision ni audio.

## Casos de uso

- Clasificacion de quejas y peticiones en atencion al cliente turca: fine-tuning sobre el token [CLS] con un conjunto etiquetado de tickets; la ventana de 512 tokens cubre la mayoria de mensajes de soporte.
- Extraccion de entidades nombradas en documentos legales o noticias turcas: entrenamiento de una cabecera token-level para identificar personas, organizaciones y lugares, aprovechando el modo cased para nombres propios.
- Analisis de sentimiento en resenas de comercio electronico: clasificacion binaria o multiclase con pocos miles de ejemplos etiquetados, dado que el modelo ya parte de representaciones especificas del turco.
- Busqueda semantica en corpus turcos: generacion de embeddings por frase con mean pooling sobre las salidas del encoder e indexado en un motor vectorial.
- Moderacion de contenido en plataformas turcoparlantes: clasificador de toxicidad o spam entrenado sobre las representaciones del modelo, con inferencia por lotes en CPU o GPU pequena.
- Etiquetado morfologico y POS para pipelines linguisticos: base para tareas de analisis gramatical en turco, idioma aglutinante donde los modelos multilingues genericos tienen peor cobertura.
- Respuesta a preguntas sobre bases documentales cerradas: extraccion de spans en fragmentos de hasta 512 tokens, combinada con un recuperador previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio `stefan-it/turkish-bert` para resultados de PoS tagging y NER, pero no incluye cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos mas activaciones; en fp16 aproximadamente 0,22 GB de pesos. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia por lotes pequenos y en cualquier RTX o GTX para mayor throughput. Para entrenamiento fino se recomienda una GPU con 8-16 GB (RTX 3060, RTX 4090) o A100/H100 en configuraciones de mayor lote.
- Despliegue: compatible con Transformers, vLLM (solo encoder no aplica), TGI, ONNX Runtime y servidores de embeddings tipo TEI. No hay pesos GGUF oficiales en la informacion disponible; llama.cpp no es la via natural para un encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `turkishai/bert-base-turkish-cased` | 111 M | 512 | turco | MIT | Copia de BERTurk cased con material divulgativo |
| `dbmdz/bert-base-turkish-cased` | 111 M | 512 | turco | MIT | Version original, mismos pesos |
| `dbmdz/bert-base-turkish-uncased` | 111 M | 512 | turco | MIT | Variante sin distincion de mayusculas |
| `bert-base-multilingual-cased` | 179 M | 512 | 104 idiomas | Apache 2.0 | Multilingue generico, menor especializacion en turco |

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Ventana de 512 tokens: documentos mas largos requieren troceado y agregacion.
- Entrenado unicamente en turco; su uso en otros idiomas no esta soportado.
- Riesgo de sesgos heredados de OSCAR, Wikipedia y OPUS, con posibles sesgos de genero, origen o religion presentes en el corpus web.
- En tareas fuera del dominio de entrenamiento puede asignar probabilidades poco calibradas; no es un modelo de conocimiento factual.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; conviene citar el trabajo original de dbmdz.
- Esta copia la mantiene un tercero (turkishai) con muy pocas descargas y sin validacion adicional publicada; para produccion es preferible referenciar el repositorio original o verificar la integridad de los pesos.
- El repo ocupa 3,2 GB porque incluye pesos en varios formatos (PyTorch, TF, JAX, safetensors); descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/bert-base-turkish-cased
- Modelo original: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Revision concreta de los pesos originales: https://huggingface.co/dbmdz/bert-base-turkish-cased/tree/b6e1de16c983e0f2c70664591ea3f22810072608
- Repositorio de resultados (NER, PoS): https://github.com/stefan-it/turkish-bert
- Issues de los BERT de dbmdz: https://github.com/dbmdz/berts/issues/new
- Corpus OSCAR: https://traces1.inria.fr/oscar/
- Corpus OPUS: http://opus.nlpl.eu/
- Tarjeta divulgativa de turkishai: https://turkishai-blog.static.hf.space/kartlar/bert-base-turkish-cased.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-yapay-zeka-aralik-2026.html
- Indice de modelos de turkishai: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de tokenizacion: https://huggingface.co/datasets/toksuite/toksuite_turkish
- Licencia MIT: https://opensource.org/license/mit
