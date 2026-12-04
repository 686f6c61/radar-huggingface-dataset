# SusanHill/zils-mini-px13

## Resumen

zils-mini-px13 es un modelo de clasificación y decisión multimodal publicado por el usuario SusanHill en Hugging Face, derivado por ajuste fino de Qwen/Qwen3.5-4B. A pesar del identificador del repositorio, la model card lo presenta como "pplx-decider-flash-v1.3", la variante pequeña de una familia de modelos "decider" orientada a responder preguntas estructuradas sobre un estado de entrada (texto o imágenes): elección entre opciones, preguntas booleanas, escalas de puntuación y extracción literal de fragmentos (verbo "Locate").

El modelo no es un generador de texto libre, sino un clasificador con esquema de petición fijo. Recibe un campo `state` (cadena, diccionario o lista) y una o varias `questions` tipadas, y devuelve respuestas con probabilidades calibradas por pregunta. Según la model card, está destilado del modelo de 27B de la misma familia v1.3 y comparte API, esquema y capacidades con él, incluido el soporte de imágenes.

Con 4.539.265.536 parámetros (4,54 mil millones) y un repositorio de 9,6 GB, es relevante para desarrolladores que necesitan enrutamiento, moderación, etiquetado o extracción de campos con latencia y coste bajos, sacrificando los últimos puntos de precisión frente al modelo grande. La información disponible no detalla la arquitectura interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; requiere código personalizado `pplx_decider`) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Se sabe que parte de Qwen/Qwen3.5-4B mediante ajuste fino y que se distribuye con código personalizado (`custom-code`) que implementa una clase `Decider` con métodos `decide` y `logits`. El modelo está destilado del miembro de 27B de la familia decider v1.3, según la model card.

El entrenamiento se orienta a un formato de decisión concreto: las opciones de cada pregunta se presentan al modelo bajo códigos de respuesta `A`, `B`, etc., y la salida es una distribución softmax restringida a las opciones válidas de cada pregunta. El repositorio incluye un `decision_config.json` con una temperatura ajustada sobre datos de calibración retenidos, aplicada una sola vez antes de la softmax. Existen dos modos de inferencia: `separate` (por defecto), donde cada pregunta se responde en su propia secuencia sin ver a las demás, e `isolated`, que codifica la petición completa en una sola secuencia con el diseño usado en entrenamiento, más barato con estados largos pero con respuestas que pueden variar ligeramente.

## Capacidades

- Clasificación por elección (`choice`): entre 1 y 255 opciones con descripción opcional, devolviendo opción, probabilidades por opción y confianza.
- Preguntas booleanas (`noul`): probabilidad de verdadero, con descripciones opcionales para cada valor.
- Puntuación ordinal (`score`): entre 2 y 255 niveles ordenados de menor a mayor, devolviendo índice esperado, probabilidades, leyenda y confianza.
- Extracción literal de fragmentos (`locate`): devuelve `spans` con posición inicial, final, texto y puntuación.
- Procesamiento multimodal: acepta imágenes en el campo `images` (rutas, data URI base64 u objetos PIL), redimensionadas conservando la relación de aspecto hasta 1.638.400 píxeles (1,6 MP).
- Múltiples preguntas por petición sobre el mismo estado, con modo `separate` o `isolated`.
- Acceso a logits crudos por pregunta mediante `decider.logits`, útil para ranking con el margen `true - false` de una pregunta `noul`.
- Procesamiento por lotes: acepta una lista de peticiones y devuelve las respuestas en el mismo orden.
- Validación de esquema: las peticiones que no cumplen el formato lanzan `pplx_decider.RequestError` antes de cualquier cómputo.
- No se documentan capacidades de generación de texto libre, código, matemáticas ni tool calling.

## Casos de uso

- Enrutamiento de tickets de soporte: con una pregunta `choice` cuyas opciones sean los equipos (facturación, soporte técnico, ventas) y descripciones de criterio, el modelo devuelve la opción y su probabilidad, lo que permite derivar automáticamente cada solicitud y aplicar umbrales de confianza para escalar a revisión humana.
- Priorización y triaje: una pregunta `noul` del tipo "¿está el cliente bloqueado ahora mismo?" devuelve P(true) y, vía `logits`, un margen que sirve para ordenar la cola de atención sin saturación en empates.
- Medición de sentimiento o frustración: una pregunta `score` con niveles como "calmado, levemente molesto, frustrado, enfadado" produce un índice esperado y probabilidades por nivel, útil para métricas agregadas de calidad de soporte.
- Extracción de campos en documentos: el verbo `locate` permite localizar literalmente números de pedido, importes o fechas dentro de un texto o de una imagen escaneada, devolviendo los offsets exactos del fragmento para su posterior validación.
- Moderación de contenido multimodal: combinando el campo `state` con `images`, se pueden clasificar publicaciones con texto e imagen en categorías de política mediante preguntas `choice` independientes en una sola petición.
- Etiquetado de datos a escala: al aceptar listas de peticiones y devolver probabilidades calibradas, encaja en pipelines de anotación automática donde se necesita confianza por etiqueta para filtrar los casos dudosos.
- Enrutamiento de bajo coste en producción: al estar destilado del modelo de 27B y requerir unos 8,5 GiB en BF16, puede desplegarse en una sola GPU para decidir cuándo merece la pena invocar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Perplexity sobre el decider para datos de rendimiento, formación y evaluación, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,5 GiB para los pesos en BF16, más memoria de trabajo, según la model card.
- GPU: se requiere una GPU CUDA; no se especifican modelos concretos recomendados.
- GPU de consumo: con unos 8,5 GiB de pesos en BF16, encaja en tarjetas con 12-16 GB o más (por ejemplo, RTX 4080 o 4090); en tarjetas de 8 GB habría que recurrir a cuantización, cuyos formatos no se documentan.
- Software: Python 3.12 o superior, con torch, transformers, safetensors, pillow, torchvision y huggingface-hub; el código se instala desde el directorio `source` del repositorio o con `pip install ./source`.
- Despliegue: la información disponible solo documenta el uso mediante la clase `Decider` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-px13 (pplx-decider-flash-v1.3) | 4,54 B | no disponible | Clasificador/decider multimodal | apache-2.0 | Hugging Face (repositorio indicado como privado en la model card) |
| pplx-decider-v1.3 (27B) | no disponible (27 B según la model card) | no disponible | Clasificador/decider multimodal | no disponible | Hugging Face (perplexity-ai) |
| Qwen/Qwen3.5-4B | 4 B (aproximado) | no disponible | Modelo generativo base | no disponible | Hugging Face |

El modelo grande de la familia comparte esquema y capacidades, pero prioriza precisión frente a latencia y coste; el modelo base Qwen3.5-4B es generativo y no ofrece el esquema de decisión estructurada. No se dispone de datos de benchmarks para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde al esquema de preguntas tipadas; usos fuera de ese esquema lanzan `RequestError`.
- En modo `separate`, las preguntas no se ven entre sí; cualquier información necesaria debe incluirse en el `state`.
- En modo `isolated`, entre el 1,5 % y el 2,2 % de las respuestas principales difieren del modo `separate` en las muestras del autor, por lo que las probabilidades pueden desplazarse según el conjunto de preguntas.
- La calibración con una única temperatura puede no ser adecuada para todas las tareas; se recomienda recalibrar con tráfico propio y usar umbrales por tarea.
- La model card indica que el repositorio es privado y requiere un token con acceso, lo que condiciona la disponibilidad real pese a la licencia apache-2.0.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un clasificador, el riesgo principal es una asignación errónea de etiqueta con alta confianza.
- No se especifican límites de longitud de contexto ni el comportamiento con estados muy largos.
- El límite de 1,6 MP por imagen puede degradar la lectura de documentos de alta resolución.
- El modelo se distribuye con código personalizado, lo que exige auditar el código antes de ejecutarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-px13
- Modelo de referencia de la familia: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Blog de Perplexity sobre el decider: https://www.perplexity.ai/hub/blog/perplexity-decider
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
