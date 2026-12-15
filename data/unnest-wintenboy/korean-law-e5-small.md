# unnest-wintenboy/korean-law-e5-small

## Resumen
korean-law-e5-small es un modelo de embeddings de frases (sentence-similarity) especializado en recuperación de normativa legal coreana. Lo publica el usuario unnest-wintenboy y se obtiene mediante un ajuste fino con LoRA del modelo multilingüe intfloat/multilingual-e5-small, con los pesos LoRA fusionados en el modelo final. Su propósito es comparar semánticamente preguntas en coreano con artículos de leyes y devolver el vector de similitud correspondiente.

El modelo resuelve el problema de la búsqueda semántica sobre textos legales en coreano, donde la terminología jurídica y las formulaciones formales dificultan la recuperación con modelos genéricos. Se ha entrenado con 321.361 pares de pregunta y artículo de ley extraídos del Centro Nacional de Información Legal del Ministerio de Legislación de Corea (law.go.kr) a través del proyecto legalize-kr.

Es relevante porque ofrece una alternativa ligera (117,6 millones de parámetros, 384 dimensiones) y con licencia MIT para construir sistemas de recuperación aumentada (RAG) sobre legislación coreana, con una variante ONNX cuantizada en int8 pensada para ejecución en CPU. El repositorio ocupa 0,6 GB e incluye los pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), basado en intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (variante ONNX en `onnx/quantized/`); pesos completos en precisión original |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo parte de intfloat/multilingual-e5-small, un encoder BERT multilingüe de 117,6 millones de parámetros que produce representaciones de 384 dimensiones. Sobre esa base se aplicó un ajuste fino con LoRA y posteriormente se fusionaron los pesos LoRA en el modelo final, de modo que la inferencia no requiere adaptadores separados.

El conjunto de entrenamiento consta de 321.361 pares construidos a partir de artículos de leyes descargados del Centro Nacional de Información Legal de Corea mediante legalize-kr. Los pares incluyen preguntas con su artículo de fundamento, títulos con su cuerpo de texto y relaciones de cita entre artículos. El uso previsto sigue la convención de E5: se antepone `query: ` a las preguntas y `passage: ` a los artículos, se trunca a 512 tokens y se calcula la media de los tokens excluyendo el padding, normalizando después el vector a longitud 1 para obtener un embedding de 384 dimensiones.

## Capacidades
- Generación de embeddings de frases para similitud semántica y recuperación de pasajes legales en coreano.
- Búsqueda semántica pregunta-artículo sobre normativa coreana.
- Recuperación de artículos por título y cuerpo, y por relaciones de cita entre artículos.
- Codificación de consultas y pasajes con prefijos `query: ` y `passage: ` propios de la familia E5.
- Soporte de inferencia en CPU mediante la variante ONNX cuantizada en int8.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling ni dispone de modo de pensamiento.

## Casos de uso
- Búsqueda semántica en un asistente legal coreano: el modelo convierte la pregunta del usuario en un vector de 384 dimensiones y recupera los artículos más afines de una base de normativa, sirviendo de etapa de recuperación en un pipeline RAG.
- Sistema de preguntas y respuestas sobre legislación: tras recuperar los artículos con este modelo, un LLM generativo redacta la respuesta citando las disposiciones encontradas.
- Detección de artículos relacionados por cita: aprovechando que el entrenamiento incluyó relaciones de cita entre artículos, el modelo puede ordenar disposiciones potencialmente aplicables a un caso concreto.
- Clasificación y agrupación de consultas legales: los embeddings permiten agrupar preguntas similares de un servicio de atención o de un registro de consultas para priorizar y enrutar casos.
- Recuperación en entornos con recursos limitados: la variante ONNX int8 permite desplegar la búsqueda en CPU, sin GPU, en servidores modestos o en el borde.
- Filtrado previo en pipelines de compliance: dado un texto o una consulta, recuperar los artículos candidatos antes de una revisión humana o de un análisis más costoso.
- Deduplicación y búsqueda de disposiciones equivalentes: comparar artículos entre versiones o fuentes de normativa mediante similitud coseno de sus embeddings.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 117,6 millones de parámetros; en precisión completa (fp32) ocupa aproximadamente 0,47 GB de pesos, y en fp16 alrededor de 0,24 GB, a lo que hay que sumar el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta `text-embeddings-inference`), ONNX Runtime mediante la variante `onnx/quantized/` en int8 para CPU, y endpoints compatibles.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Enfoque |
|---|---|---|---|---|---|
| korean-law-e5-small | 117,6 M | 512 tokens | 384 | MIT | Embeddings legales en coreano |
| intfloat/multilingual-e5-small | 117,6 M | 512 tokens | 384 | MIT | Embeddings multilingües generales |
| intfloat/multilingual-e5-base | no disponible | 512 tokens | 768 | MIT | Embeddings multilingües generales |

El modelo base multilingual-e5-small es la alternativa directa cuando no se necesita especialización legal; korean-law-e5-small añade el ajuste fino sobre 321.361 pares legales coreanos. No se dispone de datos de rendimiento comparativo publicados para cuantificar la mejora.

## Limitaciones y advertencias
- El propio autor advierte de que el orden de recuperación no garantiza la aplicabilidad del artículo ni su vigencia; hay que verificar la fecha de entrada en vigor y las excepciones en la fuente original del Ministerio de Legislación.
- Modelo exclusivamente de embeddings: no genera texto ni responde preguntas por sí mismo.
- Idioma limitado al coreano; el entrenamiento y el uso previsto son en coreano.
- Ventana de contexto de 512 tokens: los artículos o consultas más largos se truncan.
- Riesgo de falsos positivos semánticos: la similitud vectorial puede recuperar artículos formalmente parecidos pero no aplicables al caso.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de las fuentes de datos originales (law.go.kr y legalize-kr) si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción ni validación externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/unnest-wintenboy/korean-law-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Fuente de normativa: https://www.law.go.kr/
- Proyecto de extracción de normativa: https://github.com/legalize-kr/legalize-kr
