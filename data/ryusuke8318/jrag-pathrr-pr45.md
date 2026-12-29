# ryusuke8318/JRAG-PathRR-pr45

## Resumen
JRAG-PathRR-pr45 es un modelo de reranking en japones desarrollado por el usuario ryusuke8318, obtenido mediante la media lineal de pesos del reranker ruri-v3-reranker-310m de cl-nagoya y dos variantes afinadas denominadas pr4 y pr5 (concretamente, 0,64 de ruri-v3-reranker-310m, 0,16 de pr4 y 0,20 de pr5). Resuelve la segunda etapa de puntuacion en pipelines de recuperacion aumentada por generacion (RAG) sobre Wikipedia en japones: dado un conjunto de candidatos devueltos por un retriever, reordena los fragmentos por relevancia para una consulta.

El modelo se construyo para el proyecto final del curso LLM講座2 2026, un concurso de RAG que combinaba busqueda sobre Wikipedia japonesa y generacion de respuestas con Qwen3.5-0.8B. Su relevancia actual radica en que ejemplifica una tecnica economica de mejora en recuperacion: el ajuste fino con datos sinteticos generados por reglas y la fusion de pesos ofrecen ganancias sin reentrenar desde cero. Con 315.203.329 parametros, arquitectura ModernBERT y licencia Apache-2.0, el modelo se limita al idioma japones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (tag modernbert) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ModernBERT de su base cl-nagoya/ruri-v3-reranker-310m, un encoder transformer modernizado de 315 millones de parametros entrenado por la Universidad de Nagoya como reranker sobre datos japoneses. JRAG-PathRR-pr45 no se entreno por gradiente desde la base: su resultado final es una combinacion lineal de pesos de tres checkpoints (ruri-v3-reranker-310m 0,64, pr4 0,16, pr5 0,20).

Los componentes pr4 y pr5 se afinaron con perdida BCE sobre pares positivos y negativos construidos automaticamente. Las consultas de segundo nivel se sintetizaron mediante reglas y plantillas (concatenando titulos de articulos de Wikipedia), sin generacion por LLM ni revision humana. Posteriormente se ejecutaron con la misma configuracion de recuperacion del entorno de competicion y las candidatas resultantes se etiquetaron como positivas o negativas segun reglas. Segun el autor, las preguntas y fragmentos de su conjunto de evaluacion propia no se incluyeron en el entrenamiento.

Los datos fuente empleados en la familia de checkpoints (segun la model card, solo parte se uso en este modelo): JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de fragmentos de Wikipedia japonesa distribuido en el concurso, todos convertidos y reformateados para tarea de reranking.

## Capacidades
- Reranking de fragmentos de texto en japones: reordena candidatos de una segunda etapa de recuperacion segun su relevancia a la consulta.
- Puntuacion de pares entre una consulta (que puede incluir un contexto de primer nivel concatenado) y un fragmento candidato.
- Procesamiento eficiente de secuencias gracias a la arquitectura ModernBERT heredada.
- Uso en pipelines de RAG multietapa: actua como componente intermedio entre el retriever y el generador.
- Idioma restringido al japones; no se declaran capacidades multilingues.
- No se documentan tool calling, generacion de texto, vision ni modo de razonamiento; es un encoder de reranking, no un modelo generativo.

## Casos de uso
- Segunda etapa de un pipeline RAG sobre Wikipedia japonesa: el retriever devuelve los 50-100 candidatos mas cercanos por similitud vectorial y el modelo los reordena por relevancia real antes de alimentar el contexto al LLM generador.
- Atencion al cliente sobre documentacion corporativa en japones: dado el manual de producto o la base de conocimiento, reordenar fragmentos por pertinencia para mejorar la precision de las respuestas con retrieval de dos etapas.
- Sistemas de busqueda empresarial con re-ranking local: desplegar el modelo en un servidor on-premise para reordenar resultados de Elasticsearch u OpenSearch sin depender de APIs externas.
- Mejora de respuestas de question answering sobre Wikipedia en japones: utilizar la puntuacion del reranker para filtrar fragmentos con baja relevancia (por ejemplo, umbral de puntuacion) y reducir alucinaciones del generador.
- Filtrado de contexto en agentes de investigacion: cuando un agente recupera fragmentos en varios pasos, JA-RAG-PathRR puede decidir si un nuevo fragmento es relevante para la consulta original y descartar ruido.
- Experimentacion academica en RAG multietapa: reproducir un basado en ModernBERT y demostrar la eficacia de la fusion de pesos y del entreno con datos sinteticos en entornos de baja computacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB de pesos; en BF16/FP16, unos 0,7 GB; asumiendo un factor de cuantizacion 4-bit, alrededor de 0,2-0,3 GB. Se suman las activaciones, que dependen de la longitud de secuencia.
- GPU adecuadas: el modelo cabe ampliamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, incluso en tarjetas con menos de 6 GB de VRAM. Tambien en A100, H100 y L4.
- Inferencia en CPU viable: el tamano de 315 M de parametros permita ejecutar en CPU con batchs pequenos.
- Despliegue: compatible con cualquier runtime que soporte el formato de Hugging Face (transformers, Text Embeddings Inference). Para datos de entrada pequenos, vLLM no resulta necesario y su soporte para reranker es variable; llama.cpp/Ollama requieren que exista una conversion a GGUF, que no esta publicada por el autor.
- Latencia y throughput: no disponibles. Como referencia no verificada, un encoder de 315M suele procesar cientos de pares por segundo en una RTX 4090 en BF16, pero el dato no esta publicado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr45 | 315 M | no disponible | japones | Apache-2.0 | Hugging Face (45 descargas) |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | japones | Apache-2.0 | Hugging Face (modelo base) |
| Jina reranker multilingue (orden de magnitud 0,3-0,6 B) | ~0,3-0,6 B | no disponible | multilingue | CC BY-NC o Apache segun version | Hugging Face |

No hay datos comparativos publicados que permitan afirmar que JRAG-PathRR-pr45 supere a ruri-v3-reranker-310m en benchmarks estandar; el autor indica que la mejora se evaluo en su propio conjunto de evaluacion en el contexto del curso.

## Limitaciones y advertencias
- Solo idioma japones: no se ha probado en otras lenguas; su uso en castellano u otro idioma no tiene soporte.
- Riesgo de alucinacion propio de la recuperacion: el modelo asigna puntuaciones, no genera contenido, pero una puntuacion erronea puede conducir a fragmentos irrelevantes en el contexto del LLM y a respuestas finales incorrectas.
- Sesgos derivados de los datos: el entreno usa versiones de JSQuAD, JaQuAD, JEMHopQA y Wikipedia japonesa con licencias CC BY-SA; los contenidos y sesgos de esos corpus pueden filtrarse a las puntuaciones.
- La construccion de datos sinteticos por reglas no garantiza la calidad de las etiquetas; el rendimiento puede degradarse fuera del dominio de Wikipedia y del esquema de recuperacion de dos etapas para el que se disenio.
- Licencia del modelo Apache-2.0, pero los datos de entrenamiento tienen licencias CC BY-SA; para redistribucion de los derivados conviene revisar las obligaciones de atribucion de los corpus fuente.
- No se publica informacion sobre cuantizaciones, longitud maxima de contexto ni evaluaciones independientes; para produccion seria necesario validar el comportamiento en el propio entorno de recuperacion.
- El proyecto nace como trabajo academico de un curso de 2026; el mantenimiento futuro no esta garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr45
- Modelo base cl-nagoya/ruri-v3-reranker-310m: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Datos cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
