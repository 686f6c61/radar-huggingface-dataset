# NetworkIsLife/eu-policy-embedder

## Resumen

`eu-policy-embedder` es un modelo de embeddings de frases (sentence-transformers) desarrollado por el usuario NetworkIsLife, disenado especificamente para texto legal y de politicas publicas de la Union Europea en ingles. Se trata de un encoder BERT pequeno, de 6 capas, 384 dimensiones y 23,18 millones de parametros, entrenado **desde cero** (sin pesos preentrenados) sobre un corpus de aproximadamente 66.000 documentos de EUR-Lex y procedimientos del Parlamento Europeo.

El modelo resuelve un problema concreto: generar representaciones vectoriales de pasajes legales para tareas de modelado de topicos (estilo BERTopic) y similitud tematica basada en descriptores EuroVoc. A diferencia de los embeddings genericos multilingues, aqui el autor prioriza capturar la materia del texto (el "que se regula") por encima de la coincidencia lexica superficial.

Es relevante en el contexto actual de analisis masivo de normativa europea, donde herramientas de recuperacion y agrupacion documental necesitan vectores especializados. No obstante, su estado es de **research preview privado**: la evaluacion sigue en curso, no se ha ejecutado el split de test y la licencia aun no esta decidida, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (6 capas, 384 dimensiones), entrenado desde cero |
| Parametros totales | 23.182.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado; equivale a ~130 palabras) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/BF16; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no decidida; ver seccion de limitaciones) |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas y 384 dimensiones ocultas con tokenizador byte-level BPE de vocabulario 32k, entrenado integramente desde inicializacion aleatoria. El entrenamiento se divide en dos etapas: una primera fase de modelado de lenguaje enmascarado (MLM) de 3 epocas (111.000 pasos, batch 64) y una segunda fase de ajuste contrastivo con perdida InfoNCE (temperatura 0,05, batch 128, 5.000 pasos). En la fase contrastiva, el positivo de cada pasaje es otro pasaje del mismo documento, y los pasajes de documentos relacionados no se emplean como negativos, lo que evita penalizar similitudes tematicas legitimas.

Los datos proceden de actos juridicos de EUR-Lex en vigor, actos adoptados y propuestas de la Comision vinculadas a procedimientos del Parlamento Europeo: unos 66.000 documentos y aproximadamente 2,4 millones de pasajes de entrenamiento. Las copias y versiones de un mismo documento se mantuvieron en el mismo split (train/dev/test) para evitar fuga de informacion. El pooling es mean pooling estandar de sentence-transformers (incluyendo [CLS]/[SEP]) seguido de normalizacion L2; el autor documenta que la variante sin tokens especiales coincide con un coseno medio de 0,9997.

## Capacidades

- Generacion de embeddings de pasajes legales y de politicas publicas en ingles.
- Similitud semantica tematica orientada a descriptores EuroVoc.
- Modelado de topicos (integracion directa con BERTopic y ClassTfIdfTransformer).
- Recuperacion de pasajes a partir de titulos (title-to-passage retrieval).
- Agrupacion de documentos por materia regulatoria.
- Normalizacion L2 de embeddings para busqueda por similitud coseno.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un encoder de representaciones.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- **Modelado de topicos de normativa europea**: alimentar BERTopic con pasajes de EUR-Lex para descubrir agrupaciones tematicas (medio ambiente, fiscalidad, agricultura) sin etiquetado previo; el autor documenta una mejora de +0,048 en Jaccard@10 frente a TF-IDF + SVD.
- **Recuperacion de pasajes por titulo**: dado el titulo de una norma, localizar los pasajes relevantes del cuerpo legal; el modelo alcanza un MRR de 0,682 frente a 0,490 de TF-IDF, lo que lo hace util en interfaces de consulta documental.
- **Construccion de indices de similitud tematica**: generar un indice vectorial de pasajes legales para agrupar normas por materia regulatoria y detectar solapamientos entre directivas y reglamentos.
- **Enriquecimiento de metadatos EuroVoc**: sugerir descriptores tematicos automaticamente comparando el embedding de un pasaje con el de descriptores de referencia, como apoyo a la catalogacion manual.
- **Analisis de produccion legislativa**: agrupar propuestas de la Comision y actos adoptados por area tematica para estudios de politica regulatoria, siempre que la tarea no dependa de coincidencia lexica exacta.
- **Deduplicacion tematica de corpus**: identificar pasajes con contenido sustantivo equivalente en documentos distintos, filtrando duplicados antes de pipelines de analisis o entrenamiento.
- **Prototipado de buscadores internos de normativa**: desplegar un servicio de embeddings via text-embeddings-inference (el modelo es compatible con endpoints) para busquedas semanticas sobre repositorios legales internos en ingles.

## Benchmarks y rendimiento

Evaluacion en el split de desarrollo (el split de test aun no se ha ejecutado):

| Tarea | Este modelo | TF-IDF + SVD | Diferencia [IC 95%] |
|---|---|---|---|
| Vecinos tematicos, pasaje (EuroVoc Jaccard@10) | 0,378 | 0,330 | +0,048 [+0,045, +0,052] |
| Vecinos tematicos, documento | 0,410 | 0,397 | +0,012 [+0,009, +0,015] |
| Titulo a pasajes (MRR) | 0,682 | 0,490 | +0,192 [+0,169, +0,214] |
| Propuesta a acto adoptado (MRR) | 0,627 | 0,898 | -0,271 [-0,309, -0,237] |

La linea base aleatoria en vecinos tematicos es aproximadamente 0,10. El autor senala que la tarea propuesta-a-acto es eminentemente lexica, donde TF-IDF resulta superior.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,18 M de parametros, ~93 MB de pesos); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes moderados.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (compatible con endpoints segun los tags), y cualquier runtime que cargue safetensors de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| eu-policy-embedder | 23,18 M | 256 tokens | Ingles | other (no decidida) | Legal UE, entrenado desde cero |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Ingles | Apache 2.0 | Embeddings genericos |
| multi-qa-MiniLM-L6-cos-v1 | ~22,7 M | 256 tokens | Ingles | Apache 2.0 | Recuperacion de preguntas |
| TF-IDF + SVD (linea base) | no aplica | no aplica | no aplica | no aplica | Lexico estadistico |

La comparativa con all-MiniLM-L6-v2 y multi-qa-MiniLM-L6-cos-v1 es por tamano y categoria (encoders pequenos de embeddings), no por rendimiento en dominio legal: no se han publicado resultados de benchmarks cruzados en la informacion disponible. Frente a TF-IDF, el modelo mejora en tareas tematicas pero pierde en tareas de coincidencia lexica.

## Limitaciones y advertencias

- Solo cubre texto legal y de politicas de la UE en ingles; no se ha probado en otros dominios ni idiomas.
- Codifica la materia mas que la redaccion: es peor que TF-IDF para localizar un documento concreto (por ejemplo, el acto derivado de una propuesta).
- Algunos topicos agrupan pasajes por forma juridica (listas, tablas, disposiciones finales) en lugar de por materia.
- La evaluacion usa EuroVoc como proxy de la materia; la evaluacion humana esta en curso y no hay cifras del split de test.
- Estado de research preview privado: no apto para produccion sin validacion adicional.
- Licencia aun no decidida: el contenido de EUR-Lex es reutilizable con atribucion (Decision 2011/833/EU), pero debe verificarse la licencia de los corpus del Parlamento Europeo antes de cualquier publicacion. El uso comercial no esta garantizado.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero los embeddings pueden producir agrupaciones erroneas en textos fuera de dominio.
- Contexto limitado a 256 tokens: los documentos largos se truncan y deben dividirse en pasajes de ~130 palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NetworkIsLife/eu-policy-embedder
- Libreria sentence-transformers: https://www.sbert.net/
- BERTopic: https://maartengr.github.io/BERTopic/
- EUR-Lex: https://eur-lex.europa.eu/
- Decision 2011/833/EU (reutilizacion de documentos de la Comision): https://eur-lex.europa.eu/eli/dec/2011/833/oj
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
