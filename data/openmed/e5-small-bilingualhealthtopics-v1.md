# OpenMed/E5-Small-BilingualHealthTopics-v1

## Resumen

OpenMed E5-Small-BilingualHealthTopics-v1 es un modelo de embeddings de frases desarrollado por OpenMed, un proyecto que publica modelos abiertos para texto clinico y biomedico. Se trata de un fine-tuning de `intfloat/multilingual-e5-small` especializado en una tarea muy concreta: la busqueda cruzada de temas de salud entre ingles y espanol. Dado un nombre de tema sanitario en un idioma (incluyendo sinonimos, terminos coloquiales o abreviaturas), el modelo devuelve el titulo del tema equivalente en el otro idioma.

El modelo transforma nombres cortos de temas de salud en vectores densos de 384 dimensiones y longitud unitaria, de modo que la similitud coseno entre un alias de consulta y el titulo de un tema resulta maxima cuando ambos describen el mismo concepto. Esta pensado para catalogos bilingues de temas de salud como los de portales de informacion al paciente, y esta entrenado y evaluado sobre temas de MedlinePlus.

Con 117,7 millones de parametros, licencia Apache-2.0 y capacidad de ejecucion en CPU, es un modelo ligero y facil de desplegar. Su relevancia actual radica en la combinacion de tamano reducido, soporte bilingue ingles-espanol y especializacion en dominio sanitario, un nicho donde los embeddings genericos suelen fallar en la alineacion cruzada de terminologia medica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 (117,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (longitud de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, ejecutable en CPU en fp32) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 (longitud unitaria, pooling mean + normalizacion L2) |
| Prefijos requeridos | `query: ` para la consulta, `passage: ` para los titulos |
| Libreria | sentence-transformers |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un transformer encoder de tipo BERT con 117,7M de parametros y vocabulario multilingue. Sobre esa base, OpenMed realiza un fine-tuning orientado a la recuperacion densa cruzada de temas de salud. La codificacion evaluada consiste en truncado a 192 tokens, mean pooling sobre los tokens reales (respetando la mascara de atencion) y normalizacion L2 para obtener vectores de longitud unitaria, de forma que el producto escalar equivale a la similitud coseno.

El modelo emplea el esquema de prefijos de la familia E5: `query: ` antes del alias que se busca y `passage: ` antes de cada titulo de tema. El entrenamiento y la evaluacion se realizan sobre temas de salud de MedlinePlus, con 768 nombres de desarrollo y 1.016 titulos por idioma. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, ya que se trata de un encoder de recuperacion, no de un modelo generativo.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones con normalizacion L2.
- Recuperacion semantica cruzada ingles-espanol de temas de salud (y viceversa).
- Manejo de sinonimos, terminos coloquiales y abreviaturas como entrada de consulta.
- Busqueda por similitud coseno sobre catalogos de titulos de temas sanitarios.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de retrieval y busqueda semantica.
- Compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Catalogos bilingues de informacion al paciente: dado un termino coloquial en ingles ("Cyclones"), el modelo recupera el titulo espanol correspondiente ("Huracanes") para enlazar articulos equivalentes entre las versiones inglesa y espanola de un portal sanitario.
- Enrutamiento de consultas en portales de salud: un usuario escribe un sintoma o nombre de enfermedad en su idioma y el sistema lo mapea al tema canonico del catalogo, gracias a la alineacion cruzada de embeddings.
- Normalizacion de terminologia clinica: convertir variantes y sinonimos de nombres de enfermedades en un identificador de tema unico, usando la similitud coseno contra los titulos de referencia.
- Busqueda semantica en bases de conocimiento sanitarias: indexar titulos con el prefijo `passage: ` y consultar con `query: ` para recuperar los temas mas relevantes en un motor vectorial.
- Sistemas de traduccion asistida de etiquetas medicas: emparejar etiquetas de temas entre corpus ingleses y espanoles para construir glosarios alineados.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU y ocupar 0,5 GB, es adecuado para servicios edge o contenedores pequenos que necesiten busqueda bilingue de temas de salud sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de desarrollo de temas de salud de MedlinePlus (768 nombres, 1.016 titulos por idioma):

| Metrica | Valor |
|---|---|
| Recall@10 (media de ambas direcciones) | 72,16 |
| Recall@10 (ingles a espanol) | 68,39 |
| Recall@10 (espanol a ingles) | 75,94 |
| MRR (media de ambas direcciones) | 57,25 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estas mismas metricas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 117,7M de parametros; ejecutable directamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la codificacion por lotes.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, transformers con PyTorch, Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder pequeno con entradas de 192 tokens, la codificacion por lotes es rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| OpenMed E5-Small-BilingualHealthTopics-v1 | 117,7M | 192 tokens | en, es | Apache-2.0 | Especializado en temas de salud bilingues |
| intfloat/multilingual-e5-small (base) | 117,7M | hasta 512 tokens | multilingue | MIT | Embeddings genericos multilingues, sin especializacion sanitaria |
| Otros modelos de embeddings medicos bilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada; el autor solo publica metricas del propio modelo.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para nombres cortos de temas de salud; no es un modelo generativo ni un asistente conversacional.
- La longitud de entrada esta limitada a 192 tokens, la longitud de entrenamiento y evaluacion; textos mas largos se truncan.
- Solo soporta ingles y espanol; no cubre otros idiomas pese a que el modelo base sea multilingue.
- Requiere el uso estricto de los prefijos `query: ` y `passage: `; omitirlos degrada la calidad de la recuperacion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de confusion entre temas clinicamente proximos en dominios muy especializados; conviene validar en el catalogo concreto de uso.
- No se documentan sesgos especificos, pero al derivar de un modelo multilingue generico puede heredar sesgos de representacion de la base.
- Licencia Apache-2.0, que permite uso comercial con atribucion; no obstante, el modelo no debe usarse como herramienta de diagnostico medico sin supervision profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/E5-Small-BilingualHealthTopics-v1
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper E5 (arXiv:2212.03533, referenciado en tags como arXiv:2402.05672): https://arxiv.org/abs/2402.05672
- Paper relacionado (arXiv:2508.01630): https://arxiv.org/abs/2508.01630
- OpenMed en X: https://x.com/OpenMed_AI
