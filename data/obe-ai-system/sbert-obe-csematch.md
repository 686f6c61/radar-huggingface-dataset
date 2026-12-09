# obe-ai-system/sbert-obe-csematch

## Resumen

sbert-obe-csematch es un modelo de embeddings de frases (sentence transformer de tipo bi-encoder) desarrollado por obe-ai-system para una tarea muy concreta: el emparejamiento semantico entre preguntas de examen y resultados de aprendizaje (Course Outcomes, CO) en el marco de la educacion basada en resultados (Outcome-Based Education, OBE) aplicada a ingenieria informatica. El modelo transforma preguntas y descripciones de CO en un espacio vectorial denso compartido de 384 dimensiones, de modo que la similitud coseno entre ambos permite asignar automaticamente cada pregunta al resultado de curso correspondiente.

Se trata de un ajuste fino de sentence-transformers/all-MiniLM-L6-v2, un transformer BERT de 6 capas, 12 cabezas de atencion y 384 dimensiones ocultas, con 22,7 millones de parametros totales y una longitud maxima de secuencia de 256 tokens. La version publicada corresponde a la iteracion v3.0 del ciclo de aprendizaje continuo del autor, entrenada sobre un dataset ampliado de 7.009 filas y 6.387 pares pregunta-CO, con una mejora declarada de la precision Top-1 del 54,6 % al 82,4 % respecto a la version anterior.

Su relevancia es acotada pero clara: no compite como modelo generalista, sino como componente especializado de un sistema mayor de evaluacion academica y acreditacion. Para equipos que construyan herramientas de mapeo curricular, analitica de evaluacion o generacion de informes de acreditacion en ingles, ofrece un encoder pequeno, rapido y desplegable en GPU de consumo que resuelve una tarea de recuperacion de informacion concreta con metricas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence Transformer bi-encoder (BERT, 6 capas, 12 cabezas, 384 dimensiones ocultas) con mean pooling y normalizacion L2 |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder clasico: una torre BERT de 6 capas y 384 dimensiones ocultas (heredada de all-MiniLM-L6-v2) seguida de una capa de pooling de media y una normalizacion L2 que produce embeddings densos de 384 dimensiones. La similitud entre pregunta y CO se calcula mediante producto escalar o similitud coseno, lo que permite precalcular los embeddings de los CO y reducir la inferencia en produccion a una unica codificacion de la consulta mas una busqueda vectorial.

El entrenamiento sigue un esquema de aprendizaje continuo (warm-start) sobre los pesos de una version previamente ajustada del autor, no desde el modelo base. Se uso la funcion de perdida MultipleNegativesRankingLoss con negativos duros en el lote, AdamW con learning rate 2e-5, weight decay 0,01, 4 epocas, batch size 32 y 80 pasos de warmup sobre un total de 800 pasos. El dataset OBE_Augmented_Dataset contiene 7.009 filas (preguntas de examen originales, tests de clase y variantes aumentadas) y se dividio 90/10 con agrupacion por pares (nombre de curso, CO) para evitar fuga de datos entre entrenamiento y validacion. El entrenamiento completo declara unas 2,4 minutos en una NVIDIA RTX 4050 con 6,4 GB de VRAM a 184,7 muestras por segundo, y una perdida final de entrenamiento de 0,6683.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, normalizados L2, optimizados para similitud coseno.
- Emparejamiento semantico pregunta-CO en el dominio de ingenieria informatica (estructuras de datos, redes, sistemas operativos, bases de datos, teoria de la computacion, etc.).
- Recuperacion de informacion densa (dense retrieval) sobre catalogos cerrados de resultados de aprendizaje.
- Extraccion de caracteristicas (feature-extraction) y busqueda vectorial sobre corpus preindexados.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo de razonamiento explicito, vision ni audio.
- El modelo incluye un widget de ejemplo con pares pregunta-CO que ilustra el tipo de correspondencia esperada.

## Casos de uso

- Mapeo automatico de preguntas de examen a resultados de curso: el modelo codifica cada pregunta y la compara contra los CO validos del curso correspondiente, devolviendo el candidato mas probable con precision Top-1 declarada del 82,4 % y Top-3 del 95,4 %; es adecuado porque el espacio de candidatos es pequeno y cerrado por curso.
- Asistencia a la acreditacion academica: dado un banco de preguntas historico, el modelo clasifica cada item segun el CO que evalua y genera la matriz de cobertura curricular exigida en informes de acreditacion, reduciendo la revision manual.
- Construccion de buscadores semanticos de resultados de aprendizaje: indexando los CO de todos los cursos en una base vectorial (FAISS, Qdrant, pgvector), el modelo permite consultas en lenguaje natural del tipo "que resultado cubre el diseno de datapath" y devuelve los CO mas proximos.
- Deteccion de huecos de cobertura en un examen: comparando los embeddings de las preguntas de una prueba con la lista de CO del curso, se identifican resultados no evaluados y se sugiere donde anadir items.
- Deduplicacion y agrupacion de preguntas: la similitud coseno entre embeddings permite detectar preguntas casi identicas en bancos grandes y agruparlas por tema mediante clustering, con un margen de separacion declarado de 0,214.
- Clasificacion de material docente y preguntas de estudiantes: integrado en un chatbot academico, el modelo enruta la consulta del alumno al resultado de aprendizaje o al recurso del curso mas relevante antes de invocar un LLM generativo.
- Preetiquetado en pipelines de anotacion: genera candidatos de CO para que un docente humano valide, acelerando la creacion de datasets etiquetados en nuevas asignaturas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (N=500, seed=42, 23 cursos), comparando el modelo ajustado con el base all-MiniLM:

| Metrica | Modelo base (all-MiniLM) | sbert-obe-csematch | Delta |
|---|---|---|---|
| Top-1 Accuracy | 54,60 % | 82,40 % | +27,80 puntos (+50,9 %) |
| Top-3 Accuracy | 88,60 % | 95,40 % | +6,80 puntos (+7,7 %) |
| Macro F1-Score | 47,90 % | 79,57 % | +31,67 puntos (+66,1 %) |
| Margen de separacion coseno | 0,089 | 0,214 | +0,125 (+139,6 %) |

Estos valores no estan verificados de forma independiente (verified: false en el model-index) y proceden de una evaluacion sobre el propio dataset del autor, por lo que deben interpretarse como resultados internos y no como una comparacion neutral con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 para los 22,7 millones de parametros; en la practica, unos 0,5-1 GB incluyendo buffers y batch pequeno.
- GPU recomendadas: cualquier GPU con 4 GB o mas; el autor entreno en una RTX 4050 con 6,4 GB. Para servir a gran escala, A10G, L4 o T4 son suficientes.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 4060, GTX 1660 y superiores; tambien funciona en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers (Python), Hugging Face Text Embeddings Inference (el tag text-embeddings-inference indica compatibilidad), endpoints de Hugging Face, y exportacion a ONNX para inferencia optimizada. Tambien es posible convertirlo a GGUF para llama.cpp, aunque el autor no publica esa variante.
- Latencia y throughput: el autor reporta 184,7 muestras por segundo en entrenamiento con una RTX 4050; en inferencia, con secuencias cortas y batch, se esperan miles de embeddings por segundo en GPU moderna y cientos en CPU. No se publican cifras oficiales de latencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Enfoque |
|---|---|---|---|---|---|
| sbert-obe-csematch | 22,7 M | 256 tokens | 384 | Apache 2.0 | Especifico de dominio OBE/CSE |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Embeddings generalistas en ingles |
| all-MiniLM-L12-v2 | 33,4 M | 256 tokens | 384 | Apache 2.0 | Embeddings generalistas, 12 capas |
| BGE-small-en-v1.5 | 33,4 M | 512 tokens | 384 | MIT | Embeddings generalistas, mejor retrieval |

Frente a los encoders generalistas, este modelo pierde polivalencia pero gana en la tarea concreta de emparejamiento pregunta-CO, segun los datos del propio autor. Para cualquier uso fuera del dominio OBE de ingenieria informatica en ingles, all-MiniLM-L6-v2, all-MiniLM-L12-v2 o BGE-small-en-v1.5 son alternativas mas robustas y con mayor soporte de la comunidad.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre preguntas y resultados de aprendizaje de ingenieria informatica en ingles; su rendimiento fuera de ese ambito no esta documentado.
- Idioma unico: no se declaran capacidades multilingues ni en castellano.
- Contexto corto: 256 tokens, insuficiente para documentos largos o descripciones extensas de resultados de aprendizaje.
- Riesgo de sobreajuste al dataset del autor: las metricas provienen de una evaluacion interna sobre el mismo corpus de entrenamiento, sin verificacion independiente.
- Sesgos potenciales derivados de la taxonomia de cursos y del banco de preguntas usado; puede infrarepresentar areas no presentes en el dataset.
- No es un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling; debe combinarse con un LLM si se necesita respuesta en lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el corpus propio antes de desplegarlo en produccion.
- Alucinacion en sentido estricto no aplica, pero si puede producir asignaciones erroneas de CO; se recomienda umbral de confianza y revision humana en flujos criticos de acreditacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obe-ai-system/sbert-obe-csematch
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentacion de Sentence-BERT: https://www.sbert.net
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MultipleNegativesRankingLoss / Sentence-BERT (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
