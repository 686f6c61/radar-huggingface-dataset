# stephenlb/system-one-model

## Resumen

System One Model es un ajuste fino del modelo base google/gemma-4-12B desarrollado por el usuario stephenlb, publicado en Hugging Face bajo licencia Gemma. A diferencia de un modelo generativo convencional, su cabeza de lenguaje de 262k tokens ha sido sustituida por una proyección de baja dimensionalidad que emite un logit por respuesta posible (hasta 26 opciones), de modo que el modelo no genera texto libre sino que responde preguntas estructuradas de tipo sí/no, elección única o puntuación sobre una escala ordenada. Se enmarca en la categoría de modelos de decisión tipada (typed decisions) para clasificación y enrutamiento.

El modelo resuelve el problema de la clasificación fiable y de baja latencia sobre texto: en lugar de pedir a un LLM que genere una respuesta y parsearla, el forward pass devuelve directamente probabilidades calibradas por opción. Según la model card, alcanza una latencia mediana de 34,1 ms para una decisión en caliente sobre una RTX 5090 y ofrece una precisión alta en tareas de enrutamiento y puntuación frente a alternativas como Strands Decider 2B o la API alojada TypeSafe Jev.

Con 11.959.830.064 parámetros reales en safetensors (aproximadamente 12B) y un repositorio de 24 GB, hereda el codificador y decodificador de Gemma 4 12B, incluida su ventana de contexto de 262k tokens, pero renuncia a la generación de lenguaje. Es relevante ahora porque propone un patrón distinto al prompting: decisiones estructuradas y calibradas integradas en pipelines de agentes y sistemas de atención al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con cabeza de lenguaje sustituida por proyección de baja dimensionalidad (un logit por respuesta) |
| Parametros totales | 11.959.830.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-12B |
| Pipeline | text-classification |
| Libreria | transformers (>=5.17), custom_code, trust_remote_code=True |
| Tamano del repositorio | 24,0 GB |
| Opciones por consulta | hasta 26 |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador y decodificador de google/gemma-4-12B, un transformer decoder-only, pero elimina la cabeza de lenguaje de 262k tokens y la reemplaza por una proyección de baja dimensionalidad que produce un logit por respuesta candidata. El forward pass devuelve hasta 26 logits que se normalizan con softmax por pregunta. Soporta tres tipos de pregunta: `noul` (probabilidad de sí), `choice` (selección entre opciones con descripciones) y `score` (nivel esperado sobre una lista ordenada de criterios). El parámetro `temperature` (por defecto 0,7) permite agudizar o suavizar la distribución.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí menciona que el repositorio incluye código personalizado (`custom_code`) y que requiere `transformers>=5.17`. Entre las innovaciones destacables están la caché de prefijo (los resultados no cambian con 8 finales distintos y el procesamiento por lotes reduce la latencia de 270 ms a 64,3 ms) y la capacidad de responder varias preguntas en una sola llamada, lo que amortiza el coste del forward pass.

## Capacidades

- Clasificación binaria calibrada mediante preguntas `noul`, devolviendo la probabilidad de que la respuesta sea afirmativa.
- Elección única entre hasta 26 opciones mediante preguntas `choice`, con probabilidades por opción y una métrica de confianza.
- Puntuación sobre escalas ordenadas mediante preguntas `score`, devolviendo el nivel esperado y la distribución de probabilidades.
- Respuesta a múltiples preguntas sobre un mismo texto en una sola llamada (por ejemplo, tres preguntas en 166 ms).
- Enrutamiento y triaje de textos hacia equipos o categorías (facturación, devoluciones, etc.).
- Evaluación de tono, cortesía, quejas o presencia de preguntas en un texto.
- Caché de prefijo para reutilizar cómputo en consultas con el mismo estado.
- No genera texto libre: no soporta tool calling generativo, agentes multi-paso ni razonamiento encadenado en el sentido habitual.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del cliente y responde en una sola llamada preguntas `choice` para asignar el equipo (facturación, devoluciones) y `noul` para detectar si solicita reembolso, con latencias de decenas de milisegundos.
- Enrutamiento en atención al cliente automatizada: con 262k tokens de contexto puede procesar conversaciones multi-turno largas y decidir la siguiente acción sin generar respuestas libres.
- Moderación y control de calidad de contenido: preguntas `noul` sobre cortesía, presencia de quejas o peticiones de cancelación permiten filtrar mensajes antes de que lleguen a un agente humano.
- Puntuación de urgencia o sentimiento: preguntas `score` sobre una escala ordenada devuelven un nivel esperado con distribución de probabilidades, útil para priorizar colas de trabajo.
- Agentes de decisión en videojuegos y entornos simulados: la model card muestra partidas jugadas a Doom, Tetris, Super Mario Bros. y Flappy Bird, lo que ilustra su uso como política de decisión de baja latencia en bucles de control.
- Clasificación de documentos y formularios: extracción de decisiones tipadas (sí/no, categoría, nivel) sobre textos largos aprovechando la ventana de contexto heredada del modelo base.
- Pipelines de CI/CD y validación: integración como clasificador determinista con salida JSON estructurada para verificar condiciones sobre logs o descripciones de incidencias.

## Benchmarks y rendimiento

La model card incluye una comparación sobre 39 casos etiquetados (15 `noul`, 12 `choice`, 12 `score`) frente a Strands Decider 2B v19 (local) y la API alojada TypeSafe Jev. Los modelos locales se ejecutaron en un Mac con Apple Silicon (64 GB, MPS, bf16).

| Metrica | System One (Gemma 4 12B, local) | Strands Decider 2B v19 (local) | TypeSafe Jev API (alojada) |
|---|---|---|---|
| Mario | 5/5 | 5/5 | 5/5 |
| Tetris | 40/40 | 40/40 | 40/40 |
| Precision `noul` | 15/15 | 15/15 | 15/15 |
| Brier `noul` (menor es mejor) | 0,000003 | 0,0338 | 0,00035 |
| Precision `choice` | 11/12 | 12/12 | 12/12 |
| Precision `score` | 11/12 | 5/12 | 12/12 |
| Error medio `score` (niveles) | 0,09 | 0,48 | 0,004 |
| Latencia p50, 1 pregunta | 117 ms | 96 ms | 144 ms |
| Latencia p50, 3 preguntas | 332 ms | 121 ms | 164 ms |
| Tamano | ~24 GB | ~2B parametros | no aplica |

En una RTX 5090, la model card reporta una latencia mediana de 34,1 ms para una decisión en caliente (55 llamadas: p50 34,1 ms, p95 35,0 ms, maximo 36,3 ms), 64,3 ms por lotes frente a 270 ms sin lotes para 8 finales, y 166 ms para una peticion de 5 preguntas. El conjunto de pruebas reporta 141 tests superados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en bfloat16 para los pesos completos (11,96B parametros); no se documentan cuantizaciones alternativas.
- GPU recomendadas: RTX 5090 (usada en los benchmarks de la model card), A100 40/80 GB, H100, o cualquier GPU con al menos 24 GB de VRAM para bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX 5090); en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: transformers (>=5.17) con `trust_remote_code=True` y `device_map="auto"`; también mediante `pipeline("system-one", ...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 34,1 ms por decisión en caliente en RTX 5090; 64,3 ms por lotes de 8 finales; 166 ms para 5 preguntas en una petición. En Apple Silicon MPS, p50 de 117 ms para 1 pregunta y 332 ms para 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision `score` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One (Gemma 4 12B) | ~12B | 262k | 11/12 (error 0,09) | gemma | Hugging Face, local |
| Strands Decider 2B v19 | ~2B | no disponible | 5/12 (error 0,48) | no disponible | local |
| TypeSafe Jev API | no disponible | no disponible | 12/12 (error 0,004) | no disponible | API alojada |

System One ofrece mejor calibración en `noul` (Brier 0,000003) y mejor precisión en `score` que Strands Decider 2B, aunque es más lento en peticiones de varias preguntas (332 ms frente a 121 ms) y mucho más grande (~24 GB frente a ~2B parametros). Frente a la API Jev, empata en `noul` y `choice` pero queda por detrás en `score` (11/12 frente a 12/12) y en latencia de 3 preguntas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni soporta tool calling generativo, agentes multi-paso o razonamiento encadenado.
- El límite de 26 opciones por consulta restringe los espacios de decisión grandes.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni idiomas soportados; se desconoce el comportamiento fuera del inglés.
- Riesgo de alucinación reducido por el formato cerrado, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que imponen restricciones y obligaciones de atribución.
- Requiere `transformers>=5.17` y `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- El rendimiento reportado se basa en muestras pequeñas (39 casos etiquetados y pruebas manuales), por lo que la generalización no está validada a gran escala.
- El repositorio es de 24 GB, lo que encarece el despliegue frente a alternativas de 2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stephenlb/system-one-model
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Strands Decider (comparativa): https://strandsagents.com/blog/introducing-strands-decider/
- TypeSafe Jev API (comparativa): https://docs.typesafe.ai/introduction/quickstart
- Video de demo (Doom): https://huggingface.co/stephenlb/system-one-model/resolve/main/typesafe-replica-doom-game-only.mp4
- Video de demo (Tetris): https://huggingface.co/stephenlb/system-one-model/resolve/main/tetris.mp4
- Video de demo (Super Mario Bros.): https://huggingface.co/stephenlb/system-one-model/resolve/main/mario-world-1.mp4
- Video de demo (Flappy Bird): https://huggingface.co/stephenlb/system-one-model/resolve/main/jev-system-one-replica-flappy-bird.mp4
