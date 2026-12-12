# ruslanmv/autoteach-miniworld-box

## Resumen

AutoTeach Miniworld Box es un clasificador de imágenes entrenado para interpretar la vista en primera persona del entorno 3D Miniworld y determinar la posición relativa de una caja roja: `left`, `ahead`, `right` o `not_visible`. Lo desarrolla el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, un marco de trabajo orientado a la creación de agentes automáticos para videojuegos y mundos 3D. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un componente perceptivo de pequeño tamaño pensado como banco de pruebas de un pipeline de entrenamiento mayor.

El modelo resuelve una tarea de clasificación visual muy acotada: dado un fotograma RGB de 160×120 píxeles, predecir en qué zona del campo de visión se encuentra el objetivo. Su relevancia es fundamentalmente metodológica: sirve como world de desarrollo para validar la fábrica de modelos de BOT-MMORPG-AI, las etiquetas geométricas generadas por el motor y el flujo de entrenamiento antes de escalar a entornos y tareas más complejas.

Arquitectónicamente se apoya en MobileNetV3, una red convolucional ligera, con una cabeza de cuatro clases. El repositorio de Hugging Face no contiene pesos publicados (tamaño de 0.0 GB) y el modelo se distribuye bajo licencia Apache-2.0. El autor lo describe explícitamente como una tarea de imagen fácil y como una herramienta para desarrolladores, no para jugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional) con cabeza de clasificación de 4 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 160×120 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB; la model card menciona carga mediante `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo emplea una MobileNetV3, una CNN diseñada para inferencia eficiente en dispositivos con recursos limitados, adaptada a una entrada RGB de 160×120 píxeles y una salida de cuatro clases discretas (`left`, `ahead`, `right`, `not_visible`). La arquitectura se genera mediante la fábrica de modelos de BOT-MMORPG-AI con el comando `factory.py make miniworld`, lo que indica que forma parte de un sistema parametrizable de creación de agentes perceptivos.

Los datos de entrenamiento provienen de los mundos OneRoom y FourRooms de Miniworld. Las etiquetas no se anotaron manualmente: se derivan de la geometría del motor, medidas desde la cámara y de su test de visibilidad, con la condición de que la imagen debía concordar con la etiqueta y descartando los ángulos situados entre zonas. No se especifica el número de imágenes de entrenamiento ni si hubo aumentos de datos, ajuste fino adicional o técnicas de regularización. Tampoco se documenta ningún proceso de RLHF, DPO o aprendizaje por refuerzo, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación de imágenes en primera persona de Miniworld en cuatro categorías discretas: caja a la izquierda, delante, a la derecha o no visible.
- Percepción visual ligera apta para bucles de inferencia de baja latencia en entornos 3D.
- Integración con el pipeline de BOT-MMORPG-AI como componente perceptivo de un agente mayor.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash de los pesos.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente autónomo, multilingüismo ni modalities adicionales como audio o vídeo.

## Casos de uso

- Banco de pruebas de percepción visual: sirve para validar de extremo a extremo la fábrica de modelos y el pipeline de entrenamiento de BOT-MMORPG-AI antes de abordar tareas más complejas.
- Navegación reactiva en Miniworld: un agente puede usar la salida de cuatro clases para decidir si girar a la izquierda, avanzar, girar a la derecha o buscar el objetivo, con una latencia muy baja al ser una MobileNetV3.
- Generación automática de etiquetas geométricas: el método de etiquetado a partir de la geometría del motor y su test de visibilidad es reutilizable para crear datasets de otros objetos y mundos.
- Docencia e investigación en agentes de videojuegos: ejemplo reproducible y de código abierto para estudiar cómo se combinan percepción CNN y control en un entorno 3D.
- Regresión de calidad del pipeline: el resultado de 1345/1346 en salas nuevas permite usarlo como referencia para detectar degradaciones cuando se modifica el sistema de entrenamiento.
- Prototipado de visión para robótica o simulación: la combinación de entrada de baja resolución y clasificación de posición relativa es trasladable a tareas de seguimiento de objetos en simuladores.

## Benchmarks y rendimiento

| Test | Aciertos | Notas |
|---|---|---|
| Imágenes reservadas de las salas de entrenamiento | 300 / 300 | Conjunto held-out |
| Salas nuevas grabadas con otra semilla | 1345 / 1346 | Generalización a entornos no vistos |
| Línea base "siempre not_visible" | 775 / 1346 (58%) | Referencia trivial |

El autor califica la tarea como fácil (una única caja roja en salas grises). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes, dado que se trata de una MobileNetV3 con entrada de 160×120; no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con soporte PyTorch, incluidas integradas.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; por la arquitectura cabe esperar latencias de milisegundos por fotograma en GPU, pero no se ha publicado una medición.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores perceptivos para Miniworld o agentes de videojuegos con este enfoque). Como referencia cualitativa, una CNN genérica tipo ResNet-18 o una MobileNetV3 preentrenada en ImageNet requeriría ajuste fino para esta tarea concreta, pero no se dispone de resultados comparables publicados.

## Limitaciones y advertencias

- Tarea deliberadamente simple: una sola caja roja sobre salas grises; el propio autor advierte que es una tarea fácil y no representa un desafío perceptivo real.
- No es un modelo de propósito general: solo clasifica cuatro posiciones relativas de un objeto concreto en Miniworld.
- El repositorio figura con 0.0 GB, por lo que los pesos podrían no estar efectivamente publicados en Hugging Face; conviene verificar su disponibilidad antes de integrarlo.
- Sesgos conocidos: no documentados; al entrenarse con etiquetas geométricas de dos mundos concretos, puede degradarse en otros mapas, iluminaciones u objetos distintos.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí puede producir clasificaciones erróneas en situaciones fuera de distribución (por ejemplo, ausencia de caja o vistas atípicas).
- Limitaciones de idioma: no aplica; no procesa texto.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar los avisos de copyright y licencia; el modelo no incluye archivos del juego Miniworld, que se distribuye por separado bajo la misma licencia.
- Para producción: no se documentan métricas de latencia, calibración ni robustez frente a cambios de resolución o color, por lo que se recomienda una validación propia antes de desplegarlo en un agente real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-miniworld-box
- Miniworld (Farama Foundation): https://miniworld.farama.org/
- Instalación de Miniworld: `pip install miniworld`
- Proyecto BOT-MMORPG-AI: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
