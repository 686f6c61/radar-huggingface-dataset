# soylic/soylic-embeddings-leyes-mexicanas

## Resumen

Soylic Embeddings Leyes Mexicanas es un modelo de embeddings de frases especializado en recuperacion de informacion juridica mexicana. Lo desarrolla Soylic, un autor independiente, y se distribuye como un fine-tuning del modelo IBM Granite Embedding 97M Multilingual R2. Su proposito es generar representaciones vectoriales densas para busqueda semantica sobre corpus legislativos de Mexico, un dominio donde los embeddings generalistas suelen fallar por la terminologia tecnica, las referencias cruzadas entre articulos y la variacion dialectal del espanol juridico.

El modelo cuenta con 97.441.152 parametros (aproximadamente 97 millones) y una dimension de embedding derivada de la arquitectura ModernBERT del modelo base. Se publica en formatos safetensors y ONNX, con soporte para sentence-transformers y Text Embeddings Inference (TEI), y esta etiquetado como compatible con endpoints de Hugging Face.

Es relevante ahora porque cubre un nicho poco atendido: el retrieval juridico en espanol de Mexico con un modelo compacto que puede ejecutarse en CPU o GPU de consumo. Su licencia es no comercial (soylic-non-commercial-1.0) y el acceso esta restringido, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de ibm-granite/granite-embedding-97m-multilingual-r2 |
| Parametros totales | 97.441.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | es |
| Licencia | soylic-non-commercial-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en ModernBERT, heredado del modelo IBM Granite Embedding 97M Multilingual R2. ModernBERT incorpora mejoras sobre BERT clasico como attention con rotary positional embeddings, alternancia entre attention global y local, y mayor eficiencia en secuencias largas. Al ser un modelo de embeddings, produce un vector por texto de entrada para tareas de similitud semantica y recuperacion.

El fine-tuning se realizo sobre un dataset propio del autor, soylic/soylic-embeddings-leyes-mexicanas-dataset, orientado a derecho mexicano. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de contraste (por ejemplo, Multiple Negatives Ranking Loss) ni si hubo etapas de hard negative mining. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la especializacion de dominio.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para pipelines de retrieval.
- Busqueda semantica sobre textos legales en espanol de Mexico.
- Recuperacion densa (dense retrieval) para sistemas RAG sobre normativa.
- Calculo de similitud entre consultas y articulos, fracciones o considerandos.
- Soporte multilingue limitado al espanol segun la model card.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo de embeddings).

## Casos de uso

- Busqueda semantica en repositorios legislativos: indexar articulos de leyes federales y estatales y recuperar los mas relevantes ante una consulta en lenguaje natural, aprovechando el ajuste al vocabulario juridico mexicano.
- Sistemas RAG para asistencia legal: usar los embeddings como recuperador en un pipeline que alimente a un LLM generativo con articulos concretos, reduciendo alucinaciones al anclar la respuesta en texto normativo.
- Deteccion de normativa duplicada o contradictoria: comparar embeddings de articulos entre ordenamientos para identificar solapamientos o reformas equivalentes.
- Clasificacion y agrupamiento de documentos juridicos: agrupar tesis, jurisprudencias o expedientes por similitud tematica sin etiquetas previas.
- Asistentes de consulta para despachos: responder preguntas sobre requisitos, plazos o procedimientos localizando los articulos aplicables mediante similitud vectorial.
- Filtrado previo en pipelines de compliance: descartar rapidamente documentos irrelevantes antes de un analisis mas costoso con modelos mayores.
- Enriquecimiento de motores de busqueda internos: sustituir o complementar la busqueda por palabras clave en portales de transparencia y gacetas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 97M de parametros; en FP16 aproximadamente 0,2 GB de pesos, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), ONNX Runtime, y endpoints de Hugging Face por su compatibilidad declarada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y aceptable en CPU con ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| soylic-embeddings-leyes-mexicanas | 97M | no disponible | es | soylic-non-commercial-1.0 | Restringido |
| ibm-granite/granite-embedding-97m-multilingual-r2 (base) | 97M | no disponible | multilingue | no disponible | Publico |
| Embeddings multilingues generalistas (p. ej. familia multilingual-e5) | variable | variable | multilingue | variable | Publico |

La comparativa con alternativas especializadas en derecho mexicano no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la especializacion de dominio y la licencia mas restrictiva.

## Limitaciones y advertencias

- Licencia no comercial (soylic-non-commercial-1.0): no apta para uso comercial sin acuerdo con el autor.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de despliegues y la reproducibilidad.
- Solo espanol: no cubre otros idiomas ni variantes distintas del espanol juridico de Mexico.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud vectorial puede recuperar articulos formalmente parecidos y semanticamente incorrectos si el corpus de entrenamiento es limitado.
- Sesgos potenciales derivados del corpus legislativo utilizado, no documentados publicamente.
- Longitud de contexto no especificada: puede truncar articulos o documentos largos sin aviso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Comunidad muy pequena (3 descargas, 0 likes): poca validacion externa y soporte limitado.
- Fecha de creacion futura en los metadatos (2026-11-04): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soylic/soylic-embeddings-leyes-mexicanas
- Dataset: https://huggingface.co/datasets/soylic/soylic-embeddings-leyes-mexicanas-dataset
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
