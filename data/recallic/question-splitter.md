# Recallic/question-splitter

## Resumen

Recallic question splitter (v5) es un modelo encoder pequeno de 33 millones de parametros, obtenido mediante fine-tuning de BAAI/bge-small-en-v1.5, que realiza una tarea muy concreta: token classification para descomponer preguntas multi-hop en ingles. Dada una pregunta con anidamiento, el modelo marca la frase interna mas profunda (la que debe resolverse primero) y una segunda salida indica si esa frase designa a una persona. No genera texto ni es un modelo de lenguaje: solo senala que tokens de la pregunta forman la subconsulta.

Lo desarrolla Recallic, una capa de memoria para agentes de IA, y es el modelo que hay detras de `recall.split`. Su relevancia es practica: permite responder preguntas anidadas mediante busquedas secuenciales en hechos almacenados sin invocar a un LLM, reduciendo coste y latencia. Se distribuye en formato ONNX para inferencia en CPU con ONNX Runtime (unos 3 ms por pregunta segun la model card) y esta pensado como componente opt-in dentro de un pipeline de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning de BAAI/bge-small-en-v1.5) |
| Parametros totales | 33 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64 tokens de pregunta |
| Tipos de cuantizacion | No disponible (pesos ONNX; el modelo base se distribuye cuantizado, pero no se detallan esquemas para este fine-tuning) |
| Idiomas soportados | Ingles |
| Licencia | Functional Source License 1.1, ALv2 Future License (FSL-1.1-ALv2); el modelo base es MIT |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT pequeno (bge-small-en-v1.5) adaptado a token classification con dos cabezas: una de span extraction (puntuaciones de inicio y fin por token) y otra binaria que predice si la frase marcada representa a una persona. La decodificacion selecciona el par (i, j) con mayor `start[i] + end[j]`; si ningun par supera la puntuacion del primer token, no se marca nada. La implementacion completa de decodificacion esta en `splitter.py` del repositorio de Recallic.

El entrenamiento se realizo sobre 105.000 preguntas sinteticas en ingles, con profundidades de uno a tres pasos, generadas a partir de plantillas y listas de relaciones; el 15% de las relaciones se reservo como hold-out. No se utilizaron datos de usuarios. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con la naturaleza de token classification del modelo.

## Capacidades

- Deteccion de la frase anidada mas interna en preguntas multi-hop en ingles.
- Clasificacion binaria de si la frase marcada designa a una persona (`who > 0`).
- Inferencia rapida en CPU via ONNX Runtime (aproximadamente 3 ms por pregunta).
- Funcionamiento sin llamadas a LLM: solo senala spans de la pregunta.
- Procesamiento iterativo: al marcar una frase por vez, las preguntas mas profundas se resuelven ejecutando el modelo de nuevo tras cada busqueda.
- No genera texto, no responde preguntas y no realiza tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Resolucion de preguntas multi-hop en una capa de memoria: el modelo marca la subconsulta interna, Recallic la busca en hechos almacenados, sustituye la respuesta en la pregunta y la relee, encadenando busquedas sin LLM. En el conjunto ciego 8, las preguntas multi-hop pasaron de 1 correcta a 85 correctas de 120 al activar el splitter.
- Agentes de IA con memoria estructurada: integrado como paso previo de recuperacion (`RECALLIC_SPLIT=1`), permite que un agente resuelva preguntas anidadas ("quien dirige la empresa que fabrica el Model 3") consultando hechos en varios saltos.
- Sistemas de QA sobre grafos de conocimiento: descomponer la pregunta en subconsultas antes de lanzar queries al grafo, reduciendo la necesidad de un LLM planificador.
- Clasificacion de entidades persona en subconsultas: la segunda salida permite enrutar la busqueda a indices de personas cuando la frase marcada las representa.
- Enrutamiento de consultas en pipelines RAG: decidir si una pregunta es de un solo salto o requiere descomposicion, y extraer la subconsulta a resolver primero.
- Evaluacion y depuracion de pipelines de recuperacion: como componente ligero para analizar como se descomponen las preguntas y donde falla la recuperacion multi-hop.
- Preprocesado de bajo coste en produccion: al ejecutarse en CPU en milisegundos y sin GPU, es adecuado para servicios de alta concurrencia donde no se quiere pagar una llamada a un LLM solo para planificar la consulta.

## Benchmarks y rendimiento

Resultados medidos dentro de Recallic sobre conjuntos ciegos de preguntas, con 6.000 hechos almacenados por conjunto y respuesta propia de Recallic sin LLM (correcto / incorrecto / declinado):

| Conjunto 8 (ciego) | Default (splitter off) | Split on |
|---|---|---|
| Single-hop (60) | 42 / 4 / 14 | 47 / 6 / 7 |
| Multi-hop (120) | 1 / 14 / 105 | 85 / 15 / 20 |

En total, 89 respuestas correctas mas y 3 incorrectas mas al activar el splitter, motivo por el que permanece desactivado por defecto. Los nuevos errores single-hop provienen de posesivos leidos como anidados ("What is the country of the Orinoco's source?").

Resultados de conjuntos ciegos anteriores:

| Conjunto | Multi-hop con splitter | Notas |
|---|---|---|
| Set 7 | 93 / 18 / 9 de 120 | Sin cambios en single-hop; redaccion cercana al entrenamiento |
| Set 6 (v3) | 46 de 120 correctas | Antes del reentrenamiento; cuatro single-hop peores |

Latencia: el tiempo mediano de recuperacion en preguntas multi-hop aproximadamente se duplica (set 8: 280 -> 513 ms; tres busquedas en lugar de una).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque es innecesario; el modelo es de 33M de parametros y el repositorio ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (CPU), integrado en Recallic mediante `RECALLIC_SPLIT=1`; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 3 ms por pregunta en CPU segun la model card; el impacto en el pipeline completo de recuperacion multi-hop es el descrito en la seccion de benchmarks.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de descomposicion de preguntas o token classification para multi-hop en la informacion proporcionada. Como referencia estructural, el modelo base BAAI/bge-small-en-v1.5 es un encoder de 33M de parametros con licencia MIT, mientras que este fine-tuning anade cabezas de span extraction y clasificacion de persona bajo licencia FSL-1.1-ALv2. No se conocen alternativas directas comparables en los datos disponibles.

## Limitaciones y advertencias

- Solo ingles; las preguntas deben tener como maximo 64 tokens.
- Entrenado con redaccion sintetica: formulaciones inusuales pueden quedar sin marcar (la pregunta se responde como antes) o, con menor frecuencia, marcarse una pregunta de un solo paso.
- Marca una sola frase cada vez; las preguntas mas profundas requieren ejecutar el modelo de nuevo tras cada busqueda.
- Los posesivos pueden interpretarse erroneamente como anidamiento, generando errores en preguntas single-hop.
- Al activarlo se incrementan las respuestas incorrectas (3 mas en el set 8), por lo que esta desactivado por defecto en Recallic.
- Licencia FSL-1.1-ALv2: uso permitido salvo para un producto o servicio comercial competidor; pasa a Apache 2.0 dos anos despues del lanzamiento. El modelo base es MIT.
- No es un modelo de lenguaje: no genera texto ni responde preguntas por si mismo.
- No se han publicado datos de sesgos; al ser un modelo de token classification entrenado con datos sinteticos, su comportamiento fuera de la distribucion de plantillas es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/Recallic/question-splitter
- Repositorio de Recallic: https://github.com/Recallic/Recallic
- Licencia: https://github.com/Recallic/Recallic/blob/main/LICENSE
- Codigo de decodificacion (splitter.py): https://github.com/Recallic/Recallic/blob/main/backend/brain/features/splitter.py
- Generadores de entrenamiento y datos: https://github.com/Recallic/Recallic/tree/main/training/splitter
- Evaluacion set 6: https://github.com/Recallic/Recallic/blob/main/eval/results/splitter_set6_2026-12-12/README.md
- Evaluacion set 7: https://github.com/Recallic/Recallic/blob/main/eval/results/splitter_set7_2026-12-12/README.md
- Evaluacion set 8: https://github.com/Recallic/Recallic/blob/main/eval/results/splitter_set8_2026-12-15/README.md
- Web de Recallic: https://www.recallic.com
