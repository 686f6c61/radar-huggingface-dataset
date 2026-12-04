# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2s_q50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rr2s_q50 es un ajuste fino del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318, orientado especificamente a tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo actua como "lector" (reader) dentro de un pipeline RAG: recibe una pregunta y un conjunto de fragmentos recuperados, y debe extraer o formular la respuesta a partir de esa evidencia. Fue creado para el concurso final del curso "LLM講座2 2026", cuyo enunciado consistia en responder preguntas buscando en Wikipedia japonesa.

Se trata de un modelo pequeno, con 873.438.784 parametros totales (aproximadamente 0,87 mil millones), lo que lo situa en la gama de modelos ligeros desplegables en hardware de consumo. El ajuste se realizo mediante un promedio lineal de pesos de dos variantes entrenadas (rlq al 50 % y rr2s al 50 %), donde rr2s proviene a su vez de un entrenamiento con tasa de aprendizaje 1e-4 durante 2 epocas sobre el checkpoint s3r8. El modelo base es de la familia Qwen3.5, de arquitectura transformer, aunque la informacion disponible no detalla los pormenores arquitectonicos de esa familia.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con 18 descargas y 0 likes en el momento de la consulta, especializado en un unico idioma (japones) y en una unica tarea (lectura extractiva en RAG). Resulta util como referencia para quienes construyan pipelines RAG en japones con modelos de menos de mil millones de parametros, pero no debe considerarse un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sufijo q50 del nombre alude al promedio de pesos, no a una cuantizacion) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con aproximadamente 0,87 mil millones de parametros. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto nativa del modelo base. El ajuste fino se realizo sobre pesos en formato safetensors y el repositorio ocupa 1,8 GB.

El entrenamiento combina dos linajes de checkpoints que despues se promedian linealmente al 50 %: por un lado "rlq" y por otro "rr2s". Este ultimo deriva de un checkpoint denominado s3r8, reentrenado con tasa de aprendizaje 1e-4 durante 2 epocas. Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA y el dataset cl-nagoya/auto-wiki-qa, todos ellos con licencias CC BY-SA, ademas del conjunto de fragmentos distribuido en el concurso (derivado de Wikipedia japonesa). El procedimiento de construccion del dataset "rr2" es notable: las preguntas de auto-wiki-qa y del split de entrenamiento de JEMHopQA se pasaron por el mismo sistema de recuperacion que se usaria en produccion, y solo se conservaron aquellas preguntas cuyo top-8 de fragmentos contenia la respuesta, manteniendo el orden original de esos ocho fragmentos. Las preguntas de dos saltos se sintetizaron mediante reglas y plantillas que encadenan preguntas existentes por titulo de articulo, sin generacion por LLM ni correccion manual. Segun el autor, ni las preguntas del conjunto de evaluacion propio ni el fichero de preguntas del concurso se incluyeron en el entrenamiento.

## Capacidades

- Generacion de respuestas extractivas y abstractivas en japones a partir de fragmentos de contexto recuperados.
- Lectura comprensiva de multiples fragmentos (hasta 8 documentos en el orden de recuperacion) para localizar la evidencia relevante.
- Manejo de preguntas de dos saltos (multi-hop) en japones, segun el diseno del dataset de entrenamiento.
- Respuesta a preguntas sobre contenido de Wikipedia japonesa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autonomo.
- No se documenta capacidad de vision, audio ni modo "thinking" explicito.
- Capacidad multilingue limitada al japones segun la etiqueta de idioma del repositorio.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo encaja como componente "reader" que recibe la pregunta del usuario y los fragmentos recuperados por un retriever y devuelve la respuesta; su entrenamiento con el top-8 en el orden real de recuperacion lo hace adecuado para ese formato exacto.
- Sistemas de preguntas y respuestas documentales en japones: para corpus internos con estructura similar a Wikipedia, puede adaptarse como lector extractivo siempre que se respete el formato de contexto empleado en el entrenamiento.
- Asistente de consulta de enciclopedias o bases de conocimiento japonesas: util en interfaces de busqueda donde se quiere una respuesta redactada en lugar de una lista de enlaces.
- Evaluacion y prototipado de pipelines RAG: al ser un modelo de menos de mil millones de parametros, permite iterar rapidamente sobre estrategias de recuperacion, reordenacion y formateo de contexto sin grandes costes de computo.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en una sola GPU de consumo, lo que facilita pruebas locales de sistemas de QA en japones.
- Investigacion sobre ajuste fino para RAG: el repositorio documenta con detalle la construccion del dataset (filtrado por presencia de respuesta en el top-8, sintesis por reglas de preguntas multi-hop), lo que lo convierte en una referencia metodologica reproducible.
- Generacion de respuestas multi-hop en japones: para preguntas que requieren combinar informacion de varios articulos, el entrenamiento especifico con preguntas encadenadas por titulo de articulo resulta pertinente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (EM, F1, MMLU, HumanEval ni similares) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU de consumo, incluidas las gamas de entrada con 6-8 GB.
- Opciones de despliegue: al estar en safetensors, requiere un runtime compatible con la arquitectura Qwen3.5 (por ejemplo, transformers). No se confirma disponibilidad de versiones GGUF para llama.cpp u Ollama, ni compatibilidad verificada con vLLM o TGI; habria que convertir los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rr2s_q50 | 873 M | no disponible | ja | Apache-2.0 | Ajuste especifico para RAG en japones |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingue | Apache-2.0 | Modelo generalista del que deriva |
| Otros lectores RAG en japones de tamano similar | no disponible | no disponible | ja | no disponible | No se dispone de datos verificables |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria; los datos de rendimiento del modelo ajustado no han sido publicados.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para leer fragmentos recuperados y responder en japones; su rendimiento fuera de ese formato o tarea puede degradarse notablemente.
- Idioma unico: la etiqueta de idioma es exclusivamente japones; no hay evidencia de competencia en castellano ni en otras lenguas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas en el contexto, especialmente si la evidencia recuperada no contiene la respuesta.
- Dependencia del recuperador: el entrenamiento asume un formato concreto (top-8 en el orden de recuperacion); cambiar el numero de fragmentos, el orden o el formato puede afectar al rendimiento.
- Sesgos: no documentados por el autor; al entrenarse sobre Wikipedia japonesa y datasets academicos, hereda los sesgos de esas fuentes.
- Licencia Apache-2.0 en los pesos, pero los datos de entrenamiento tienen licencias CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa); conviene revisar las obligaciones de atribucion si se redistribuye o se usa comercialmente.
- Madurez limitada: 18 descargas y 0 likes; sin validacion externa ni benchmarks publicados.
- Fecha de creacion futura en los metadatos (2026-11-29), lo que sugiere que la informacion puede ser incompleta o que el repositorio es muy reciente.
- Longitud de contexto no documentada: no es posible garantizar el manejo de contextos largos mas alla de los ocho fragmentos empleados en el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2s_q50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
