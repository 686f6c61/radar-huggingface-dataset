# tardellirs/duumvir-decider

## Resumen

Duumvir Decider es un modelo de decisión publicado por el usuario tardellirs sobre Hugging Face. No genera texto libre: recibe un estado textual (una conversación, un documento, un catálogo de herramientas) junto con una o varias preguntas tipadas y devuelve una distribución de probabilidad sobre el conjunto cerrado de respuestas permitidas. Admite tres tipos de pregunta: elección entre 2 y 255 opciones (choice), juicio binario con probabilidad (noul) y puntuación de un candidato (score).

Técnicamente es un ensemble en cascada de dos modelos de decisión de 31B: karpo-decision-31B y KnowLine-31B-Gen2, ambos fine-tunes de Gemma 4 31B. Karpo responde a todas las peticiones y KnowLine actúa como segunda opinión en peticiones cortas de baja confianza; las dos salidas se promedian con pesos 0,6/0,4. La pieza distintiva es que KnowLine no necesita una copia propia de los pesos: se sirve sobre los tensores de karpo más un adaptador de bajo rango de 4,41B parámetros almacenado en este repositorio, lo que da un total servido de 35,68B parámetros.

Su relevancia actual se debe a que encabeza el leaderboard Jev Decision Index: ocupa el puesto #1 de 406 entradas con una puntuación Full de 74,31 en los tests privados de la edición 0.4.1 (tabla del 21 de diciembre de 2026), y también obtiene la mejor puntuación en habilidades ya vistas (71,25). Está pensado para los pasos de decisión dentro de pipelines de LLM, donde la salida debe pertenecer a un conjunto cerrado y ser calibrada y rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B) con adaptador de bajo rango; ensemble en cascada de dos fine-tunes servidos sobre una única copia de pesos base más adaptador |
| Parametros totales | 35,68B servidos = 31,27B (karpo-decision-31B, sin cambios) + 4,41B (adaptador de KnowLine-31B-Gen2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos de modelo de Transformers; adaptador de bajo rango (dos descomposiciones B·A por cada una de las 410 capas lineales del decodificador). Tamano del repo: 8,8 GB |

## Arquitectura y entrenamiento

Duumvir Decider no incorpora entrenamiento nuevo. Combina dos modelos de decisión ya existentes, MachinePulseAI/karpo-decision-31B (autoridad principal) y PelaAI/KnowLine-31B-Gen2 (segunda opinión), ambos fine-tunes de Gemma 4 31B. En cada capa lineal del decodificador se cumple que W_karpo = W_base + D_karpo y W_knowline = W_base + D_knowline, de modo que el adaptador almacena dos piezas de bajo rango por capa: B_corr·A_corr (aproximación de D_karpo, 3,92B parámetros en total, extraída con una SVD ponderada por activaciones, utilzando la covarianza de entrada de cada capa para ponderar el error y asignando rangos entre capas según la ganancia relativa de salida) y B_kl·A_kl (aproximación de D_knowline, rango 64 por capa). KnowLine se calcula como y = W_karpo·x − B_corr(A_corr·x) + B_kl(A_kl·x) ≈ W_knowline·x leyendo los tensores de karpo en su sitio; su normalización final, que transporta la temperatura, también se guarda en el adaptador. Todo lo que queda fuera de las 410 lineales es idéntico bit a bit entre ambos modelos y se comparte.

El bucle de inferencia es una cascada: karpo responde a todas las peticiones; KnowLine solo se consulta para peticiones cortas en las que karpo muestra baja confianza, y las salidas de ambos se promedian con pesos 0,6/0,4. El autor no indica datos de entrenamiento (número de tokens, composición del dataset ni fases de RLHF/DPO) para este adaptador, y no hay innovaciones de decodificación especulativa ni atención lineal en la descripción. El paquete se etiqueta con los descriptores system-one, cascade, ensemble y low-rank-adapter.

## Capacidades

- Clasificación de texto con salida tipada: elección de una opción entre 2 y 255 (choice), juicio y/no con probabilidad (noul) y puntuación de candidatos (score).
- Devolución de una probabilidad para cada opción de cada pregunta, más la opción elegida; el modelo nunca responde fuera del conjunto de respuestas permitidas.
- Calibración utilizable: el autor cita un ECE de 0,039 en la suite pública del leaderboard.
- Varias preguntas sobre el mismo estado respondidas en una sola llamada.
- Umbralización de confianza para actuar solo por encima de un valor y escalar el caso contrario.
- Selección de herramienta a partir de un catálogo, clasificación de intenciones y enrutado de solicitudes entre rutas o agentes.
- Entrada en formato de petición System One, con estado textual en inglés.
- No admite imágenes ni generación de texto libre.

## Casos de uso

- Selección de herramienta en agentes: se pasa el catálogo de herramientas como parte del estado y una pregunta choice con un candidato por herramienta; el modelo devuelve la probabilidad de cada una y el orquestador actúa si la opción top supera el umbral configurado y escala a un modelo generador si no lo hace.
- Enrutado de soporte al cliente: clasificar un ticket entre las colas disponibles (facturación, incidencias técnicas, devoluciones, etc.) usando un estado compuesto por la conversación previa y la última petición; la distribución de probabilidad permite descartar por confianza baja antes de llamar a un modelo grande.
- Verificación de respuestas contra contexto: plantear una pregunta noul del tipo "¿este pasaje respalda la afirmación?" con el fragmento y la respuesta candidata como estado, y usar la probabilidad como filtro de alucinaciones antes de entregar la respuesta al usuario.
- Detección de phishing o spam: presentar el mensaje como estado y una pregunta noul o choice entre categorías de riesgo; la calibración permite fijar el umbral para reducir falsos positivos en producción.
- Evaluación de paquetes de respuestas candidatas: usar el tipo score para puntuar varias respuestas a la misma pregunta en una única llamada y ordenarlas antes de un filtro posterior o de una rúbrica.
- Clasificación de intención en pipelines de diálogo: con la misma petición se lanzan varias preguntas choice (intención, urgencia, idioma del usuario) y se obtiene una distribución por cada una, reduciendo el coste a una sola pasada por el modelo.
- Decisiones con cola humana: en flujos de riesgo, el modelo solo actúa cuando su probabilidad supera un umbral alto y pone en cola el resto, aprovechando una mediana de 156 ms en RTX PRO 6000.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Evaluacion | Tarea | Metrica | Valor | Notas |
|---|---|---|---|---|
| Decision Index 0.4.1, tests privados (ejecutados por los mantenedores) | Clasificación de texto: decisión tipada (choice / noul / score) | decision_index_full | 74,31 | Puntuación Full (0,6 habilidades iguales + 0,4 dominios nuevos, mapeada). Tabla del 21 de diciembre de 2026: puesto #1, la puntuación más alta de 406 entradas |
| Decision Index 0.4.1, tests privados | Clasificación de texto: decisión tipada | decision_index_same_skills | 71,25 | Puntuación privada en habilidades iguales; también la más alta |
| Decision Index 0.4.1, tests privados | Clasificación de texto: decisión tipada | decision_index_new_domains | 62,01 | Puntuación privada en dominios nuevos |
| Decision Index 0.3, suite pública (140.620 peticiones, todas respondidas) | Clasificación de texto: decisión tipada | decision_index | 75,42 | Ejecución propia del kit oficial, adoptada por los mantenedores |

El autor indica que, por la política del leaderboard de agrupar en el mismo puesto las entradas a 0,9 puntos o menos de la primera, comparten el #1 Duumvir Decider (74,3), REAX 1.5 (74,0), karpo-decision-31B (73,9) y LaaC (73,5).

Datos de servicio aportados por el autor (RTX PRO 6000, una petición a la vez, según los mantenedores del leaderboard): latencia mediana de 156 ms, media de 341 ms y p95 de 964 ms. Calibración: ECE de 0,039 en la suite pública.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el único dato explícito es que requiere una GPU con al menos 80 GB.
- GPU recomendadas: cualquier GPU con ≥ 80 GB; los datos de latencia se midieron en una RTX PRO 6000 (una petición a la vez).
- GPU de consumo: no cabe en tarjetas de consumo tipo RTX 4090 (24 GB) con los requisitos declarados; no se ha publicado información sobre cuantizaciones alternativas.
- Opciones de despliegue: librería transformers; la model card está etiquetada como endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 156 ms, media de 341 ms, p95 de 964 ms en RTX PRO 6000 con concurrencia 1. El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Relación | Parametros | Contexto | Puntuacion Decision Index | Licencia |
|---|---|---|---|---|---|
| Duumvir Decider | Este modelo; ensemble en cascada con adaptador de 4,41B | 35,68B servidos | No disponible | Full 74,31 privada; 75,42 pública 0.3 | apache-2.0 |
| karpo-decision-31B | Modelo base y primera etapa de la cascada | 31,27B | No disponible | 73,9 Full privada (misma tabla del 21-12-2026) | No disponible |
| KnowLine-31B-Gen2 | Modelo base de la segunda opinión; se sirve vía adaptador | No disponible | No disponible | No disponible | No disponible |
| REAX 1.5 | Entrada del mismo leaderboard | No disponible | No disponible | 74,0 Full privada | No disponible |
| LaaC | Entrada del mismo leaderboard | No disponible | No disponible | 73,5 Full privada | No disponible |

## Limitaciones y advertencias

- Solo inglés: la model card declara exclusivamente en; no se menciona cobertura multilingüe.
- No procesa imágenes: admite únicamente estados de texto.
- La información sobre sesgos del modelo o de sus datos de entrenamiento no está disponible.
- Riesgo de alucinación acotado por diseño, ya que la salida es siempre una distribución sobre respuestas permitidas; el riesgo remanente es una asignación de probabilidad incorrecta o sobreconfiada en estados fuera de la distribución del entrenamiento.
- La longitud de contexto no está publicada; no conviene asumir ventanas largas para documentos que no quepan en la del modelo base Gemma 4 31B.
- Las puntuaciones de benchmarks no están verificadas (`verified: false`) y proceden del propio autor; conviene contrastarlas en el leaderboard de los mantenedores.
- El rendimiento tiene dependencia de un adaptador de bajo rango extraído con SVD sobre los pesos de karpo; la fidelidad de KnowLine es aproximada por construcción (dos piezas de rango bajo por capa).
- Requiere una GPU de 80 GB o más para la configuración declarada, lo que excluye tarjetas de consumo sin información adicional de cuantización.
- Licencia apache-2.0, compatible con uso comercial, pero no está disponible el detalle de prosa de licencia adicional del autor.
- No se han publicado datos de throughput ni de comportamiento bajo concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/tardellirs/duumvir-decider
- Modelo base (autoridad principal): https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base (segunda opinión): https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Leaderboard Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Dataset con la ejecución propia del kit oficial: https://huggingface.co/datasets/tardellirs/duumvir-decider-decision-index
