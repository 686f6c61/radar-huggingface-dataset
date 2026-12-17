# swiftbotlabs/done-check-qwen3.5-2b-lora

## Resumen

Done Check es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por swiftbotlabs, que actúa como verificador de resultados producidos por agentes de IA. Su tarea es recibir un enunciado de tarea (TASK) y el resultado generado por un agente (RESULT) y responder `DONE` o `NOT_DONE: <defecto>`, detectando errores sutiles como cifras alteradas, cálculos incorrectos o alucinaciones en resúmenes. El adaptador se publica bajo licencia Apache 2.0 y está pensado para ejecutarse en el mismo entorno donde corre el agente, incluso en CPU.

El problema que resuelve es la verificacion automatica de trabajo de agentes sin enviar datos a terceros: un modelo base de 2B parametros tiende a aprobar resultados defectuosos (balanced accuracy de 0.603 en respuestas reales de agentes), mientras que este adaptador eleva esa cifra a 0.785 por si solo y a 0.972 cuando se combina con checkers deterministas de aritmetica incluidos en el repositorio. La propuesta es relevante ahora porque ofrece una alternativa local y sin coste por verificacion frente a jueces frontera via API, con un rendimiento comparable en deteccion de alucinaciones human-labelled.

El adaptador se entrena con datos adaptados (swiftbotlabs/done-check-adapted) mediante las herramientas Adaption (Adaptive Data, Visualize y AutoScientist) y soporta cuatro idiomas: ingles, espanol, frances y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, es, fr, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre el transformer Qwen/Qwen3.5-2B. No se modifican los pesos base; el adaptador se carga con la libreria PEFT y se aplica sobre el modelo congelado. El repositorio ocupa 0.4 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo de 2B.

El entrenamiento se realizo con las herramientas Adaption: Adaptive Data reescribio las tareas de entrenamiento (tanto generadas como reales), genero variantes y las tradujo a es/fr/de, conservando solo las reescrituras cuyos hechos sobrevivian (1.675 + 129); Visualize reviso los datos antes del entrenamiento; y AutoScientist ejecuto cuatro rondas de entrenamiento. El dataset asociado es swiftbotlabs/done-check-adapted. La model card menciona dos variantes, run 4A (la publicada por defecto, por su mejor win rate en AutoScientist) y run 4B (en `run4b/`, pensada para uso sin checkers). No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de finalizacion de tareas: responde `DONE` o `NOT_DONE: <defecto>` a partir de un par TASK/RESULT.
- Deteccion de defectos concretos en resultados de agentes: cifras alteradas, conversiones de unidades erroneas, totales de pedidos incorrectos y fechas mal calculadas.
- Deteccion de alucinaciones en resumenes: evaluada sobre RAGTruth con etiquetas humanas.
- Verificacion combinada con checkers deterministas: el repositorio incluye tres checkers exactos (135 lineas de Python) que cubren aritmetica, fechas, conversiones de unidades y totales de pedidos; por defecto, esas familias se derivan a los checkers.
- Soporte multilingue en en, es, fr y de.
- Ejecucion local en CPU: 5.9 s por verificacion en una CPU gratuita de 4 vCPU procesando 8 verificaciones en paralelo.
- No se declara soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de resumenes financieros generados por agentes: el adaptador compara la cifra del resumen con la fuente y devuelve `NOT_DONE: changed_number` cuando detecta discrepancias, evitando que un resumen con datos alterados llegue a una persona.
- Control de calidad en pipelines RAG: antes de entregar un resumen al usuario, se ejecuta Done Check sobre la respuesta y el contexto recuperado; en RAGTruth alcanza 0.804 de balanced accuracy frente a 0.592 de un juez frontera, por lo que es adecuado para filtrar alucinaciones en produccion.
- Verificacion de tareas aritmeticas de agentes: fechas, conversiones de unidades y totales de pedidos se derivan a los checkers exactos incluidos; con ellos el sistema rechaza 0 de 266 respuestas correctas y detecta las 271 incorrectas en el conjunto de 537 respuestas reales.
- Evaluacion de agentes en entornos con requisitos de privacidad: el modelo corre en local y nunca envia la tarea ni la salida del agente a un tercero, a diferencia de un juez via API.
- Monitorizacion continua de agentes en produccion: al coste cero por verificacion y 5.9 s por comprobacion en CPU, es viable ejecutar Done Check sobre cada respuesta de agente sin coste marginal.
- Deteccion de errores en tareas con plantillas no vistas: en el split de test con 10 plantillas nunca entrenadas (1.912 filas) obtiene 0.861 de balanced accuracy por si solo y 0.988 con checkers, lo que lo hace util para agentes que ejecutan tareas nuevas.
- Filtrado previo a revision humana: el adaptador actua como primera pasada que marca resultados sospechosos antes de que un revisor humano los inspeccione.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Base Qwen3.5-2B | Done Check solo | Done Check + checkers | Juez frontera (Nemotron 3 Ultra, 550B) |
|---|---|---|---|---|---|
| Done check (DONE / NOT_DONE) | 1.077 respuestas de tres agentes LLM reales | 0.6032 | 0.7852 | 0.9721 | 0.9777 |
| Hallucination check (DONE / NOT_DONE) | RAGTruth test, 240 resumenes con etiquetas humanas | 0.5583 | 0.8042 | 0.8042 (no aplica checker) | 0.5917 |
| Done check (DONE / NOT_DONE) | done-check test split, 10 plantillas no vistas, 1.912 filas | 0.6969 | 0.8610 | 0.9880 | no ejecutado |

Metrica: balanced accuracy (0.5 equivale a responder siempre DONE). Coste por 1.000 verificaciones: 0 USD para Done Check frente a 1.02 USD para el juez frontera. Tiempo por verificacion: 5.9 s en CPU de 4 vCPU (8 en paralelo) frente a 8.7 s de mediana por llamada API del juez.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo de 2B, la inferencia requiere cargar Qwen/Qwen3.5-2B completo mas el adaptador (0.4 GB).
- GPU recomendadas: no disponible; la model card enfatiza la ejecucion en CPU (5.9 s por verificacion en 4 vCPU con 8 en paralelo).
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo de 2B, aunque la model card no lo detalla.
- Opciones de despliegue: PEFT (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.9 s por verificacion en CPU de 4 vCPU gratuita, 8 verificaciones en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Balanced accuracy (respuestas reales de agentes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Done Check (Qwen3.5-2B LoRA) | 2B base + LoRA | No disponible | 0.785 solo / 0.972 con checkers | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0.6032 solo / 0.9202 con checkers | no disponible en la informacion | Hugging Face |
| Nemotron 3 Ultra (juez frontera) | 550B | No disponible | 0.9777 | no disponible | API |

En la tarea de deteccion de alucinaciones sobre RAGTruth, Done Check (0.8042) supera al juez frontera (0.5917) y al base (0.5583).

## Limitaciones y advertencias

- En aritmetica, el modelo solo rechaza el 31.6% de las respuestas correctas en el conjunto de 537 respuestas reales sobre fechas, conversiones de unidades y totales de pedidos; por eso el uso por defecto deriva esas familias a los checkers exactos.
- En el split generado de test con plantillas no vistas, run 4A obtiene 0.861 frente a 0.886 de run 2 (p = 0.0005): el entrenamiento con fallos reales lo hizo mas estricto, con mas falsos positivos (9.4% frente a 3.1%) y menos resultados incorrectos dejados pasar (176 frente a 188).
- En calculos de calendario el modelo solo se mantiene cerca del azar.
- En respuestas JSON, 9 de 21 respuestas incorrectas pasan; cinco de las nueve usan `True`/`False` al estilo Python, que no es JSON valido, y el juez de 550B tambien las aprueba. Run 4B detecta 19 de 21.
- La metrica de 0.972 con checkers depende en parte de 135 lineas de Python: en las 540 respuestas donde el modelo decide solo, la balanced accuracy es 0.915 frente a 0.736 del base.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false`).
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swiftbotlabs/done-check-qwen3.5-2b-lora
- Dataset: https://huggingface.co/datasets/swiftbotlabs/done-check-adapted
- Demo (Space): https://huggingface.co/spaces/swiftbotlabs/done-check
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
