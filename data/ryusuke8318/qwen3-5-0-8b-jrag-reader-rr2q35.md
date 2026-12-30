# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2q35

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rr2q35 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (0,8 mil millones de parametros) desarrollado por el usuario ryusuke8318. Se trata de un modelo "lector" (reader) especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta junto con los fragmentos recuperados y genera la respuesta a partir de esa evidencia.

El modelo se creo para el concurso final del curso "LLM講座2 2026", en el que se evaluaba un sistema RAG que busca en Wikipedia japonesa y responde con Qwen3.5-0.8B. Su entrenamiento se hizo sobre pares pregunta-respuesta con los 8 fragmentos recuperados en el mismo orden que en produccion, filtrando solo las preguntas cuya respuesta aparecia en alguno de esos fragmentos. Los pesos finales son una media lineal de dos checkpoints: rlq (peso 0,65) y rr2q (peso 0,35), donde rr2q es un ajuste adicional con tasa de aprendizaje 5e-5 durante 1 epoca.

Es relevante como ejemplo de ajuste fino pequeno y barato (menos de 1000 millones de parametros, licencia Apache-2.0) para una tarea RAG concreta y de dominio cerrado, sin necesidad de modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; se asume transformer del linaje Qwen3.5, sin detalle en la informacion) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B, solo la etiqueta `qwen3_5` y el numero de parametros (873.438.784). El ajuste fino se realizo en dos etapas: primero un checkpoint denominado rlq y despues rr2q, obtenido a partir de rlq con tasa de aprendizaje 5e-5 y 1 epoca. Los pesos finales publicados son una media lineal con pesos 0,65 para rlq y 0,35 para rr2q.

El entrenamiento de rr2q uso preguntas de auto-wiki-qa y del conjunto de entrenamiento de JEMHopQA, pasadas por el mismo sistema de recuperacion que en produccion, conservando solo aquellas preguntas en las que alguno de los 8 fragmentos recuperados contenia la respuesta, y manteniendo el orden exacto de esos 8 fragmentos. Las preguntas y fragmentos de evidencia del conjunto de evaluacion propio no se incluyeron en el entrenamiento. Las fuentes de datos son JSQuAD (JGLUE), JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de fragmentos distribuido en el curso, todas con licencias CC BY-SA (3.0 o 4.0). Las preguntas de dos saltos se sintetizaron mediante reglas y plantillas que encadenan preguntas existentes por nombre de articulo, sin generacion por LLM ni correccion manual.

## Capacidades

- Generacion de respuestas extractivas y de lectura comprensiva sobre fragmentos de Wikipedia en japones.
- RAG de un solo salto y de dos saltos (preguntas compuestas encadenadas por articulo).
- Manejo de 8 fragmentos de contexto en el orden recibido, tal como se entreno.
- Generacion de texto en japones.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia japonesa en un pipeline RAG: el modelo recibe la pregunta y los 8 fragmentos recuperados y devuelve la respuesta, aprovechando que fue entrenado exactamente con ese formato y numero de fragmentos.
- Preguntas de dos saltos: dado que se entreno con preguntas compuestas sintetizadas por reglas, puede resolver consultas que requieren combinar informacion de dos articulos distintos presentes en el contexto.
- Sistemas de busqueda documental en japones: integrado como lector final de un motor de recuperacion (BM25, embeddings o hibrido) para corpus de articulos enciclopedicos.
- Prototipado de asistentes de conocimiento interno: al ser un modelo de 0,8B con licencia Apache-2.0, se puede desplegar en hardware modesto para pruebas de concepto de QA documental en japones.
- Evaluacion comparativa de pipelines RAG: sirve como baseline ligero para medir el impacto de cambios en el recuperador (numero de fragmentos, orden, filtrado) manteniendo fijo el lector.
- Generacion de conjuntos de datos de QA: puede usarse para responder preguntas sobre articulos y producir pares pregunta-respuesta etiquetados en japones a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 873 millones de parametros, en FP16 rondaria los 1,8 GB de pesos y en cuantizacion de 8 bits o 4 bits aproximadamente 0,9 GB y 0,5 GB respectivamente (estimacion orientativa, no publicada).
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer de gama media y alta (por ejemplo, RTX 3060 en adelante) y en A100/H100 sin problema.
- Cabe en GPU consumer: si, por el numero de parametros, aunque no hay datos oficiales de despliegue.
- Opciones de despliegue: no se documentan; al publicarse en safetensors, seria compatible con frameworks de inferencia estandar (vLLM, TGI, transformers), sin confirmacion en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rr2q35 | 873.438.784 | no disponible | Apache-2.0 | Lector RAG en japones |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | Apache-2.0 | Modelo generalista del que deriva |
| Alternativas de ~0,8B para RAG en japones | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es su modelo base Qwen/Qwen3.5-0.8B, del que hereda licencia y arquitectura.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para responder a partir de 8 fragmentos de Wikipedia japonesa; fuera de ese formato o dominio su rendimiento no esta garantizado.
- Idioma unico: solo japones (etiqueta `ja`); no hay soporte documentado para otros idiomas.
- Sesgos: al entrenarse con datos de Wikipedia y conjuntos derivados (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), puede heredar sesgos de esas fuentes; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad a la evidencia; en un lector RAG el riesgo de inventar respuestas no presentes en los fragmentos no esta cuantificado.
- Datos de entrenamiento con licencias CC BY-SA: las fuentes tienen clausulas de atribucion y comparticion igual, lo que puede afectar a la redistribucion de derivados si se interpretan como obras derivadas, aunque la licencia del modelo publicado es Apache-2.0.
- Sin resultados de benchmarks ni evaluacion publica: no hay numeros que permitan comparar su calidad frente a otros lectores.
- Numero de descargas muy bajo (36) y sin likes: modelo practicamente sin validacion por parte de la comunidad.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el manejo de entradas largas mas alla del formato de 8 fragmentos usado en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2q35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
