# Z3NN001/Opal-decision-1-MLX-bf16

## Resumen

Opal-decision-1-MLX-bf16 es un modelo de decisión multimodal de aproximadamente 438,7 millones de parámetros, desarrollado por Z3NN001 (zen-ai), especializado en responder preguntas de opción múltiple sobre vídeo e imágenes. En lugar de generar texto libre, el modelo recibe una pregunta junto con una lista de opciones (criterios) y devuelve la opción seleccionada acompañada de una probabilidad por cada alternativa. Está construido sobre un backbone de embeddings de Gemma 2 (`embedding_gemma2`) y se distribuye en formato MLX bf16 para su ejecución en GPU de Apple silicon.

El modelo resuelve un problema concreto: clasificar y puntuar contenido visual sin necesidad de prompting generativo ni de ajuste por tarea. Al estar orientado a decisión cerrada, evita divagaciones y ofrece salidas deterministas y acotadas a las opciones proporcionadas, con confianza cuantificada. Es relevante por su tamaño reducido (0,9 GB de repositorio), su ejecución local sin conexión y su soporte multilingüe (inglés, español, francés, italiano y alemán), lo que lo hace apto para pipelines de etiquetado, enrutado y análisis de vídeo en máquinas de consumo.

La versión publicada corresponde a un fine-tune del modelo base `Z3NN001/Opal-decision-1-bf16`, con licencia Apache 2.0 y pipeline declarado `video-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de embeddings Gemma 2 (`embedding_gemma2`) con cabeza de decisión sobre opciones; detalles internos no disponibles |
| Parametros totales | 438.760.472 (aproximadamente 440 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta versión); el autor publica también GGUF bf16 y Q8_0 |
| Idiomas soportados | en, es, fr, it, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX bf16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone de embeddings de Gemma 2 (`embedding_gemma2`) y añade una cabeza de decisión que puntúa cada opción proporcionada por el usuario, devolviendo una distribución de probabilidad sobre los criterios. No es un modelo generativo: no produce texto libre, sino que selecciona una de las alternativas recibidas. La información disponible no detalla la composición exacta de la cabeza de decisión ni la estrategia de fusión entre modalidades (vídeo, imagen y texto de la pregunta).

Respecto al entrenamiento, la model card indica que los clips de evaluación se mantuvieron separados de los datos de entrenamiento, sin solapamiento. No se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo base es `Z3NN001/Opal-decision-1-bf16`, del que esta versión MLX es un fine-tune orientado a ejecución en Apple silicon. Para vídeo, el modelo muestrea 4 fotogramas distribuidos a lo largo del clip.

## Capacidades

- Decisión cerrada entre opciones escritas por el usuario: qué ocurre, dónde, con qué objeto, quién, qué color, qué viene después.
- Puntuación ordinal en escalas definidas por el usuario (peligro, esfuerzo, velocidad, etc.).
- Respuesta a varias preguntas sobre el mismo clip en una sola pasada.
- Detección de opción ausente mediante la inclusión de "none of these" en los criterios.
- Lectura de texto en pantalla: títulos, subtítulos, carteles y fechas, eligiendo entre opciones dadas.
- Localización temporal en vídeos largos: repetición de la misma pregunta a lo largo del vídeo para detectar el momento en que cambia la respuesta.
- Confianza cuantificada: una probabilidad por cada opción en cada respuesta.
- Multilingüe: responde en inglés y español y comprende preguntas en francés, italiano y alemán.
- Procesamiento local sin conexión ni API; entrada de vídeo, imagen, imagen PIL o lista de fotogramas PIL.

## Casos de uso

- Etiquetado y ordenación automática de vídeos y fotos: el modelo permite clasificar material audiovisual con preguntas propias sin reentrenamiento, usando las opciones como taxonomía y el umbral de probabilidad como filtro de calidad.
- Enrutado y filtrado en pipelines de contenido: al devolver una probabilidad por opción, se puede fijar un umbral de confianza para decidir qué clips pasan a revisión humana y cuáles se procesan automáticamente.
- Localización de momentos en grabaciones largas: repitiendo la misma pregunta en ventanas de 10 segundos sobre un vídeo de 15 minutos, el modelo señala en qué tramo cambia la respuesta (por ejemplo, cuándo una persona sostiene un teléfono).
- Verificación de texto en pantalla: comprobar si un título, cartel, subtítulo o fecha coincide con una lista de candidatos, útil en control de calidad de emisiones o archivos.
- Visión para agentes y aplicaciones: un agente formula preguntas con opciones acotadas y recibe una decisión con confianza, lo que evita salidas generativas impredecibles en bucles automatizados.
- Clasificación de acciones y escenas: con 10 opciones, el autor reporta un 86 % en inglés y un 88 % en español al nombrar la acción, lo que sirve para catalogar bibliotecas de vídeo.
- Evaluación de riesgos o esfuerzo en clips: la modalidad de puntuación ordinal permite asignar niveles (por ejemplo, cinco niveles de peligro o esfuerzo) con probabilidad asociada, aplicable a revisión de seguridad o análisis deportivo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (clips de test separados del entrenamiento):

| Prueba | Resultado |
|---|---|
| Preguntas en español sobre 24 vídeos aleatorios, 4 opciones cada una | 75 de 80 |
| Texto en pantalla con opciones parecidas (un vídeo) | 19 de 19 |
| Las mismas 15 preguntas en italiano, francés y alemán | 15, 14 y 14 de 15 |
| Nombrar la acción, 10 opciones, inglés | 86 % |
| Nombrar la acción, 10 opciones, español | 88 % |

Acuerdo con un modelo de visión mucho mayor sobre unos 590 clips de test, preguntado en inglés y español:

| Pregunta | Acuerdo |
|---|---|
| ¿Dónde está? | 96 % |
| ¿Qué objeto aparece? | 91 % |
| ¿Cuántas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| ¿Qué plano es? | 85 % |
| ¿Cuánto esfuerzo? (5 niveles) | 74 %, y 99 % dentro de un nivel |
| ¿Cuánta velocidad? (5 niveles) | 65 %, y 98 % dentro de un nivel |

Velocidad reportada en un Mac mini M4: aproximadamente 0,5 s por clip, incluyendo varias preguntas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB en bf16, por lo que la inferencia cabe holgadamente en memoria unificada de Apple silicon.
- GPU recomendadas: GPU de Apple silicon (M1 o superior); probado en Mac mini M4. La versión MLX está orientada a Apple GPU.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple silicon. Para NVIDIA, MPS o CPU existe la versión PyTorch bf16; para Windows, Linux y macOS existe la versión GGUF (bf16 y Q8_0) para llama.cpp.
- Opciones de despliegue: MLX (esta versión), PyTorch bf16 (NVIDIA GPU, Apple MPS o CPU) y llama.cpp mediante GGUF.
- Latencia y throughput: aproximadamente 0,5 s por clip en Mac mini M4, con varias preguntas incluidas. No se reportan cifras de throughput para otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas formales con modelos de la misma categoría en la información disponible. Como referencia cualitativa, el propio autor compara su acuerdo con un modelo de visión de mayor tamaño (sin nombrarlo) sobre unos 590 clips, obteniendo entre un 65 % y un 96 % de coincidencia según la pregunta. No hay datos suficientes para comparar parámetros, contexto o licencia frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opal-decision-1-MLX-bf16 | ~440 M | No disponible | Apache 2.0 | MLX, PyTorch bf16, GGUF |
| Modelo de visión de referencia del autor | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de decisión cerrada: no genera texto libre ni responde preguntas abiertas; la calidad depende de que las opciones cubran la respuesta correcta (de ahí la recomendación de incluir "none of these").
- Riesgo de alucinación acotado pero presente: puede elegir una opción incorrecta con alta confianza; las probabilidades reportadas deben calibrarse por caso de uso.
- Rendimiento ordinal limitado en escalas finas: 65 % de acuerdo en velocidad y 74 % en esfuerzo con 5 niveles, aunque el 98-99 % cae dentro de un nivel del valor de referencia.
- Cobertura lingüística: responde en inglés y español; en francés, italiano y alemán comprende preguntas pero el autor no declara generación de respuestas en esos idiomas.
- Muestreo de vídeo fijo en 4 fotogramas por clip: puede perder eventos breves o detalles finos en clips largos o de movimiento rápido.
- Longitud de contexto no documentada: no hay garantía publicada sobre el número máximo de opciones o la longitud de las instrucciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base `Z3NN001/Opal-decision-1-bf16`.
- Esta versión MLX está pensada para Apple silicon; para otros entornos debe usarse la variante PyTorch o GGUF.
- El repositorio tiene pocas descargas (47) y ningún like en el momento de la consulta, lo que indica adopción temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face (MLX bf16): https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- Modelo base PyTorch bf16: https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Versión GGUF (bf16 y Q8_0): https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
