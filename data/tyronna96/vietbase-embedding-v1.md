# TyronNA96/vietbase-embedding-v1

## Resumen

VietBase v1 es un modelo de embeddings de frases para vietnamita desarrollado por TyronNA96 y publicado en Hugging Face bajo licencia Apache-2.0. Con 33,8 millones de parametros y solo 34 MB en su version cuantizada a INT8, el modelo esta disenado para ejecutarse en CPU y generar representaciones vectoriales de 384 dimensiones a partir de textos de hasta 512 tokens, sin necesidad de prefijos ni segmentacion de palabras.

El modelo aborda un problema concreto del vietnamita: cuando los usuarios escriben sin diacriticos, con abreviaturas o con errores tipograficos, los modelos multilingues genericos como multilingual-e5-small degradan su rendimiento de recuperacion. VietBase v1 se entreno desde cero con tecnicas de aumento de datos (eliminacion aleatoria de diacriticos, abreviaturas y faltas) para mantener la calidad de recuperacion en texto administrativo y legal con escritura descuidada.

Su relevancia actual radica en que ofrece una alternativa ligera, entrenada especificamente para vietnamita, con mejoria sustancial frente a e5-small en busqueda de documentos legales cuando las consultas no llevan diacriticos, y con soporte de inferencia en CPU mediante ONNX a unos 9 ms por consulta en 4 hilos Xeon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 12 capas |
| Parametros totales | 33.730.281 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Dimensiones de embedding: 384. Vocabulario: 32.000 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas con 33,8 millones de parametros y un vocabulario de 32.000 tokens, orientado a feature extraction y similitud de frases. No requiere prefijos de tarea ni segmentacion de palabras en vietnamita.

El entrenamiento se realizo en dos fases. Primero, masked language modeling sobre 3.760 millones de tokens. Despues, 17.000 pasos de entrenamiento contrastivo con batch de 128, en los que las consultas se alteraron aleatoriamente eliminando diacriticos, aplicando abreviaturas o introduciendo errores ortograficos.

Los datos de entrenamiento provienen de FineWeb-2 (ODC-BY), Wikipedia y Wikisource en vietnamita (CC BY-SA), documentos legales vietnamitas (CC BY 4.0), WebFAQ (CC BY 4.0), SNLI (CC BY-SA 4.0) y MultiNLI (mayoritariamente OANC) traducidos con Qwen3.5-9B, ademas de preguntas generadas con Qwen3-4B.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y recuperacion de informacion.
- Busqueda y recuperacion de documentos con consultas escritas sin diacriticos, con abreviaturas o con errores de escritura.
- Extraction de entidades y clasificacion de temas tras fine-tuning, segun los resultados reportados por el autor.
- Soporte de textos de hasta 512 tokens sin segmentacion previa.
- Inferencia en CPU mediante ONNX Runtime en formato INT8.
- Compatibilidad con la libreria sentence-transformers.
- No soporta tool calling, generacion de texto, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda de documentos legales y administrativos: el modelo destaca cuando las consultas se escriben sin diacriticos (89% de acierto en el primer resultado frente al 13% de e5-small), por lo que es adecuado para consultas ciudadanas informales sobre tramites, sanciones o normativa.
- Atencion al ciudadano con texto tecleado de forma descuidada: los mensajes con abreviaturas obtienen un 92% de acierto en el primer resultado frente al 76% de e5-small, lo que lo hace util para sistemas de FAQs y mesas de ayuda.
- Recuperacion aumentada (RAG) en bases documentales vietnamitas: los embeddings de 384 dimensiones y el limite de 512 tokens permiten indexar y consultar fragmentos legales o administrativos con coste de computo bajo en CPU.
- Extraccion de entidades mediante fine-tuning: el modelo alcanza 0,962 tras fine-tuning frente a 0,740 de e5-small, lo que permite clasificar y extraer entidades de mensajes de oficina.
- Clasificacion de temas tras fine-tuning: 0,691 frente a 0,615 de e5-small, util para enrutar consultas o tickets hacia categorias predefinidas.
- Despliegue en entornos sin GPU: con 34 MB en INT8 y unos 9 ms por consulta en 4 hilos Xeon, puede ejecutarse en servidores modestos o en el borde.
- Filtrado y deduplicacion de corpus en vietnamita: la similitud de consultas y lineas de asunto reporta 0,936 en el conjunto de 3.000 pares, aunque en este caso e5-small obtiene mejor puntuacion (0,956).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (similitud coseno media, mejor cuanto mas alto):

| Tarea | VietBase v1 | e5-small |
|---|---|---|
| Pregunta → documento (388) | 0,892 | 0,719 |
| Pregunta → documento, conjunto reservado (100) | 0,860 | 0,670 |
| Extraccion de entidades (fine-tuning) | 0,962 | 0,740 |
| Clasificacion de temas (fine-tuning) | 0,691 | 0,615 |
| MLQA (fine-tuning) | 0,513 | 0,520 |
| Intencion en mensajes de oficina (276) | 0,612 | 0,659 |
| Linea de asunto → documento (3.000) | 0,936 | 0,956 |
| VN-MTEB (9 de 50 tareas) | 0,514 | 0,553 |

Acierto en primer resultado por estilo de escritura: sin diacriticos 89% frente al 13% de e5-small; abreviaturas 92% frente al 76%; estilos mixtos 89% frente al 83%; vietnamita estandar 88% frente al 86%; conversacional 93% frente al 97%.

El autor advierte que desarrollo usando los 388 pares de preguntas, las lineas de asunto y VN-MTEB, por lo que esas metricas pueden ser optimistas; el conjunto de 100 pares se reservo para evaluacion.

## Requisitos de hardware

- Inferencia en CPU viable: 34 MB en ONNX INT8 y unos 9 ms por consulta en 4 hilos Xeon.
- Inferencia en GPU no requerida; el modelo es lo bastante pequeno (33,8 millones de parametros) para caber en cualquier GPU consumer, incluidas integradas, e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers (PyTorch) y ONNX Runtime con tokenizers (soporte ONNX publishado en el repo).
- No se han publicado estimaciones de throughput en GPU ni latencias en hardware distinto del citado.

## Comparativa con modelos similares

| Aspecto | VietBase v1 | multilingual-e5-small |
|---|---|---|
| Parametros | 33,8 M | No disponible en la informacion proporcionada |
| Embedding | 384 dimensiones | No disponible |
| Contexto | 512 tokens | No disponible |
| Idiomas | Vietnamita | Multilingue |
| Licencia | Apache-2.0 | No disponible en la informacion proporcionada |
| Recuperacion sin diacriticos (primer resultado) | 89% | 13% |
| Recuperacion con abreviaturas | 92% | 76% |
| VN-MTEB (9 de 50 tareas) | 0,514 | 0,553 |
| Velocidad | ~9 ms/consulta en INT8 (4 hilos Xeon) | Similar segun el autor |

VietBase v1 es preferible para texto administrativo y legal vietnamita y para escritura descuidada; e5-small es mas seguro para busqueda cientifica o medica y cuando las consultas llevan siempre diacriticos. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el autor no ha probado el modelo para sesgos ni contenido danino.
- Riesgo de alucinacion: no aplica al ser un modelo de embeddings, pero las representaciones pueden reflejar sesgos de los datos de entrenamiento (FineWeb-2, Wikipedia, documentos legales, WebFAQ, SNLI, MultiNLI).
- Limitacion de idioma: entrenado exclusivamente para vietnamita.
- Limitacion de contexto: 512 tokens; los textos mas largos deben trocearse.
- Juegos de evaluacion creados por el autor con preguntas redactadas por IA y revisadas por el, no son registros reales de busqueda; los resultados de las tareas usadas durante el desarrollo pueden ser optimistas.
- En extraccion de entidades, una de las siete ejecuciones de e5-small colapso; sin ella, e5-small obtiene aproximadamente 0,82.
- Licencia Apache-2.0 con uso comercial permitido; el texto de entrenamiento conserva sus propias licencias (ODC-BY, CC BY-SA, CC BY 4.0).
- El modelo no tiene descargas ni likes en el momento de la ficha; no existe evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TyronNA96/vietbase-embedding-v1
- Demo en Spaces: https://huggingface.co/spaces/TyronNA96/vietbase-demo
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de documentos legales vietnamitas: https://huggingface.co/datasets/th1nhng0/vietnamese-legal-documents
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
