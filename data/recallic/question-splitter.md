# Recallic/question-splitter

## Resumen

Recallic question splitter (v5) es un modelo encoder pequeno, de 33 millones de parametros, obtenido mediante fine-tuning de BAAI/bge-small-en-v1.5. No es un modelo generativo: es un modelo de etiquetado de tokens (token classification) que, dada una pregunta en ingles, senala la frase anidada mas interna, es decir, la parte que debe resolverse primero en una consulta multi-paso. Por ejemplo, en "Who runs the company that makes the Model 3?" marca "the company that makes the Model 3". Un segundo cabezal de salida indica si la frase marcada designa a una persona.

El modelo forma parte del motor de Recallic, una capa de memoria para agentes de IA, y es el componente detras de `recall.split`. Su funcion es permitir que las preguntas anidadas se respondan con una busqueda en los hechos almacenados por cada paso, sustituyendo la frase por la respuesta y releyendo la pregunta, sin necesidad de invocar a un LLM. La funcionalidad es opcional y esta desactivada por defecto.

Es relevante por su planteamiento de eficiencia: resuelve la descomposicion de preguntas multi-hop con un encoder de 33M en lugar de un LLM, con un coste de inferencia de unos 3 ms por pregunta en CPU. Su alcance, sin embargo, es muy acotado: solo ingles, preguntas de hasta 64 tokens, marcado de una unica frase por pasada y entrenamiento exclusivamente con datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning de BAAI/bge-small-en-v1.5) con dos cabezales: span start/end y clasificacion de persona |
| Parametros totales | 33M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (preguntas) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | FSL-1.1-ALv2 (Functional Source License 1.1, Future License Apache 2.0 a los dos anos); modelo base MIT |
| Formato de pesos | ONNX (model.onnx) |
| Libreria | onnxruntime, transformers (tokenizer) |
| Tamano del repo | 0,1 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5, un encoder transformer de 33M de parametros, y se le anaden dos cabezales de salida. El primero produce una puntuacion de inicio y otra de fin por token (`span`), de modo que la frase marcada es el par (i, j), con i <= j, que maximiza `start[i] + end[j]`; si ningun par supera `start[0] + end[0]` (el primer token), no se marca nada. El segundo cabezal (`who`) es una clasificacion binaria que indica si la frase designa a una persona. El modelo no genera texto: solo apunta a palabras de la pregunta.

El entrenamiento se realizo con 105.000 preguntas sinteticas en ingles, de una a tres profundidades de anidamiento, construidas a partir de plantillas y listas de relaciones, con un 15% de las relaciones reservadas (held out). No se uso datos de usuarios. El code y los generadores de datos estan publicados en el repositorio de Recallic. No se documenta en la informacion disponible el uso de RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Deteccion de la frase anidada mas interna en preguntas multi-hop (descomposicion de preguntas).
- Marcado de spans mediante puntuaciones de inicio y fin por token.
- Clasificacion de si la frase marcada designa a una persona.
- Procesamiento de preguntas de una a tres profundidades de anidamiento.
- Inferencia en CPU con ONNX Runtime, con un coste aproximado de 3 ms por pregunta.
- Soporte de integracion en el motor Recallic mediante la variable `RECALLIC_SPLIT=1`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Descomposicion de preguntas multi-hop en sistemas de recuperacion de hechos: el modelo marca la subconsulta que debe resolverse primero y el sistema la busca en los hechos almacenados antes de releer la pregunta completa.
- Capa de memoria para agentes de IA: integrado en Recallic, permite responder preguntas anidadas con busquedas encadenadas sin invocar a un LLM, reduciendo coste y latencia.
- Enrutamiento de consultas en pipelines RAG: identificar la parte de la pregunta que requiere una busqueda previa para construir una consulta intermedia correcta.
- Preprocesamiento de preguntas en asistentes conversacionales: separar la subconsulta de entidad antes de consultar una base de datos o un indice, con un coste de 3 ms por pregunta en CPU.
- Filtrado y normalizacion de preguntas en sistemas de QA: detectar preguntas de un solo paso y evitar descomposiciones innecesarias.
- Extraccion de menciones de personas en preguntas: el cabezal `who` permite marcar si la frase anidada se refiere a una persona, util para dirigir la busqueda a un tipo de entidad concreto.
- Evaluacion de pipelines de razonamiento multi-paso: como componente ligero para medir la calidad de la descomposicion sin depender de un LLM.

## Benchmarks y rendimiento

Resultados medidos dentro de Recallic, sobre conjuntos de preguntas escritos por un agente separado que no vio ni el codigo ni los datos de entrenamiento, con 6.000 hechos almacenados por conjunto. La respuesta es la de Recallic, sin LLM; se indica correctas / incorrectas / declinadas.

| Conjunto 7 (ciego) | Split off | Split on |
|---|---|---|
| Single-hop (60) | 52 / 6 / 2 | 52 / 6 / 2 |
| Multi-hop (120) | 6 / 101 / 13 | 93 / 18 / 9 |

El autor advierte que en el conjunto ciego 6 la version anterior (v3) acerto 46 de 120 preguntas multi-hop y empeoro cuatro respuestas single-hop, por lo que no se publico. Los enunciados del conjunto 6 se anadieron despues a los datos de entrenamiento y el conjunto 7 procede del mismo tipo de redactor, por lo que su formulacion es cercana a la de entrenamiento. El autor recomienda esperar un resultado intermedio entre ambos en preguntas con otra formulacion. El tiempo mediano de recuperacion en preguntas multi-hop paso de 146 a 323 ms (tres busquedas en lugar de una).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minimos, al tratarse de un modelo de 33M de parametros y 0,1 GB de repo; cabe en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU consumer sirve para acelerar la inferencia.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con tokenizer de transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: aproximadamente 3 ms por pregunta en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones publicadas con otros modelos de descomposicion de preguntas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Recallic question splitter | 33M | 64 tokens | Descomposicion de preguntas (token classification) | FSL-1.1-ALv2 |
| BAAI/bge-small-en-v1.5 (base) | 33M | 512 tokens | Embeddings de texto | MIT |
| LLM generico (p. ej. modelos de 7B) | miles de millones | miles de tokens | Descomposicion via generacion | variable |

Frente a un LLM generico, el splitter ofrece un coste de inferencia muy inferior (milisegundos en CPU frente a segundos en GPU) y no requiere generacion de texto, pero carece de flexibilidad linguistica y solo cubre ingles y preguntas cortas.

## Limitaciones y advertencias

- Solo ingles; las preguntas deben tener como maximo 64 tokens.
- Entrenado con formulaciones sinteticas: las frases poco habituales pueden quedar sin marcar (la pregunta se responde como antes) o, con menor frecuencia, marcarse una pregunta de un solo paso.
- Marca una unica frase por pasada; las preguntas mas profundas requieren ejecutar el modelo de nuevo tras cada busqueda.
- No es un modelo de lenguaje: no genera texto y no puede usarse para tareas generativas.
- Riesgo de degradacion en dominios o estilos de redaccion alejados de las plantillas de entrenamiento; el propio autor advierte que los resultados del conjunto 7 estan proximos a los datos de entrenamiento.
- La licencia FSL-1.1-ALv2 permite cualquier uso excepto un producto o servicio comercial competidor; pasa a Apache 2.0 dos anos despues de la publicacion. Revisar las condiciones antes de un uso comercial.
- El modelo base BAAI/bge-small-en-v1.5 es MIT, pero el fine-tuning queda bajo la licencia FSL.
- Sin datos de benchmarks estandar publicados, la evaluacion de calidad depende de las pruebas internas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Recallic/question-splitter
- Web de Recallic: https://www.recallic.com
- Licencia: https://github.com/Recallic/Recallic/blob/main/LICENSE
- Codigo de decodificacion (splitter.py): https://github.com/Recallic/Recallic/blob/main/backend/brain/features/splitter.py
- Codigo y generadores de datos de entrenamiento: https://github.com/Recallic/Recallic/tree/main/training/splitter
- Resultados del conjunto 6: https://github.com/Recallic/Recallic/blob/main/eval/results/splitter_set6_2026-12-12/README.md
- Resultados del conjunto 7: https://github.com/Recallic/Recallic/blob/main/eval/results/splitter_set7_2026-12-12/README.md
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
