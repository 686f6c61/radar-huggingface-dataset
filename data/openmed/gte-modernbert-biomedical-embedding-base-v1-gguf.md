# OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1-GGUF

## Resumen

OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1-GGUF es la version cuantizada en formato GGUF de un modelo de embeddings densos orientado a recuperacion de literatura biomedica. Lo desarrolla OpenMed, un proyecto que publica modelos abiertos para texto clinico y biomedico, y deriva del modelo base OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1, a su vez ajustado a partir de Alibaba-NLP/gte-modernbert-base. Su funcion es convertir preguntas de investigacion o afirmaciones cientificas en vectores de 768 dimensiones normalizados, de modo que una busqueda por similitud coseno recupere resumenes relevantes de PubMed y corpus similares.

El modelo resuelve el problema de la busqueda semantica en dominio biomedico sobre hardware modesto: el fichero Q8_0 ocupa 160 MB y puede ejecutarse en CPU con llama.cpp o en cualquiera de las aplicaciones construidas sobre el. Con 149.014.272 parametros y una longitud maxima de entrada de 384 tokens, esta disenado para recuperacion de pasajes cortos, no para generacion de texto ni para razonamiento multi-turno. Es relevante ahora porque permite montar pipelines de RAG y busqueda semantica sobre articulos cientificos de forma completamente local, con licencia Apache-2.0, y con una fidelidad casi identica al modelo completo en formato float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT, con pooling del primer token |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 384 tokens (longitud de entrenamiento y evaluacion) |
| Tipos de cuantizacion | Q8_0 (160 MB) y F16 (300 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en float32 (596 MB) |

Datos adicionales de la model card: la salida son 768 numeros de longitud unitaria, de modo que el producto escalar de dos vectores equivale a su similitud coseno. No se usan prefijos especiales de consulta o documento. El pooling del primer token ya viene configurado en los ficheros.

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings de tipo encoder basado en ModernBERT, la variante moderna de BERT que emplea atencion rotatoria y posiciones alternas rapidas para soportar ventanas largas de forma eficiente. El modelo fue ajustado desde Alibaba-NLP/gte-modernbert-base mediante la receta GTE (General Text Embeddings) y especializado en pares pregunta o afirmacion a pasaje de literatura biomedica. La salida es un vector denso de 768 dimensiones con normalizacion L2, obtenido mediante pooling del primer token.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. Lo que si se documenta es el proceso de cuantizacion: la comparacion entre los ficheros GGUF y el modelo completo float32 se realizo con 300 afirmaciones cientificas de SciFact buscadas sobre 5.183 resumenes. Los token ids coincidieron en 5.482 de 5.483 textos, y el Q8_0 reproduce el primer resumen recuperado por el modelo completo en el 97,7 % de los casos, con un coseno medio de 0,9997 frente al modelo completo. El F16 coincide en el 100 % de los casos.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para similitud semantica y busqueda por recuperacion.
- Recuperacion de pasajes de literatura cientifica y biomedica a partir de preguntas de investigacion o afirmaciones.
- Busqueda semantica sobre corpus tipo PubMed o SciFact en local.
- Soporte de inferencia en CPU mediante llama.cpp y servidores compatibles con la API `/v1/embeddings`.
- Procesamiento de entradas de hasta 384 tokens, adecuado para resumenes y pasajes cortos.
- No dispone de generacion de texto, tool calling, modo de razonamiento ni capacidades multimodales.
- Solo ingles; no hay soporte multilingue documentado.

## Casos de uso

- Motor de busqueda semantica sobre PubMed en local: se indexan los resumenes en una base vectorial y se consulta con la pregunta de investigacion; el modelo devuelve los articulos mas proximos por coseno, ejecutandose en CPU con el fichero Q8_0.
- Pipeline RAG para asistencia clinica interna: se usa como recuperador para localizar pasajes relevantes antes de pasar el contexto a un modelo generativo, manteniendo los datos del paciente y la literatura dentro de la infraestructura propia.
- Deteccion de evidencia cientifica en revisiones sistematicas: dada una afirmacion extraida de una guia o protocolo, se recuperan los resumenes que la tratan, para que un revisor humano evalue si la respaldan o la contradicen.
- Agrupacion y deduplicacion de resumenes: al comparar los vectores de 768 dimensiones se pueden detectar articulos casi duplicados o construir clusters tematicos en una base de literatura.
- Sistemas de recomendacion de citas: dado un articulo, se calcula su embedding y se buscan los trabajos mas proximos del corpus para sugerir referencias relacionadas.
- Clasificacion zero-shot de textos biomedicos: comparando el embedding de un resumen con los de etiquetas o descripciones de categorias se puede asignar tematicas sin entrenamiento adicional.
- Integracion en el SDK de OpenMed: junto con las herramientas de de-identificacion y NER clinico del proyecto, sirve para construir buscadores sobre historiales o documentacion clinica ya anonimizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, mas alla de la evaluacion de fidelidad de cuantizacion descrita en la model card.

| Metrica | Q8_0 | F16 | Modelo completo (float32) |
|---|---|---|---|
| Tamano | 160 MB | 300 MB | 596 MB |
| Coincidencia de primer resumen recuperado (SciFact, 300 afirmaciones / 5.183 resumenes) | 97,7 % | 100 % | referencia |
| Coseno medio frente al modelo completo | 0,9997 | 1,0000 | referencia |
| Coincidencia de token ids (5.483 textos) | 5.482 de 5.483 | no disponible | referencia |

## Requisitos de hardware

- Inferencia en CPU: el fichero Q8_0 (160 MB) esta pensado para ejecutarse en CPU sin GPU; el modelo completo habria ocupado 596 MB en float32.
- VRAM estimada en GPU: no disponible de forma explicita; por tamano de pesos, el Q8_0 requiere del orden de 0,2 GB y el F16 del orden de 0,3 GB de memoria, mas la sobrecarga del runtime.
- Cabe en cualquier GPU consumer, incluida una RTX 4060 o inferior, y tambien en GPUs integradas.
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), aplicaciones basadas en llama.cpp y, para el modelo base en float32, frameworks tipo Hugging Face Transformers. vLLM, TGI u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible. Con una entrada maxima de 384 tokens y un modelo de 149 millones de parametros, el coste por documento es bajo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1-GGUF | 149.014.272 | 384 tokens | en | Apache-2.0 | GGUF (Q8_0, F16) |
| OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1 (modelo base) | no disponible | 384 tokens | en | Apache-2.0 | float32 (596 MB) |
| Alibaba-NLP/gte-modernbert-base | no disponible en la informacion | no disponible en la informacion | ingles (segun la model card) | Apache-2.0 | no disponible en la informacion |

No hay datos de rendimiento comparativo publicados en la informacion disponible, por lo que la eleccion entre estas variantes se reduce, segun la documentacion, al tamano de memoria y al soporte de llama.cpp.

## Limitaciones y advertencias

- No genera respuestas: recupera el pasaje mas proximo, pero no indica si un articulo respalda o contradice una afirmacion. La model card muestra que una afirmacion y su negacion recuperan como primer resultado el mismo resumen.
- Ventana limitada a 384 tokens: los documentos mas largos deben dividirse en pasajes y su representacion pierde informacion de contexto del articulo completo.
- Solo ingles; las consultas o pasajes en otros idiomas no estan soportados.
- Riesgos de sesgo propios del dominio biomedico y del corpus de entrenamiento, que no se han cuantificado en la documentacion.
- Aunque son modelos de embeddings, la similitud semantica no equivale a fidelidad factual; en aplicaciones clinicas se requiere validacion humana de las fuentes recuperadas.
- La cuantizacion Q8_0 no reproduce exactamente al modelo completo (97,7 % de coincidencia en el primer resultado); en casos de alta sensibilidad puede preferirse el F16.
- Licencia Apache-2.0: permite uso comercial y redistribucion, pero el modelo no incluye garantia clinica ni aprobacion regulatoria.
- Los metadatos del repositorio muestran 0 descargas y 0 likes, con fecha de creacion el 29 de diciembre de 2026 y una actualizacion en el mismo dia: conviene considerar el artefacto como muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1
- Modelo origen (Alibaba-NLP): https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete en PyPI: https://pypi.org/project/openmed/
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
- Dataset SciFact: https://github.com/allenai/scifact
