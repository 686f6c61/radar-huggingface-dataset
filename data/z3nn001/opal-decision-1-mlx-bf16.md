# Z3NN001/Opal-decision-1-MLX-bf16

## Resumen

Opal-decision-1-MLX-bf16 es una conversión al formato MLX (Apple silicon) de Opal-decision-1-bf16, un modelo de decisión multimodal desarrollado por Z3NN001 (zen-ai) que responde a preguntas sobre vídeo e imágenes eligiendo entre un conjunto cerrado de opciones proporcionadas por el usuario. No es un modelo generativo: no produce texto libre, sino que selecciona una de las alternativas con una probabilidad asociada, lo que elimina el riesgo de divagación y garantiza respuestas estructuradas.

El modelo se construye sobre un backbone `embedding_gemma2` con aproximadamente 438,8 millones de parámetros totales (unos 440 M según el autor) y está orientado a tareas de clasificación de vídeo, respuesta de preguntas visuales y de vídeo, y clasificación de imágenes. Soporta inglés y español como idiomas de salida, y comprende preguntas en francés, italiano y alemán. Su propuesta diferencial es la ejecución local y privada (sin API ni conexión a internet) con latencias de alrededor de medio segundo por clip en un Mac mini M4.

La relevancia actual radica en su enfoque de "modelo de decisión" para agentes y pipelines de visión: en lugar de pedir a un VLM generativo que razone en texto libre, se le plantean opciones cerradas y devuelve una elección con nivel de confianza, lo que facilita umbrales de decisión, enrutado y filtrado automatizado con coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `embedding_gemma2` con cabeza de decisión (modelo de decisión multimodal, no generativo) |
| Parametros totales | 438.760.472 (~440 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa 4 fotogramas por clip de vídeo; ventana temporal configurable por `start` en segundos) |
| Tipos de cuantizacion | bf16 (esta versión MLX); el autor publica también GGUF bf16 y Q8_0 |
| Idiomas soportados | en, es, fr, it, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repo | 0,9 GB |
| Pipeline | video-classification |
| Modelo base | Z3NN001/Opal-decision-1-bf16 |

## Arquitectura y entrenamiento

Opal-decision-1 emplea un backbone de tipo `embedding_gemma2` (familia Gemma 2 en variante de embeddings) sobre el que se añade una cabeza de decisión que puntúa un conjunto finito de opciones proporcionadas en el prompt. El modelo procesa entradas visuales (imágenes, listas de fotogramas o vídeo del que se muestrean 4 fotogramas distribuidos a lo largo del clip) junto con una instrucción en lenguaje natural y una lista de criterios, y devuelve una distribución de probabilidad sobre esas opciones, tanto en modo `choice` (elección categórica) como en modo `score` (escala ordinal con nivel asociado).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor reporta que el modelo fue evaluado en vídeos no vistos durante el entrenamiento, lo que sugiere un conjunto de evaluación held-out, pero no se detalla el procedimiento de entrenamiento. La innovación técnica destacable es el paradigma de decisión cerrada con probabilidades por opción, que permite umbralizar la confianza y detectar cuándo la respuesta correcta no está entre las opciones (mediante la opción "none of these").

## Capacidades

- Elección entre opciones cerradas sobre contenido de vídeo e imagen: qué ocurre, dónde, con qué objeto, quién, qué color, qué viene después.
- Puntuación ordinal en escalas definidas por el usuario (peligro, esfuerzo, velocidad, etc.) con nivel numérico asociado.
- Respuesta a varias preguntas simultáneas sobre el mismo clip.
- Detección de ausencia de respuesta cuando se incluye la opción "none of these".
- Lectura de texto en pantalla (títulos, subtítulos, carteles, fechas) contrastándolo con opciones dadas.
- Localización temporal de un momento en vídeos largos mediante consultas repetidas con ventana deslizante (`start`).
- Salida con probabilidad por opción (una probabilidad por alternativa).
- Multilingüe: responde en inglés y español, y comprende preguntas en francés, italiano y alemán.
- Ejecución local y privada, sin conexión a internet ni API.
- No genera texto libre; siempre devuelve una de las opciones proporcionadas.

## Casos de uso

- Etiquetado y clasificación automática de vídeos o fotos: el modelo permite definir las categorías mediante preguntas y opciones sin reentrenamiento, adecuado para organizar archivos multimedia con criterios propios (por ejemplo, "¿qué actividad se realiza?" con opciones definidas por el usuario).
- Enrutado y filtrado con umbral de confianza: al devolver una probabilidad por opción, se puede fijar un umbral (por ejemplo, 0,9) para derivar contenido a revisión humana o a distintas colas de procesamiento en pipelines de moderación o curación.
- Localización de momentos en grabaciones largas: aplicando la misma pregunta con ventana deslizante de 10 segundos sobre un vídeo de clase, partido o reunión, se detecta en qué tramo cambia la respuesta (por ejemplo, cuándo alguien sostiene un teléfono).
- Verificación de texto en pantalla: comprobar si un título, cartel o subtítulo coincide con una lista de opciones candidatas, útil en control de calidad de emisiones o indexación de contenido.
- Visión para agentes y aplicaciones: un agente plantea a Opal una pregunta con opciones y recibe una decisión con confianza, lo que simplifica la integración en flujos de automatización sin necesidad de un VLM generativo.
- Evaluación rápida de riesgo o esfuerzo en vídeo: mediante el modo `score` con cinco niveles, se puede clasificar la peligrosidad de una escena o el esfuerzo físico en un clip para aplicaciones de seguridad laboral o análisis deportivo.
- Procesamiento privado en local: al ejecutarse sin red en Apple silicon, es adecuado para material sensible (vídeo médico, doméstico o corporativo) que no puede salir de la máquina.

## Benchmarks y rendimiento

Resultados reportados por el autor en vídeos no vistos durante el entrenamiento:

| Prueba | Resultado |
|---|---|
| Preguntas en español sobre 24 vídeos aleatorios, 4 opciones cada una | 75 de 80 |
| Texto en pantalla con opciones parecidas (un vídeo) | 19 de 19 |
| Las mismas 15 preguntas en italiano, francés y alemán | 15, 14 y 14 de 15 |
| Nombrar la acción, 10 opciones, inglés | 86 % |
| Nombrar la acción, 10 opciones, español | 88 % |

Acuerdo con un modelo de visión mucho mayor sobre unos 590 clips no vistos (mitad en inglés, mitad en español):

| Pregunta | Acuerdo |
|---|---|
| ¿Dónde está? | 96 % |
| ¿Qué objeto aparece? | 91 % |
| ¿Cuántas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| ¿Qué tan cerca está el plano? | 85 % |
| ¿Cuánto esfuerzo? (5 niveles) | 74 %, y 99 % dentro de un nivel |
| ¿Qué velocidad? (5 niveles) | 65 %, y 98 % dentro de un nivel |

Velocidad reportada: aproximadamente 0,5 s por clip en un Mac mini M4, incluyendo varias preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,9 GB en bf16 (tamaño del repo); en cuantización Q8_0 (GGUF) el peso sería algo menor, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: Apple silicon (GPU de Mac) para esta versión MLX; el autor indica que la versión PyTorch bf16 corre en GPU NVIDIA, Apple MPS o CPU, y la versión GGUF en llama.cpp sobre Windows, Linux y macOS.
- Cabe en hardware de consumo: sí; probado en Mac mini M4 y ejecutable en CPU o MPS con la versión PyTorch.
- Opciones de despliegue: MLX (esta versión), PyTorch (bf16), llama.cpp con GGUF (bf16 y Q8_0).
- Latencia y throughput: aproximadamente 0,5 s por clip en Mac mini M4 con varias preguntas incluidas; no se reportan cifras de throughput para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa de categoría, los modelos de decisión cerrada con backbone de embeddings (como este) se diferencian de los VLM generativos de tamaño similar en que no producen texto libre y devuelven probabilidades por opción, lo que reduce el coste de integración en pipelines de enrutado, a cambio de limitar la salida a las opciones predefinidas por el usuario.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opal-decision-1-MLX-bf16 | ~440 M | No disponible (4 fotogramas por clip) | apache-2.0 | Hugging Face (MLX, PyTorch, GGUF) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no genera texto libre: solo puede responder dentro del conjunto de opciones proporcionadas; si la respuesta correcta no está en la lista, debe incluirse "none of these" para que pueda indicarlo.
- Riesgo de alucinación limitado por diseño (siempre elige una opción), pero puede seleccionar una opción incorrecta con confianza alta; conviene usar umbrales de probabilidad.
- En escalas ordinales de velocidad el acuerdo con un modelo mayor baja al 65 % (aunque el 98 % queda dentro de un nivel), por lo que las decisiones finas de velocidad son menos fiables.
- El muestreo de solo 4 fotogramas por clip puede perder eventos breves o detalles temporales finos.
- Limitaciones de idioma: responde en inglés y español; comprende preguntas en francés, italiano y alemán, pero la calidad de respuesta en esos idiomas no está garantizada más allá de las pruebas reportadas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- Esta versión MLX está orientada a Apple silicon; para otras plataformas debe usarse la versión PyTorch o GGUF del mismo autor.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo en producción.

## Enlaces

- Modelo en Hugging Face (MLX bf16): https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- Modelo base PyTorch bf16: https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Versión GGUF (bf16 y Q8_0): https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
- Autor: Z3NN001 (zen-ai) en Hugging Face: https://huggingface.co/Z3NN001
