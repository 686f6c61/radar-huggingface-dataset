# wudq/UEmo-D1

## Resumen

UEmo-D1 es un modelo de reconocimiento de emociones multimodal desarrollado por el autor wudq, presentado en el articulo "UEmo-D1: An Efficient and Calibrated Decision Model for Unified Multimodal Emotion Recognition". Se construye como un ajuste fino del modelo Qwen2.5-Omni-3B y se publica como un checkpoint de inferencia autocontenido que incluye el decodificador de texto, el codificador visual, el codificador de audio y los parametros de bajo rango entrenados, de modo que no requiere descargar el modelo base por separado.

El modelo no genera texto libre: su funcion es actuar como un clasificador de decisiones. Recibe contenido multimodal (texto, imagen, audio y video con audio), una instruccion y un conjunto de entre 1 y 26 opciones candidatas, y devuelve unicamente la letra de la opcion seleccionada. Ademas, expone probabilidades calibradas sobre las opciones validas mediante un softmax con temperatura fija de 1,0790077648040843 aplicado a los logits de las letras candidatas.

Con 4.733.398.016 parametros totales y un tamano de repositorio de 9,5 GB, el modelo resulta relevante para tareas de reconocimiento emocional donde se necesita una salida discreta, calibrada y reproducible en lugar de texto generativo. Su licencia es la Qwen Research License, lo que restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen2.5-Omni-3B (decodificador de texto, codificador visual y codificador de audio) con parametros de bajo rango sin fusionar y atencion bidireccional sobre el prefijo de entrada |
| Parametros totales | 4.733.398.016 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye con los parametros de bajo rango en su precision original) |
| Idiomas soportados | en, zh |
| Licencia | Qwen Research License (uso no comercial para investigacion o evaluacion; uso comercial requiere autorizacion del licenciante original) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

UEmo-D1 parte de Qwen2.5-Omni-3B, un modelo multimodal que combina un decodificador de texto con codificadores especializados para vision y audio. Sobre esa base se anaden parametros de bajo rango entrenados que se mantienen sin fusionar en su precision original para preservar las salidas validadas del modelo. Una particularidad tecnica importante es que el modelo aplica atencion bidireccional sobre el prefijo completo de entrada, por lo que no debe cargarse como un modelo causal Qwen convencional: es necesario usar el cargador incluido con `trust_remote_code=True` y la version fijada de Transformers.

El proceso de inferencia ensambla el contenido multimodal, la instruccion y las opciones candidatas en una plantilla comun de decision, y el modelo emite la letra de la opcion elegida. La calibracion se realiza leyendo los logits del siguiente token correspondientes a las letras validas y aplicando un softmax con temperatura fija de 1,0790077648040843 exactamente una vez. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El repositorio no incluye estados del optimizador, datos de entrenamiento, datos de evaluacion, checkpoints intermedios ni componentes de generacion de voz.

## Capacidades

- Reconocimiento de emociones a partir de texto, imagen, audio y video con audio emparejado.
- Clasificacion por opciones: acepta entre 1 y 26 opciones candidatas unicas y devuelve la letra correspondiente, no un identificador global fijo de emocion.
- Salida de probabilidades calibradas sobre las opciones validas mediante el flag `--probabilities`.
- Procesamiento de contexto previo opcional mediante un objeto `context` con sus propias listas de texto, imagen, audio y video.
- Procesamiento de audio completo convertido a mono 16 kHz, sin limite fijo de 16 fotogramas.
- Muestreo de video a 2 FPS con presupuestos de pixeles de 448² para imagen y 224² para video.
- Capacidades multilingues limitadas a ingles y chino.
- No soporta generacion de texto libre ni tool calling; su salida esta restringida a la seleccion de opciones.

## Casos de uso

- Analisis de sentimiento y emocion en resenas de producto: se envian el texto de la resena y un conjunto de etiquetas emocionales como opciones, y el modelo devuelve la etiqueta mas probable con su probabilidad calibrada, lo que permite umbralizar decisiones automaticas.
- Moderacion de contenido en plataformas: el modelo puede clasificar publicaciones de texto o imagen en categorias emocionales o de riesgo definidas como opciones, aprovechando la calibracion para reducir falsos positivos.
- Investigacion en psicologia y ciencias sociales: permite etiquetar corpus multimodales (entrevistas en audio o video) con categorias emocionales controladas por el investigador, manteniendo la reproducibilidad gracias a la temperatura fija.
- Analisis de interacciones en atencion al cliente: a partir de grabaciones de audio o video de llamadas, el modelo clasifica la emocion del cliente en cada segmento con opciones predefinidas, facilitando la priorizacion de casos.
- Evaluacion de accesibilidad y experiencia de usuario: clasificacion de reacciones emocionales en videos de pruebas de usuario, con soporte de contexto previo para tener en cuenta la secuencia de la interaccion.
- Anotacion asistida en pipelines de datos: integracion como paso de etiquetado en flujos de curacion de datasets multimodales, donde la salida discreta y las probabilidades calibradas permiten filtrar muestras de baja confianza.
- Investigacion academica sobre reconocimiento emocional multimodal: el checkpoint autocontenido y la licencia de investigacion lo hacen adecuado para reproducir experimentos sin depender de descargas adicionales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 9,5 GB y el runtime validado se ejecuto en una NVIDIA RTX 4090, por lo que se necesita una GPU con al menos 24 GB de VRAM en precision original.
- El consumo de memoria aumenta con la duracion del audio, la longitud del video y el tamano del contexto.
- GPU recomendadas: NVIDIA RTX 4090 (configuracion validada); no se especifican otras GPU.
- Cabe en GPU de consumo: si, en una RTX 4090 segun la validacion del autor.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, con Transformers (version fijada), PyTorch 2.8.0 con CUDA 12.8 y FlashAttention 2.8.3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno validado: Linux, Python 3.12, CUDA y FlashAttention 2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UEmo-D1 | 4.733.398.016 | no disponible | Reconocimiento emocional multimodal por opciones | Qwen Research License (no comercial) | Hugging Face |
| Qwen2.5-Omni-3B | no disponible en la informacion | no disponible | Modelo multimodal generativo (base de UEmo-D1) | Qwen Research License | Hugging Face |
| Alternativas de reconocimiento emocional multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Research License restringe el uso a investigacion y evaluacion no comercial; cualquier uso comercial requiere autorizacion del licenciante original.
- El modelo no genera texto libre: solo devuelve la letra de una opcion entre las candidatas, lo que limita su uso a tareas de clasificacion con opciones predefinidas.
- La calibracion depende de aplicar la temperatura fija de 1,0790077648040843 exactamente una vez; aplicar otra temperatura o usar ajustes de muestreo en `generate()` invalida las probabilidades.
- El modelo usa atencion bidireccional sobre el prefijo, por lo que cargarlo como un modelo causal Qwen estandar produce resultados incorrectos; es obligatorio usar el cargador incluido con `trust_remote_code=True`.
- Solo soporta ingles y chino, lo que limita su aplicacion en otros idiomas.
- El audio de video no se extrae automaticamente: es necesario proporcionar el archivo de audio alineado por posicion con el video.
- No se incluyen datos de entrenamiento, evaluacion ni checkpoints intermedios, lo que dificulta la auditoria del proceso de entrenamiento.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El consumo de memoria crece con la duracion de audio y video y con el tamano del contexto, lo que puede provocar errores de memoria en entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wudq/UEmo-D1
- Articulo arXiv: https://arxiv.org/abs/2611.24481
- Repositorio GitHub: https://github.com/wdqqdw/UEmo-D1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
