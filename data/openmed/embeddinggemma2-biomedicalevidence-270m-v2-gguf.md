# OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF

## Resumen

OpenMed EmbeddingGemma2 BiomedicalEvidence 270M v2 GGUF es la version cuantizada en formato GGUF de un modelo de embeddings densos especializado en recuperacion de evidencia biomedica: dada una pregunta medica, recupera el pasaje que la responde. Lo desarrolla OpenMed, que lo entrenó a partir de google/embeddinggemma-2 (Apache-2.0), y lo distribuye en dos ficheros listos para llama.cpp: Q8_0 (322 MB) y BF16 (558 MB).

El modelo tiene 271.002.648 parametros y produce vectores de 768 dimensiones normalizados a longitud unitaria, de modo que el producto escalar entre dos vectores es directamente su similitud coseno. La entrada maxima es de 512 tokens y el idioma soportado es exclusivamente ingles. Su relevancia practica esta en que permite montar un motor de busqueda semantica sobre literatura biomedica y preguntas frecuentes de salud en CPU, sin GPU.

El autor documenta de forma explicita el ambito en el que falla: el modelo esta afinado para preguntas que nombran la condicion (por ejemplo, "what is shingles?"), pero su rendimiento cae drasticamente cuando la consulta es una descripcion de sintomas sin nombrar la enfermedad. Los ficheros cuantizados se evaluaron sobre 1.966 preguntas de MedQuAD fuera de muestra frente a 15.139 respuestas, obteniendo NDCG@10 de 91,64 (Q8_0) y 91,60 (BF16) frente a 91,76 del modelo completo en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para generacion de embeddings densos (derivado de google/embeddinggemma-2); detalles de capas y atencion no disponibles |
| Parametros totales | 271.002.648 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | Q8_0 (322 MB), BF16 (558 MB); se descarto Q4_K_M por degradar mas del 5% de las primeras respuestas |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Dimension del embedding: 768, con norma unitaria. Prefijos obligatorios de entrenamiento: `task: search result \| query: ` para preguntas y `title: none \| text: ` para pasajes. Tarea declarada en el Hub: sentence-similarity / feature-extraction. Tamano del repositorio: 0,9 GB.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/embeddinggemma-2 orientado a recuperacion de "pregunta medica a respuesta" sobre corpus biomedicos, heredando la arquitectura encoder de EmbeddingGemma y su mecanismo de prefijos de tarea. OpenMed no publica en la model card detalles de numero de capas, dimensiones internas, atencion ni datos de entrenamiento (tokens, composicion del dataset o uso de RLHF/DPO): esa informacion no esta disponible.

Los datos si disponibles son de evaluacion y calibracion de la cuantizacion. Sobre el mismo conjunto de 1.966 preguntas de MedQuAD retenidas y 15.139 respuestas, la cuantizacion Q8_0 alcanza 91,64 de NDCG@10 con un 98,8% de coincidencia en la primera respuesta respecto al modelo completo, y BF16 obtiene 91,60 con un 99,0% de coincidencia; el modelo float32 de referencia marca 91,76. La variante Q4_K_M se construyo y se descarto porque alteraba la primera respuesta en mas del 5% de las preguntas, umbral fijado por el autor. El modelo exige respetar los prefijos de consulta y documento empleados durante el ajuste fino; sin ellos el comportamiento de recuperacion no esta garantizado.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones con norma unitaria para similitud coseno mediante producto escalar.
- Recuperacion de evidencia biomedica pregunta-respuesta: identifica el pasaje de la respuesta correcta cuando la consulta nombra una condicion.
- Busqueda semantica y sentence-similarity sobre corpus en ingles.
- Integracion como servidor de embeddings en llama.cpp (`llama-server` con la opcion `--embedding`) y en las aplicaciones construidas sobre llama.cpp.
- Compatibilidad con endpoints HTTP estilo `/v1/embeddings`.
- Ejecucion en CPU sin necesidad de GPU.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes ni capacidades multimodales: es un modelo de extraccion de caracteristicas.
- Multilingue: no; solo ingles.

## Casos de uso

- Busqueda de respuestas en preguntas frecuentes de salud: se indexan respuestas de un corpus tipo MedQuAD y se recupera el pasaje relevante para preguntas formuladas con el nombre de la condicion, con 91,64 de NDCG@10 y 512 tokens de entrada por consulta.
- RAG sobre literatura biomedica en entornos sin GPU: el fichero Q8_0 de 322 MB se sirve con `llama-server` en CPU y se usa como recuperador de primera etapa para alimentar a un modelo generador.
- Asistentes clinicos locales con requisitos de privacidad: al ejecutarse en hardware propio y sin llamadas a servicios externos, permite indexar documentacion interna (guia de practica clinica, fichas de producto) sin sacar los datos del centro.
- Soporte documental a profesionales sanitarios: busqueda semantica sobre protocolos y descripciones de tratamientos cuando la consulta incluye el termino clinico exacto ("Who should get the shingles vaccine?" devolvio la respuesta correcta con similitud 0,79 frente a 0,59 y 0,53 de los distractorios).
- Deduplicacion y agrupacion de contenido sanitario: los embeddings de 768 dimensiones permiten detectar pasajes con contenido equivalente en bases de conocimiento internas.
- Aplicaciones consumer health en dispositivos modestos: el modelo entra en un contenedor o portatil y sirve para buscar entre articulos de salud siempre que el usuario indique la condicion por nombre y no describa sintomas.
- Evaluacion comparativa de recuperadores: util como referencia ligera en ingles biomedico frente a modelos multilingues de mayor tamano como bge-m3 o Qwen3-Embedding-4B.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks generales (MMLU, HumanEval, GSM8K y similares); esos resultados no estan disponibles para un modelo de embeddings de este tipo. Los datos publicados son de recuperacion:

| Modelo | Fichero | Tamano | NDCG@10 (1.966 preguntas MedQuAD / 15.139 respuestas) | Coincidencia primera respuesta vs. modelo completo |
|---|---|---:|---:|---:|
| Este modelo | Q8_0 | 322 MB | 91,64 | 98,8% |
| Este modelo | BF16 | 558 MB | 91,60 | 99,0% |
| Modelo completo | float32 | 1.084 MB | 91,76 | - |

Prueba de consultas por sintomas sin nombrar la condicion (953 descripciones breves de 21 condiciones, mismo indice de 15.139 respuestas; acierto = pagina de esa condicion):

| Modelo | Correcta en primera posicion | En top 3 | En top 10 | Preguntas por nombre ("What is ...?"), correcta primera |
|---|---:|---:|---:|---:|
| Este modelo | 2,6% | 6,1% | 17,3% | 21 de 21 |
| google/embeddinggemma-2 (antes del fine-tuning) | 12,0% | 19,7% | 31,8% | 21 de 21 |
| BAAI/bge-m3 | 7,8% | 13,0% | 26,0% | 19 de 21 |
| Qwen/Qwen3-Embedding-4B | 23,3% | 33,7% | 47,7% | 21 de 21 |

## Requisitos de hardware

- VRAM no necesaria: el modelo se ejecuta en CPU. Los ficheros ocupan 322 MB (Q8_0) y 558 MB (BF16), por lo que el requisito de memoria es de ese orden.
- GPU: no disponible recomendacion especifica del autor; por tamano, cabe en practicamente cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) y en GPUs de centro de datos (A100, H100) con uso marginal, pero el caso de uso declarado es CPU.
- Despliegue: llama.cpp y aplicaciones derivadas; arranque documentado con `llama-server -hf OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF:Q8_0 --port 8080 --embedding -ub 2048`. No se documentan soportes para vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota operativa: `llama-server` no trunca pasajes largos, hay que recortar manualmente a 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| OpenMed EmbeddingGemma2 BiomedicalEvidence 270M v2 GGUF | 271 M | 512 tokens | Ingles | Apache-2.0 | GGUF en Hugging Face | NDCG@10 91,64 en MedQuAD; 2,6% de acierto top-1 en consultas por sintomas |
| google/embeddinggemma-2 | No disponible en la informacion | No disponible | No disponible | Apache-2.0 | Hugging Face | 12,0% top-1 en consultas por sintomas; 21 de 21 por nombre |
| BAAI/bge-m3 | No disponible en la informacion | No disponible | Multilingue | No disponible en la informacion | Hugging Face | 7,8% top-1 en consultas por sintomas; 19 de 21 por nombre |
| Qwen/Qwen3-Embedding-4B | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face | 23,3% top-1 en consultas por sintomas; 21 de 21 por nombre |

El modelo base google/embeddinggemma-2, el modelo sin cuantizar de OpenMed y los modelos completos de terceros no tienen ficha de parametros en la informacion proporcionada; los datos de rendimiento proceden del mismo experimento del autor. Frente a Qwen3-Embedding-4B, este modelo es claramente inferior en consultas por sintomas y comparable en consultas por nombre, a cambio de un fichero de 322 MB ejecutable en CPU.

## Limitaciones y advertencias

- Ambito restringido: no esta disenado para buscar por sintomas. Con 953 descripciones de sintomas sin nombrar la enfermedad, solo acierta la pagina correcta en primera posicion el 2,6% de las veces, por debajo del 12,0% del modelo base sin ajustar y muy por debajo del 23,3% de Qwen3-Embedding-4B. Este comportamiento es peor que el de su propio modelo de partida en esa tarea.
- Solo ingles: cualquier consulta o documento en castellano o en otro idioma queda fuera del ambito de entrenamiento declarado.
- Limite estricto de 512 tokens por entrada; `llama-server` no trunca automaticamente, de modo que es responsabilidad de la aplicacion partir los pasajes.
- Los prefijos `task: search result | query: ` y `title: none | text: ` son obligatorios; omitirlos aleja la inferencia de las condiciones de ajuste.
- Riesgo de falsos positivos en recuperacion: similitud coseno alta no implica que el pasaje conteste a la pregunta; en el ejemplo del autor el resultado correcto puntua 0,79 pero otros pasajes puntuan 0,59 y 0,53.
- Cuantizacion: Q8_0 pierde un 1,2% de coincidencias en la primera respuesta respecto al modelo completo; Q4_K_M no se publica por superar el umbral del 5% de cambios.
- Uso clinico: el autor no documenta validacion clinica, sesgos, tasas de alucinacion ni evaluacion frente a fuentes biomedicas reguladas; no debe usarse como sustituto de criterio medico.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se anaden restricciones adicionales conocidas.
- No se han publicado datos de sesgos, robustez ante texto adversario ni comportamiento en dominios distintos del biomedico.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2-GGUF
- Modelo base: https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2
- Perfil de OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Repositorio OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete en PyPI: https://pypi.org/project/openmed/
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
- BAAI/bge-m3 (comparativa): https://huggingface.co/BAAI/bge-m3
- Qwen/Qwen3-Embedding-4B (comparativa): https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Paper de EmbeddingGemma: no disponible en la informacion proporcionada
- Paper o blog del fine-tuning: no disponible en la informacion proporcionada
