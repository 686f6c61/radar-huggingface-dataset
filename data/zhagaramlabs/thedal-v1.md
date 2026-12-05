# zhagaramlabs/thedal-v1

## Resumen

Thedal v1 es un modelo de embeddings multilingue de 278 millones de parametros desarrollado por Zhagaram Labs, un laboratorio sin animo de lucro centrado en tecnologia linguistica tamil. Se trata de un fine-tuning de `intfloat/multilingual-e5-base` especializado en recuperacion de informacion entre escrituras (cross-script): permite que una consulta escrita en alfabeto tamil, en tanglish romanizado (transliteracion latina del tamil) o en una mezcla de tamil e ingles recupere el mismo pasaje original en tamil.

El problema que resuelve es concreto y estaba mal cubierto por los modelos multilingues genericos: el modelo base obtenia un Recall@10 de solo 1,48% en consultas en tanglish y de 19,23% en consultas mixtas, lo que en la practica hacia inutilizable la busqueda semantica para una parte muy amplia de usuarios tamiles que escriben en caracteres latinos. Thedal v1 eleva esas cifras a 59,08% y 87,18% respectivamente, y en consultas en escritura tamil pasa de 56,61% a 96,38%.

Es relevante ahora porque cubre un nicho linguistico de unos 85 millones de hablantes con una licencia MIT permisiva, un coste de entrenamiento minimo (unos 5 minutos en una H100) y un formato directamente compatible con sentence-transformers y con Text Embeddings Inference, lo que facilita su despliegue en pipelines de RAG y busqueda existentes sin cambios de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), pooling medio con normalizacion L2 |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 512 tokens) |
| Dimension del embedding | 768 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | tamil (ta), ingles (en); tanglish como variante romanizada del tamil |
| Licencia | MIT (pesos y codigo); dataset CC BY 4.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder XLM-RoBERTa de 278 millones de parametros que produce embeddings de 768 dimensiones mediante mean pooling y normalizacion L2. Sobre esa base se aplica un fine-tuning con objetivo contrastivo InfoNCE (temperatura tau=0,05), usando negativos in-batch combinados con negativos duros lexicos y foneticos aislados por split para evitar filtraciones entre entrenamiento y evaluacion.

Los datos provienen del dataset `zhagaramlabs/thedal-tamil-retrieval`, con 29.298 pares de entrenamiento sobre 9.766 pasajes, 3.651 pares de validacion y 3.651 de test, con 0% de solapamiento de pasajes entre splits. El corpus esta compuesto por pasajes originales en tamil (no traducidos) procedentes del Thirukkural, IndicTTS, Project Madurai y Sangraha Web. El entrenamiento consistio en 3 epocas, tamano de lote 64, tasa de aprendizaje 2e-5 y precision bf16 sobre una unica NVIDIA H100, con un tiempo aproximado de 5 minutos. El modelo emplea los prefijos estandar de la familia E5 (`query:` para consultas y `passage:` para documentos), lo que es un requisito funcional, no opcional, para obtener el rendimiento reportado.

## Capacidades

- Generacion de embeddings de frases y pasajes de 768 dimensiones, normalizados L2, para similitud semantica y recuperacion densa.
- Recuperacion cross-script: una consulta en alfabeto tamil, en tanglish romanizado o mixta recupera el pasaje original en tamil.
- Busqueda semantica multilingue tamil-ingles dentro del mismo espacio vectorial.
- Compatibilidad nativa con sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- Uso como retriever en pipelines RAG y en sistemas de busqueda sobre corpus tamiles.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es exclusivamente un modelo de representacion, no generativo.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en corpus tamiles clasicos: indexar textos como el Thirukkural o Project Madurai y permitir consultas tanto en escritura tamil como en transliteracion latina, aprovechando el Recall@10 del 96,38% en escritura nativa.
- RAG sobre documentacion en tamil: como retriever en un pipeline de generacion aumentada, recuperando pasajes relevantes antes de pasarlos a un LLM generativo; el modelo esta optimizado para devolver el pasaje correcto entre miles de candidatos.
- Atencion al cliente en tanglish: usuarios que escriben en caracteres latinos pueden encontrar respuestas en articulos de ayuda escritos en tamil, cubriendo el salto de escritura que los embeddings genericos no resuelven.
- Busqueda interna en aplicaciones moviles: el tamano de 278M parametros y los embeddings de 768 dimensiones permiten indexar y consultar en CPU o GPU de gama media, con un coste de almacenamiento de aproximadamente 3 KB por pasaje en float32.
- Deduplicacion y agrupacion de contenido multilingue: detectar que dos textos escritos en sistemas de escritura distintos tratan el mismo tema, util para normalizar catalogos o bases de conocimiento.
- Moderacion y clasificacion de contenido: usar la similitud contra un conjunto de referencia de textos etiquetados para filtrar o clasificar contenido en tamil y tanglish sin depender de traduccion previa.
- Investigacion linguistica computacional: analisis de similitud fonetica y lexica entre formas romanizadas y formas en escritura tamil, gracias a los negativos duros foneticos usados en el entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre recuperacion en corpus completo de 12.200 pasajes originales en tamil y 3.651 consultas de test estrictamente no vistas (0% de solapamiento de pasajes), frente al modelo base sin fine-tuning:

| Slice | Metrica | multilingual-e5-base | Thedal v1 | Ganancia |
|---|---|---:|---:|---:|
| script=ta (n=1.217) | Recall@10 | 56,61% | 96,38% | +39,77 pp |
| script=ta (n=1.217) | MRR@10 | 45,28% | 91,65% | +46,37 pp |
| script=tanglish (n=1.217) | Recall@1 | 0,49% | 38,04% | +37,55 pp |
| script=tanglish (n=1.217) | Recall@10 | 1,48% | 59,08% | +57,60 pp |
| script=tanglish (n=1.217) | MRR@10 | 0,70% | 44,68% | +43,98 pp |
| script=mixed (n=1.217) | Recall@1 | 9,29% | 72,23% | +62,94 pp |
| script=mixed (n=1.217) | Recall@10 | 19,23% | 87,18% | +67,95 pp |
| script=mixed (n=1.217) | MRR@10 | 12,04% | 77,12% | +65,08 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,6 GB en fp16 y 1,1 GB en fp32 para los pesos; con overhead de activaciones y batches grandes, entre 1 y 2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA H100, pero la inferencia es viable en A100, L4, T4 y RTX 4090 sin problema.
- Cabe en GPU de consumo: si, en cualquier RTX con 4 GB o mas, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (soporte declarado de endpoints compatibles), y exportacion a ONNX u otros runtimes mediante las herramientas habituales de sentence-transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa de la clase de modelo, un encoder de 278M parametros procesa lotes de cientos de textos por segundo en una GPU moderna, pero no hay medicion publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thedal v1 | 278M | no disponible | ta, en (tanglish) | MIT | Fine-tuning especializado en cross-script tamil |
| intfloat/multilingual-e5-base | 278M | 512 tokens | ~100 idiomas | MIT | Modelo base; Recall@10 de 1,48% en tanglish |
| intfloat/multilingual-e5-large | 560M | 512 tokens | ~100 idiomas | MIT | Version mayor del mismo linaje, sin especializacion tamil |
| Modelos multilingues genericos (p. ej. LaBSE) | ~470M | 256 tokens | ~109 idiomas | Apache 2.0 | Buen rendimiento multilingue general, sin cobertura especifica de tanglish |

La comparativa de rendimiento directa solo esta publicada frente a `multilingual-e5-base`, con las ganancias detalladas en la seccion de benchmarks. No hay datos publicados que comparen Thedal v1 con e5-large ni con LaBSE en este conjunto de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento se compone de fuentes literarias y web tamiles concretas (Thirukkural, IndicTTS, Project Madurai, Sangraha Web); puede infrarrepresentar registros coloquiales, dialectos regionales o tamil moderno de redes sociales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede devolver pasajes semanticamente proximos que no respondan a la consulta, especialmente en tanglish, donde el Recall@10 es del 59,08% y no del 96% como en escritura nativa.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la model card; el modelo base admite 512 tokens, por lo que pasajes mas largos deben dividirse.
- Restricciones de licencia: pesos y codigo bajo MIT, sin restricciones para uso comercial; el dataset subyacente es CC BY 4.0 y requiere atribucion si se redistribuye.
- Caveat de produccion: es imprescindible usar los prefijos `query:` y `passage:` y normalizar los embeddings; omitirlos degrada el rendimiento de forma significativa.
- Cobertura limitada a tamil e ingles: no es un modelo multilingue general y no debe esperarse buen rendimiento en otros idiomas.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la comunidad sobre los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/thedal-v1
- Dataset y benchmark: https://huggingface.co/datasets/zhagaramlabs/thedal-tamil-retrieval
- Codigo de entrenamiento: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_thedal_v1.py
- Web del modelo: https://zhagaramlabs.com/models/thedal/
- Web del laboratorio: https://zhagaramlabs.com
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
