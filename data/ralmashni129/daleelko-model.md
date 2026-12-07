# Ralmashni129/daleelko-model

## Resumen

daleelko-model es un modelo de embeddings de frases (sentence transformer) obtenido mediante fine-tuning de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2. Lo publica el usuario Ralmashni129 en Hugging Face y su proposito es mapear pares de frases a un espacio vectorial denso de 384 dimensiones para tareas de similitud semantica, busqueda semantica y mineria de parafrasis. El caso de uso que se deduce de los ejemplos de la model card es la recuperacion de respuestas factuales sobre Belen (altitud, distancia a Jerusalen, eventos de 2019) en arabe e ingles.

Tecnicamente es un transformer BERT de 117.653.760 parametros con pooling de media sobre el ultimo estado oculto, entrenado con la perdida MultipleNegativesRankingLoss sobre un conjunto de solo 87 pares de frases. La longitud maxima de secuencia es de 128 tokens y la similitud se calcula por coseno.

Su relevancia es limitada: se trata de un ajuste muy pequeno sobre un modelo base ya existente, sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion publicados. Es util como ejemplo de fine-tuning ligero para un dominio concreto (turismo o datos locales de Belen), pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) + pooling de media, sentence transformer |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | no disponibles (el modelo base es multilingue; los ejemplos de la model card estan en arabe e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embeddings | 384 |
| Funcion de similitud | coseno |
| Perdida de entrenamiento | MultipleNegativesRankingLoss |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un SentenceTransformer compuesto por dos modulos: un Transformer basado en BertModel que extrae el last_hidden_state y un modulo de Pooling con pooling_mode mean y embedding_dimension 384. El modelo base es paraphrase-multilingual-MiniLM-L12-v2 (revision e8f8c211226b894fcb81acc59f3b34ba3efd5f42), un MiniLM de 12 capas orientado a similitud de frases multilingue.

El fine-tuning se realizo con la perdida MultipleNegativesRankingLoss sobre un dataset no nombrado de 87 muestras con dos columnas, sentence_0 y sentence_1. Las estadisticas del dataset indican que sentence_0 tiene entre 7 y 21 tokens (media 10,94) y sentence_1 entre 8 y 51 tokens (media 28,25). No se documenta el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). Tampoco se documenta ninguna innovacion tecnica adicional: el pipeline es el estandar de sentence-transformers.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion de pasajes por similitud coseno.
- Mineria de parafrasis entre frases.
- Clasificacion de texto basada en embeddings y clustering de frases.
- Extraccion de caracteristicas (feature-extraction) a nivel de frase.
- Manejo de consultas y respuestas en arabe e ingles segun los ejemplos de la model card.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Recuperacion de respuestas factuales sobre Belen: el modelo fue ajustado con pares pregunta-respuesta sobre altitud, distancia a Jerusalen y eventos de 2019, por lo que puede usarse como recuperador en un sistema de preguntas frecuentes turisticas de esa ciudad.
- Busqueda semantica en un corpus bilingue arabe-ingles: al heredar la naturaleza multilingue del modelo base, permite indexar documentos en ambos idiomas y consultar en cualquiera de ellos con similitud coseno.
- Deduplicacion de preguntas en un chatbot: agrupar consultas equivalentes de usuarios mediante clustering sobre los embeddings de 384 dimensiones.
- Clasificacion de intenciones en un asistente conversacional: entrenar un clasificador ligero sobre los embeddings para enrutar consultas a la respuesta adecuada.
- Mineria de parafrasis en un corpus de preguntas frecuentes: detectar formulaciones distintas de la misma pregunta para consolidar la base de conocimiento.
- Filtrado de respuestas candidatas en un pipeline RAG: usar el modelo como reranker ligero de baja latencia comparando la similitud entre la consulta y cada respuesta candidata.
- Prototipado rapido de sistemas de similitud en entornos con recursos limitados: los 117 millones de parametros y los pesos safetensors permiten ejecutarlo en CPU sin infraestructura especial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (117,6 millones de parametros); menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (el modelo es endpoints_compatible), y exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la secuencia maxima de 128 tokens, se espera una latencia de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embeddings | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daleelko-model | 117,6 M | 128 tokens | 384 | no disponible | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 117,6 M | 128 tokens | 384 | Apache 2.0 (segun el modelo base original) | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 | 568 M | 8192 tokens | 1024 | MIT | Hugging Face |

La comparativa se limita a datos estructurales; no hay resultados de benchmarks de daleelko-model que permitan comparar calidad. Frente a su modelo base, la unica diferencia documentada es el fine-tuning con 87 pares de frases; frente a all-MiniLM-L6-v2, daleelko-model tiene cinco veces mas parametros y la mitad de contexto; frente a bge-m3, ofrece una ventana de contexto 64 veces menor.

## Limitaciones y advertencias

- El dataset de entrenamiento tiene solo 87 muestras, lo que hace muy probable el sobreajuste al dominio concreto de Belen y una pobre generalizacion fuera de el.
- La ventana de contexto de 128 tokens limita el uso a frases o pasajes muy cortos; no es adecuado para documentos largos.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- No se declaran los idiomas soportados; el comportamiento multilingue se hereda del modelo base pero no esta verificado por el autor.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir similitudes erroneas y recuperar pasajes irrelevantes en dominios no vistos.
- Sesgos conocidos: no documentados por el autor; al entrenarse con un corpus muy pequeno y localizado, puede reflejar sesgos de ese corpus.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base en tareas generales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ralmashni129/daleelko-model
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos de Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
