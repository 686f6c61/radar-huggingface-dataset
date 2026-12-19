# quangluan/enlightment-reranker-v2-m3-onnx

## Resumen

`quangluan/enlightment-reranker-v2-m3-onnx` es un cross-encoder de reordenamiento (reranker) para pares de textos, derivado de `BAAI/bge-reranker-v2-m3` y exportado a formato ONNX para su uso con la libreria `sentence-transformers`. El modelo recibe una consulta y un documento candidato y devuelve una puntuacion de relevancia, lo que permite reordenar resultados de un recuperador inicial en pipelines de busqueda semantica y RAG.

El autor es el usuario de Hugging Face `quangluan`, que publica una conversion a ONNX del checkpoint base de BAAI. La arquitectura subyacente es XLM-RoBERTa configurada como clasificador de secuencias con una unica etiqueta de salida, con una longitud maxima de secuencia de 8192 tokens. La relevancia practica del modelo reside en que el formato ONNX permite inferencia sin PyTorch en entornos de produccion y es compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.

El repositorio ocupa 2,3 GB, no registra descargas ni likes en el momento de la consulta y no incluye informacion sobre licencia, idiomas ni datos de entrenamiento en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (clasificador de secuencias, `ORTModelForSequenceClassification`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (el repo se distribuye en formato ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card (el modelo base XLM-RoBERTa es multilingue) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Etiquetas de salida | 1 etiqueta (score de relevancia) |
| Modelo base | BAAI/bge-reranker-v2-m3 (revision 953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e) |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: un transformer XLM-RoBERTa que procesa conjuntamente la consulta y el documento candidato y produce un unico logit de relevancia. La model card muestra la arquitectura completa como `CrossEncoder` con un `ORTModelForSequenceClassification` como modulo transformer, lo que confirma que la inferencia se ejecuta mediante el runtime de ONNX. La longitud maxima de secuencia es de 8192 tokens, lo que permite puntuar pasajes largos sin truncarlos agresivamente.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que el modelo se ha ajustado (finetuned) a partir de `BAAI/bge-reranker-v2-m3` usando la libreria `sentence-transformers`, pero los detalles del ajuste estan comentados o ausentes en el README. Las versiones del entorno de entrenamiento declaradas son Python 3.13.7, Sentence Transformers 5.7.0, Transformers 4.57.6, PyTorch 2.6.0+cu124, Accelerate 1.14.0, Datasets 5.0.1 y Tokenizers 0.22.2.

## Capacidades

- Puntuacion de relevancia para pares (consulta, documento) mediante `CrossEncoder.predict`.
- Reordenamiento de una lista de candidatos frente a una consulta mediante `CrossEncoder.rank`.
- Busqueda semantica de dos etapas: recuperacion inicial con un modelo de embeddings y reordenamiento fino con este cross-encoder.
- Soporte de secuencias de hasta 8192 tokens, adecuado para pasajes largos o documentos completos.
- Inferencia en runtime ONNX, sin dependencia de PyTorch en produccion.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Capacidad multilingue heredada del modelo base XLM-RoBERTa (no confirmada en la model card de esta conversion).
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.

## Casos de uso

- Reordenamiento en pipelines RAG: tras recuperar los N documentos mas similares con un modelo de embeddings, este cross-encoder puntua cada par (pregunta, fragmento) y reordena los resultados antes de pasarlos al modelo generador, mejorando la precision de las respuestas.
- Busqueda semantica en produccion: el formato ONNX permite desplegar el reranker en servicios con runtime de ONNX o TEI, reduciendo la huella de dependencias frente a un checkpoint PyTorch.
- Busqueda documental empresarial: con 8192 tokens de contexto, el modelo puede puntuar contratos, informes o articulos largos sin dividirlos en fragmentos pequenos, lo que simplifica la indexacion.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: dado un perfil o consulta, se puntuan cientos de titulos o descripciones y se seleccionan los mas relevantes.
- Preguntas frecuentes y atencion al cliente: se reordenan las respuestas candidatas de una base de conocimiento frente a la consulta del usuario para seleccionar la mas adecuada antes de mostrarla.
- Evaluacion de calidad de recuperacion: el score del cross-encoder puede usarse como metrica auxiliar para detectar consultas sin respuesta relevante (umbral de score bajo) y activar fallbacks.
- Reordenamiento multilingue: al heredar el tokenizador y el encoder de XLM-RoBERTa, puede aplicarse a consultas y documentos en varios idiomas, aunque la model card no detalla el conjunto de idiomas evaluados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ONNX ocupa 2,3 GB, lo que da una cota superior del espacio en disco necesario para los pesos.
- No se dispone del numero de parametros del modelo; el checkpoint base `BAAI/bge-reranker-v2-m3` es de clase XLM-RoBERTa base, por lo que la VRAM de inferencia en fp32 se estima en torno a 2-3 GB para secuencias cortas, aunque no hay medicion publicada en la informacion disponible.
- Puede ejecutarse en GPU consumer (por ejemplo, RTX 3090 o RTX 4090) con margen amplio para lotes de pares; no se dispone de cifras de latencia ni throughput verificadas.
- Opciones de despliegue: runtime de ONNX, `sentence-transformers` con backend ONNX, Text Embeddings Inference (TEI) y endpoints de Hugging Face (el repo incluye la etiqueta `endpoints_compatible`).
- No se recomienda su despliegue en CPU para cargas de alta concurrencia sin medir previamente el throughput, dado el coste de un cross-encoder con secuencias de hasta 8192 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| quangluan/enlightment-reranker-v2-m3-onnx | Cross-encoder XLM-RoBERTa | 8192 tokens | no disponible | ONNX | Conversion ONNX del base BAAI, sin descargas registradas |
| BAAI/bge-reranker-v2-m3 | Cross-encoder XLM-RoBERTa | 8192 tokens | no disponible en esta ficha | PyTorch/safetensors | Modelo base original, ampliamente utilizado en RAG |
| BAAI/bge-reranker-v2-gemma | Cross-encoder basado en Gemma | no disponible | no disponible | PyTorch | Variante mas pesada de la misma familia |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | Cross-encoder MiniLM | 512 tokens | Apache 2.0 (segun el repositorio original) | PyTorch | Mucho mas ligero, contexto corto, solo ingles |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks publicados para esta conversion ONNX concreta.

## Limitaciones y advertencias

- La model card no declara licencia; antes de un uso comercial es imprescindible verificar la licencia del modelo base `BAAI/bge-reranker-v2-m3` y la del propio repositorio.
- No se documentan los idiomas evaluados ni el dataset de ajuste, por lo que el rendimiento multilingue es una suposicion basada en el modelo base y no una garantia.
- Al ser un cross-encoder, el coste de inferencia crece linealmente con el numero de pares (consulta, documento); no es adecuado para recuperacion sobre corpus completos sin una etapa previa de recuperacion.
- El modelo no genera texto y no debe usarse como generador ni como chatbot.
- No hay informacion sobre sesgos, tasas de alucinacion ni casos de fallo conocidos en la documentacion proporcionada.
- El repositorio no registra descargas ni likes, y la fecha de creacion es posterior a la fecha actual del entorno de consulta; conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.
- La ausencia de variantes cuantizadas documentadas limita el despliegue en entornos con poca memoria si no se aplica una cuantizacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quangluan/enlightment-reranker-v2-m3-onnx
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentacion de Sentence Transformers: https://sbert.net
- Documentacion de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Cross Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=cross-encoder
- Guia de entrenamiento de rerankers: https://huggingface.co/blog/train-reranker
- Rerankers multimodales con Sentence Transformers: https://huggingface.co/blog/multimodal-sentence-transformers
- Entrenamiento de cross-encoders multimodales: https://huggingface.co/blog/train-multimodal-sentence-transformers
