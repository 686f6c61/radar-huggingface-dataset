# y0f/huci

## Resumen

`y0f/huci` es un ajuste fino (fine-tune completo) de SmolLM2-135M-Instruct realizado por el usuario y0f, orientado a mantener una única persona conversacional en turnos cortos de chat. El modelo tiene 134,5 millones de parámetros y emplea la arquitectura decoder de estilo Llama que hereda del modelo base, con 30 capas, dimensión oculta de 576 y atención agrupada en 9 cabezas de consulta y 3 de clave/valor.

Su rasgo diferencial no es la capacidad conversacional general, sino la de ejecutarse íntegramente dentro de fragment shaders en WebGL. Para ello el repositorio publica una carpeta `shader/` con los pesos convertidos a `float16` little-endian, un `model.json` con offsets y formas de los tensores y una disposición de tensores distinta a la de transformers (ganancias de normalización plegadas en las matrices posteriores y matriz QKV unificada).

Se trata de un modelo experimental de nicho, con 109 descargas y 1 "like" en el Hub, publicado el 28 de diciembre de 2026. Es relevante para quien investigue inferencia de modelos de lenguaje en GPU desde el navegador sin dependencias nativas, o para quien necesite un prototipo de chat minimalista con una persona fija y respuestas de una o dos frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de estilo Llama, 30 capas, dimension oculta 576, 9 cabezas de consulta y 3 de clave/valor (GQA) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publican pesos en bfloat16/float16; en `shader/` los tensores se empaquetan como float16 little-endian) |
| Idiomas soportados | Ingles unicamente (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de transformers) y binarios `weights-0.bin` a `weights-2.bin` en float16 para el runtime de shaders |
| Tokenizador | BPE a nivel de byte, 49.152 piezas, sin cambios respecto al modelo base |
| Libreria | transformers |
| Pipeline | text-generation |
| Region | us |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo Llama con 30 capas, anchura de 576, 9 cabezas de query y 3 de key/value, sin cambios estructurales respecto a SmolLM2-135M-Instruct. El tokenizador también se mantiene idéntico, con 49.152 piezas BPE a nivel de byte. La innovación relevante no está en la arquitectura del modelo, sino en el formato de exportación para el runtime de fragment shaders: las ganancias de las normalizaciones se pliegan en las matrices que leen su salida y los tensores de query, key y value se fusionan en una única matriz, por lo que los tensores publicados en `shader/` no se corresponden uno a uno con los de transformers.

El entrenamiento consistió en un ajuste fino completo durante 4 épocas, tamaño de lote 32, optimizador AdamW con tasa de aprendizaje de 1e-4 y planificador coseno, en precisión bfloat16, calculando la pérdida únicamente sobre las respuestas. El conjunto de datos es `y0f/huci-conversations`, con 6.409 conversaciones tras el filtrado y 250 reservadas para evaluación mediante agrupación por línea de apertura. No se indica el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; al partir de SmolLM2-135M-Instruct, las alineaciones previas del modelo base forman parte de su punto de partida, pero no del ajuste descrito.

## Capacidades

- Generación de texto conversacional en inglés con una persona fija (Huci, un gato negro pequeño hecho de luz).
- Mantenimiento de persona mediante una única línea de sistema en formato ChatML.
- Retención de hechos de turnos anteriores en casos sencillos: 9 de 12 pruebas superadas.
- Autopresentación: acierta el nombre en 22 de 25 pruebas.
- Control de longitud: 40 de 40 respuestas terminan dentro de 60 tokens y 40 de 40 no superan los 110 caracteres.
- Uso de primera persona en 38 de 40 respuestas.
- No tiene capacidades de razonamiento, código, matemáticas, visión, audio ni tool calling documentadas. El modelo base 135M no incluye función de llamada a herramientas y la model card no declara soporte de agentes ni de etiquetas think.

## Casos de uso

- Prototipo de chat en navegador con imagen de marca fija: el modelo está pensado para cargarse en fragment shaders WebGL (`shader/weights-*.bin` + `model.json`), lo que permite ofrecer un asistente conversacional de persona fija sin backend y sin instalar dependencias nativas.
- Demostraciones de inferencia en GPU sin servidor: para explicar pipelines de inferencia completa (tokenización BPE, capas, muestreo con temperatura 0.3 y top_k 0) dentro de un shader, el repo aporta `model.txt` con puntuaciones de referencia útiles para validar implementaciones.
- Arte interactivo y experiencias web breves: el límite de 110 caracteres por respuesta y de 60 tokens encaja con burbujas de chat de tamaño restringido, como instalaciones web o extensiones de navegador con una mascota virtual.
- Tests de regresión para runtimes de shaders: las tablas de "Behaviour checks" del autor (estado del nombre, memoria de turnos, longitud) permiten comprobar que una implementación en GLSL/WebGL reproduce el comportamiento del modelo en transformers.
- Evaluación académica de ajuste fino de modelos diminutos: con datos y código de entrenamiento en el repo y 250 conversaciones reservadas, sirve como caso de estudio reproducible de fine-tuning completo sobre 134,5 M de parámetros con 6.409 diálogos.
- Filtrado y moderación de respuestas generadas: consultar el modelo para saber si un texto de entrada mantiene la persona y el registro del chat (primera persona, tono, longitud) mediante comprobaciones simples, aprovechando su naturaleza determinista al templo bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta las comprobaciones de comportamiento de la tabla siguiente, evaluadas con prompts fijos que no aparecen literalmente en los datos de entrenamiento, con muestreo a temperatura 0,3 (`train/eval.py` del repositorio):

| Comprobacion | Superadas |
|---|---|
| Dice su nombre cuando se le pregunta | 22 de 25 |
| Usa un hecho de un turno anterior | 9 de 12 |
| Termina dentro de 60 tokens | 40 de 40 |
| Como maximo 110 caracteres | 40 de 40 |
| Primera persona | 38 de 40 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 134,5 M de parámetros, lo que equivale a unos 269 MB en bfloat16 y a unos 135 MB en int8. No se publican datos de cuantización cuantizada oficiales.
- Cabe en cualquier GPU de consumo actual, incluidas integradas; la model card está orientada a ejecutarlo incluso en el shader de fragmentos de un navegador WebGL.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier solución que ejecute una GPU de consumo, A100 o H100 es sobrada y el cuello de botella será el de despliegue, no el de memoria.
- Opciones de despliegue: librería transformers (ejemplo de la model card), text-generation-inference (tag de endpoint) y el runtime propio de fragment shaders del repositorio `github.com/y0f/huci`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| y0f/huci | 134,5 M | No disponible | Comprobaciones de persona 22/25, memoria 9/12, longitud 40/40 | No disponible | Hugging Face (109 descargas) |
| HuggingFaceTB/SmolLM2-135M-Instruct (modelo base) | 135 M | No disponible | Base del ajuste; comprobaciones de persona propias no disponibles | No disponible | Hugging Face |
| Otros SmolLM2 (360M, 1.7B) | 360 M / 1,7 B | No disponible | No disponibles en esta informacion | No disponible | Hugging Face |

La comparativa se limita al modelo base, porque el modelo es un fine-tune directo de `SmolLM2-135M-Instruct`; los datos de contexto y licencias del base no vienen en el material proporcionado.

## Limitaciones y advertencias

- Una sola persona y solo en inglés; no está pensado para otras identidades ni para idiomas distintos del inglés.
- Respuestas de una o dos frases; no sirve para conversaciones largas ni para análisis complejos.
- Poco fiable en hechos y en aritmética, como declara el propio autor.
- La memoria entre turnos solo funciona en casos sencillos; 9 de 12 pruebas superadas frente a 22 de 25 de autopresentación.
- Algunas respuestas pueden ser vacías de contenido.
- Licencia no disponible en la información de Hugging Face: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base antes de producción.
- El repo pesa 1,3 GB, por lo que incluye artefactos adicionales (`shader/` y tokenizador) más allá de los pesos en safetensors.
- La disposición de tensores en `shader/` es distinta a la de transformers; no se pueden intercambiar directamente sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0f/huci
- Repositorio del autor: https://github.com/y0f/huci
- Dataset de conversaciones: https://huggingface.co/datasets/y0f/huci-conversations
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
