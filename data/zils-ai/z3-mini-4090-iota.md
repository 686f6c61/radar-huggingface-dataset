# zils-ai/z3-mini-4090-iota

## Resumen

z3-mini-4090-iota es un espejo (mirror) sin modificaciones del modelo iota-decide-4b v0.4 de Macrocosmos, publicado por el usuario zils-ai como envio de referencia para un test de mineria. No es un modelo propio de Zils: los pesos, la model card y el codigo auxiliar corresponden al autor original. El modelo base sobre el que se construye es Qwen/Qwen3.5-4B (instruct), afinado con LoRA de rango 64 fusionado en los pesos finales, con un total de 4.539.265.536 parametros.

La particularidad de este modelo es que no genera texto: es un modelo de decision. Dado un estado (por ejemplo, un ticket de soporte con su politica) y un conjunto de preguntas tipadas (eleccion multiple, si/no y puntuacion), devuelve una probabilidad para cada opcion en un unico forward pass. Las respuestas se leen directamente de las letras de las opciones en la posicion de respuesta, sin decodificacion autoregresiva.

La version v0.4 introduce atencion bidireccional en las capas de atencion completa (las capas de atencion lineal siguen siendo causales), de modo que el estado se interpreta a la luz de la pregunta. Esto implica que la inferencia causal estandar (generate o stacks de serving convencionales) obtiene puntuaciones mas bajas que el modo de entrenamiento; es necesario usar el script letter_decide.py incluido, que lee la configuracion joint_head_config.json y construye las mascaras adecuadas. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion completa (bidireccional en v0.4) y capas de atencion lineal (causal), derivado de Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 9,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mas joint_head.safetensors y joint_head_config.json) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B instruct y se afina con LoRA de rango 64 y alpha 128 aplicado a todas las capas lineales del modelo de lenguaje, con learning rate 1e-4, warmup del 2%, scheduler cosine y 750 pasos. La innovacion clave es la atencion bidireccional en las capas de atencion completa: el prompt completo se atiende en ambas direcciones mientras las capas de atencion lineal permanecen causales, de forma que la representacion del estado se construye condicionada por la pregunta. El entrenamiento usa entropia cruzada con objetivos suaves (soft-target cross-entropy) y una temperatura aprendida que se almacena en joint_head.safetensors.

El entrenamiento se distribuyo mediante streaming DiLoCo sobre 16 replicas de RTX A4000, con 4 fragmentos y fusiones escalonadas sin esperas sincronas. El conjunto de datos consta de 879.000 registros tras deduplicacion: la mezcla de la v0.3 (filas de decision etiquetadas por humanos, 24 datasets publicos con etiquetas humanas y estados generados con etiquetas verificadas) mas estados de decision generados y preguntas de razonamiento etiquetadas por un modelo profesor mas potente. Se eliminaron los registros que coincidian con cualquier conjunto de evaluacion. El checkpoint final se eligio entre snapshots cada 50 pasos segun el rendimiento en JevBench publico.

## Capacidades

- Decision tipada con probabilidades: responde preguntas de tipo `choice` (hasta 26 opciones), `noul` (si/no) y `score`, devolviendo una probabilidad por opcion en un solo forward pass.
- Clasificacion y enrutamiento: asignacion de tickets, categorizacion de textos y tareas de etiquetado con criterios definidos en la propia pregunta.
- Razonamiento condicionado por estado: la atencion bidireccional permite interpretar el estado a la luz de la pregunta formulada.
- Preguntas de razonamiento: el dataset de entrenamiento incluye preguntas de razonamiento etiquetadas por un profesor mas potente.
- Respuestas calibradas: las respuestas si/no se reportan con una probabilidad de al menos 0,801 en el lado elegido; el umbral de abstencion de JevBench se situa en 0,2 < P(si) < 0,8.
- Capacidad multimodal heredada del pipeline image-text-to-text del modelo base (no documentada especificamente para esta finetune).
- No genera texto libre: no es un modelo conversacional generativo pese a la etiqueta `conversational`.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto del ticket y las definiciones de los equipos, el modelo devuelve la probabilidad de cada equipo en una sola pasada, lo que permite umbrales de confianza y derivacion a revision humana cuando la probabilidad es ambigua.
- Aprobacion de reembolsos y acciones con politica: con el estado (importe, politica) y una pregunta `noul`, se obtiene P(si) calibrada para decidir si se requiere aprobacion, tal como muestra el ejemplo de la model card.
- Moderacion de contenido: clasificacion de textos ofensivos o sensibles usando preguntas tipadas, con la ventaja de que el modelo fue evaluado en Rotten Tomatoes y TweetEval offensive con resultados competitivos.
- Clasificacion multietiqueta con criterios explicitos: cada etiqueta se formula como una pregunta `choice` o `noul` independiente, lo que evita el sesgo de orden de la generacion autoregresiva.
- Evaluacion de agentes y pipelines de decision: al devolver probabilidades en lugar de texto, se integra facilmente en sistemas que necesitan puntuaciones calibradas para arbitraje o ensemble con otros clasificadores.
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperacion, que fuente consultar o si debe escalarse, con una sola pasada y sin coste de generacion.
- Investigacion en calibracion: la temperatura aprendida y el esquema de objetivos suaves lo hacen util como banco de pruebas para metodos de decision con modelos de lenguaje pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor original (ejecuciones propias):

| Conjunto | v0.3 (publicado) | v0.4 (este modelo) | Torchcast Decision 4B v1.3 |
|---|---|---|---|
| Cross-domain skill: 15 benchmarks Decision Index nunca entrenados (corregido por azar, ~10,4k preguntas) | 55,4 | 62,9 | 65,6 |
| Rotten Tomatoes / TweetEval offensive (oro humano, nunca entrenados) | 85,1 / 76,4 | 89,3 / 76,6 | 90,7 / 79,5 |
| JevBench publico (231 items) | 188 | 197 | 211 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,1 GB en safetensors; en precision completa (fp16/bf16) se necesitan aproximadamente 9-10 GB solo para pesos, mas memoria para activaciones y mascaras de atencion bidireccional.
- GPU recomendadas: el autor entreno sobre RTX A4000 (16 GB), por lo que una GPU consumer de 16 GB o mas es suficiente para inferencia en bf16. A100 y H100 no son necesarias para un modelo de 4,5B.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, A4000, A5000). En 12 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: el autor indica explicitamente que los stacks de serving convencionales (generate, vLLM, TGI, llama.cpp) ejecutan el modelo en modo causal y obtienen puntuaciones inferiores. El unico camino soportado es el script letter_decide.py con torch, transformers >= 5, accelerate, safetensors y huggingface_hub.
- Latencia y throughput: no disponibles. Al ser un unico forward pass sin generacion, la latencia deberia ser sustancialmente menor que la de un modelo generativo del mismo tamano, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z3-mini-4090-iota (iota-decide-4b v0.4) | 4,54B | no disponible | Decision tipada con probabilidades, atencion bidireccional | Apache 2.0 | Hugging Face (espejo) |
| Torchcast Decision 4B v1.3 | no disponible | no disponible | Decision | no disponible | no disponible |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generacion de texto instruct | no disponible | Hugging Face |

El autor compara contra Torchcast Decision 4B v1.3, que obtiene mejores resultados en los tres conjuntos evaluados (62,9 frente a 65,6 en Decision Index; 197 frente a 211 en JevBench). No se dispone de mas datos sobre ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo devuelve probabilidades sobre opciones predefinidas.
- La inferencia causal estandar degrada el rendimiento: usar generate o stacks de serving convencionales produce puntuaciones mas bajas que el modo bidireccional de entrenamiento.
- Limite de 26 opciones por pregunta de tipo `choice`.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion estructural: al leer letras de opciones en la posicion de respuesta, un prompt mal formateado o fuera de distribucion puede producir lecturas erroneas; el script incluido reproduce el formato de entrenamiento y es necesario para un uso correcto.
- Sesgos: no se documentan analisis de sesgo; el modelo se entrena con datasets publicos etiquetados por humanos y con etiquetas generadas por un profesor, lo que puede propagar sesgos de ambas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el espejo no anade garantias y la model card original debe consultarse para condiciones y atribucion.
- El repositorio es un espejo no oficial mantenido por un tercero; la version canonica es macrocosm-os/iota-decide-4b-v0.4.
- Las metricas de benchmarks son ejecuciones propias del autor, no verificadas de forma independiente.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/zils-ai/z3-mini-4090-iota
- Modelo original: https://huggingface.co/macrocosm-os/iota-decide-4b-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
