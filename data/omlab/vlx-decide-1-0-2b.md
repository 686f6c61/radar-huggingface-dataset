# omlab/VLX-Decide-1.0-2B

## Resumen

VLX-Decide-1.0-2B es un modelo de decisión multimodal desarrollado por OmAI Lab (omlab) y publicado en Hugging Face con el identificador omlab/VLX-Decide-1.0-2B. Se presenta como un modelo "System One", es decir, orientado a decisiones rápidas e intuitivas en lugar de razonamiento extendido, y su tarea principal no es generar texto libre sino puntuar candidatos suministrados por el usuario. Resuelve tres tipos de pregunta: selección entre opciones (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), aceptando como entrada texto, estado en JSON, imágenes o vídeo.

El modelo tiene 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) según los pesos en safetensors, y se distribuye con código personalizado (`trust_remote_code=True`) bajo la librería transformers. Su innovación declarada es una arquitectura denominada Mixture of Readouts (MoR), que combina una lectura basada en códigos de respuesta con una lectura de candidatos con compuerta. La versión publicada es una preview: el autor indica que la release oficial se actualizará próximamente.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: en lugar de pedir al modelo que "responda", se le presentan candidatos cerrados y el modelo devuelve puntuaciones, lo que encaja en pipelines de clasificación zero-shot, verificación y ranking donde la salida estructurada y la latencia importan más que la fluidez textual. La información pública disponible es escasa (79 descargas, 2 likes en el momento de la consulta), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Readouts (MoR); tipo de modelo `vlx_decide` con código personalizado |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible |
| Licencia | OmAI Model License v1.0 (identificador `omai-1.0`, licencia "other") |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

La model card describe VLX-Decide-1.0-2B como un modelo "System One" para decisiones multimodales. La arquitectura se apoya en una Mixture of Readouts (MoR) que combina dos mecanismos de lectura: un readout de códigos de respuesta y un readout de candidatos con compuerta. El modelo no genera texto libre, sino que puntúa candidatos suministrados por el usuario para tres tipos de tarea: `choice` (selección entre opciones etiquetadas), `noul` (verificación binaria) y `score` (evaluación ordinal). Las entradas admitidas son texto, estado en JSON, imágenes y vídeo, enviados estos últimos como data URLs en los campos `images` y `videos`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa o atención lineal. Tampoco se especifica la dimensionalidad del modelo, el número de capas ni el mecanismo exacto de fusión multimodal. El autor califica la publicación como preview, lo que sugiere que la documentación técnica completa llegará con la release oficial.

## Capacidades

- Puntuación de candidatos para selección (`choice`): dado un estado y un conjunto de opciones etiquetadas, el modelo asigna puntuaciones para elegir la más adecuada.
- Verificación binaria (`noul`): evalúa si una afirmación o candidato se cumple respecto al estado proporcionado.
- Evaluación ordinal (`score`): asigna una puntuación de orden a candidatos, útil para ranking.
- Entrada multimodal: acepta texto, estado en JSON, imágenes y vídeo como contexto de decisión.
- Clasificación zero-shot: el pipeline declarado es `zero-shot-classification`, lo que permite usar el modelo sin ejemplos etiquetados por tarea.
- Extracción de características: la etiqueta `feature-extraction` sugiere uso de representaciones internas para tareas downstream.
- Servidor local incluido: expone `GET /health` y `POST /v1/systemone` para integración como servicio.
- No se declara soporte de tool calling, agentes multi-paso, modo thinking ni generación de texto libre.

## Casos de uso

- Moderación de contenido con criterios cerrados: presentar al modelo un texto y un conjunto de políticas etiquetadas (`choice`) para obtener la categoría de incumplimiento más probable, aprovechando que devuelve puntuaciones en lugar de texto libre.
- Verificación de hechos en pipelines de RAG: usar la tarea `noul` para comprobar si una respuesta generada por otro modelo está respaldada por el contexto recuperado, antes de mostrarla al usuario.
- Ranking de respuestas candidatas: dado un prompt y varias salidas de un LLM generativo, emplear `score` para ordenar las alternativas por adecuación y seleccionar la mejor sin coste de un segundo modelo generativo grande.
- Clasificación zero-shot de tickets de soporte: enviar el texto del ticket como estado y las categorías de la taxonomía como criterios `choice` para enrutar automáticamente la incidencia al equipo correcto.
- Evaluación de imágenes en control de calidad: enviar una imagen como data URL y preguntas de verificación (`noul`) sobre defectos o presencia de elementos, integrado en una línea de inspección automatizada.
- Análisis de vídeo para detección de eventos: usar el campo `videos` con preguntas `choice` o `score` para etiquetar segmentos según criterios predefinidos, por ejemplo presencia de personas o vehículos.
- Selección de acciones en un agente: dado un estado en JSON del entorno, puntuar un conjunto finito de acciones candidatas (`choice`) para que un agente de bajo nivel elija la siguiente acción sin generar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): alrededor de 4,5 GB solo para pesos, más overhead de activaciones y del código personalizado; el repo completo ocupa 8,9 GB, lo que sugiere posibles pesos adicionales o checkpoints.
- GPU recomendadas: no disponible en la documentación; por tamaño, una GPU con 8-12 GB de VRAM debería ser suficiente en fp16, y una A100/H100 aportaría margen para lotes mayores o vídeo.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090), aunque no se confirma oficialmente.
- Opciones de despliegue: el autor proporciona un servidor propio (`vlx_decide_server.py`) con endpoints `/health` y `/v1/systemone`; la carga se realiza con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLX-Decide-1.0-2B | 2,2 B | no disponible | Decisión multimodal y puntuación de candidatos | OmAI Model License v1.0 | Hugging Face (preview) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la misma categoría (modelos de decisión multimodal con readout de candidatos). La comparativa con clasificadores zero-shot multimodales convencionales o con LLM generativos pequeños no puede establecerse con datos verificables a partir de la información proporcionada.

## Limitaciones y advertencias

- Versión preview: el autor advierte que la release oficial se actualizará, por lo que la API, los pesos y el comportamiento pueden cambiar sin garantías de compatibilidad.
- Requiere `trust_remote_code=True`: la carga ejecuta código del repositorio, lo que implica un riesgo de seguridad que debe evaluarse antes de usarlo en producción.
- Licencia OmAI Model License v1.0: es una licencia "other" no estándar; es imprescindible revisar LICENSE y NOTICE para conocer las restricciones de uso comercial, redistribución y atribución antes de desplegarlo.
- Idiomas soportados no declarados: no hay garantía de rendimiento multilingüe ni de comportamiento en castellano.
- Contexto máximo no documentado: no se puede planificar el tamaño de las entradas (texto, JSON, imágenes o vídeo) con precisión.
- Riesgo de alucinación no evaluado: al no publicarse benchmarks, no hay evidencia cuantitativa sobre calibración de las puntuaciones ni sobre sesgos.
- Sesgos conocidos: no disponibles en la documentación.
- Ecosistema limitado: sin soporte declarado en vLLM, llama.cpp u Ollama, la integración en infraestructura existente requerirá trabajo adicional.
- Madurez baja: 79 descargas y 2 likes en el momento de la consulta; comunidad y soporte muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/omlab
