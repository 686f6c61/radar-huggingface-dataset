# OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1

## Resumen

OpenMed GTE-ModernBERT Biomedical Embedding Base v1 es un modelo de embeddings de frases especializado en recuperación de evidencia en literatura biomédica. Lo desarrolla OpenMed, organización que mantiene más de 2.300 modelos abiertos orientados a texto clínico y biomédico, y deriva del modelo base Alibaba-NLP/gte-modernbert-base mediante ajuste fino. Su función es convertir preguntas de investigación en inglés y pasajes tipo PubMed en vectores densos de 768 dimensiones, de modo que cada pregunta quede próxima en el espacio vectorial a los pasajes que la responden. Emplea la arquitectura ModernBERT, una variante de transformer encoder con atención de secuencia completa y ventanas locales alternadas, y cuenta con 149.014.272 parámetros reales según los pesos safetensors, lo que permite ejecutarlo incluso en CPU.

El modelo resuelve el problema de la búsqueda semántica frente a la búsqueda léxica en dominios biomédicos, donde la terminología especializada y las variaciones de formulación complican la coincidencia por palabras clave. Es relevante porque ofrece una alternativa Apache-2.0, ligera y desplegable en hardware propio, entrenada y evaluada específicamente sobre preguntas y pasajes biomédicos, con una longitud máxima de entrada de 384 tokens. Su entrenamiento y evaluación se realizaron a esa longitud, sin prefijos ni instrucciones, con pooling del primer token (CLS) y normalización L2 posterior.

La ficha se basa exclusivamente en la model card y en los metadatos publicados en Hugging Face; los detalles sobre composición exacta del dataset de entrenamiento y procesos de optimización no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), base Alibaba-NLP/gte-modernbert-base |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension del embedding | 768 |
| Pooling | primer token (CLS) + normalizacion L2 |
| Prefijos | ninguno |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde Alibaba-NLP/gte-modernbert-base y ajustado por OpenMed para la tarea de recuperación de pasajes biomédicos a partir de preguntas. La salida es un vector de 768 dimensiones de norma unitaria, obtenido mediante pooling del primer token (CLS) seguido de normalización L2; el producto escalar de dos vectores equivale a su similitud coseno. No se emplean prefijos ni instrucciones: preguntas y pasajes se codifican tal cual, en las mismas condiciones usadas en entrenamiento y evaluación. La longitud máxima de entrada es de 384 tokens, que es la longitud a la que se entrenó y evaluó.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. La model card únicamente indica que el modelo fue entrenado y evaluado por OpenMed sobre preguntas y pasajes biomédicos, y que la evaluación se realizó sobre 200 preguntas de desarrollo reservadas de BioASQ con 16.970 fragmentos. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de las propias de ModernBERT.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación densa (feature-extraction y sentence-similarity).
- Codificación de preguntas en inglés y pasajes biomédicos estilo PubMed en vectores de 768 dimensiones normalizados.
- Búsqueda semántica sobre corpus científicos y biomédicos.
- Recuperación pregunta-pasaje orientada a evidencia científica.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- Ejecutable en CPU, sin requerir GPU para inferencia.
- No soporta tool calling ni function calling (es un modelo de embeddings, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda de evidencia en PubMed: indexar un corpus de resúmenes o pasajes y codificar consultas clínicas para recuperar los fragmentos que responden a la pregunta, aprovechando la similitud coseno entre vectores normalizados.
- Sistemas de pregunta-respuesta biomédica (RAG): usar el modelo como recuperador en un pipeline de generación aumentada, donde los pasajes recuperados se pasan a un LLM generativo para sintetizar la respuesta.
- Revisión sistemática de literatura: agrupar y ordenar pasajes relevantes para una pregunta de investigación concreta, reduciendo el cribado manual de candidatos.
- Deduplicación y agrupación semántica de artículos: calcular similitudes entre resúmenes para detectar publicaciones redundantes o temáticamente próximas.
- Motor de búsqueda interno para repositorios documentales clínicos: desplegar el modelo en CPU para búsqueda semántica sobre guías clínicas o protocolos, sin depender de servicios externos.
- Clasificación y filtrado de candidatos en pipelines de curación: ordenar fragmentos por relevancia antes de un paso de anotación manual o de NER clínico.
- Enrutamiento de consultas a bases de conocimiento especializadas: usar la similitud entre la consulta y descripciones de colecciones para dirigir la búsqueda al índice adecuado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Recuperacion de pasajes de literatura biomedica | BioASQ (200 preguntas de desarrollo reservadas, 16.970 fragmentos) | NDCG@10 (known-positive) | 86,81 |
| Recuperacion de pasajes de literatura biomedica | BioASQ (200 preguntas de desarrollo reservadas, 16.970 fragmentos) | Recall@10 (known-positive) | 73,28 |
| Recuperacion de pasajes de literatura biomedica | BioASQ (200 preguntas de desarrollo reservadas, 16.970 fragmentos) | MRR@10 (known-positive) | 92,26 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB para los pesos (149 millones de parámetros), más memoria para activaciones y lote; en FP16 o BF16 se reduce a unos 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, tal como indica la model card.
- GPU recomendadas para despliegue de alto rendimiento: A100, H100 o L4 para servir lotes grandes; para uso individual, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), text-embeddings-inference, endpoints de Hugging Face; compatible con cuantización estándar de transformers, aunque el autor no documenta configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos comparables, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed GTE-ModernBERT Biomedical Base v1 | 149,0 M | 384 tokens | Apache-2.0 | en | Hugging Face |
| Alibaba-NLP/gte-modernbert-base | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | en | Hugging Face |
| Otros embeddings biomedicos (p. ej., BioBERT, PubMedBERT) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | en | Hugging Face |

No se han publicado en la informacion disponible comparaciones cuantitativas con estos modelos.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas en otros idiomas no están cubiertas por el entrenamiento declarado.
- Longitud máxima de entrada de 384 tokens: los pasajes o preguntas más largos se truncan, lo que puede perder información relevante.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en la model card).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperación de pasajes semánticamente próximos pero no pertinentes; conviene combinar con filtros o reranking.
- Sesgos potenciales derivados del corpus biomédico de entrenamiento (predominio de literatura en inglés y de determinadas áreas temáticas); no documentados por el autor.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de origen (PubMed, BioASQ) si se redistribuyen derivados.
- No se documentan procesos de evaluación de sesgos, robustez ni comportamiento fuera de dominio.
- El repositorio no incluye configuración de sentence-transformers; es necesario aplicar manualmente el pooling CLS y la normalización L2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/GTE-ModernBERT-Biomedical-Embedding-Base-v1
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Repositorio OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Paper de referencia citado en los tags (arXiv:2508.01630): https://arxiv.org/abs/2508.01630
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
