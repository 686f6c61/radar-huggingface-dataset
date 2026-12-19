# ruslanmv/autoteach-miniworld-box

## Resumen

AutoTeach · Miniworld: where is the red box? (test world) es un clasificador de imagen muy pequeno desarrollado por ruslanmv dentro del proyecto BOT-MMORPG-AI. Su tarea es concreta: a partir de una captura en primera persona de un entorno 3D Miniworld, predice en que direccion relativa se encuentra una caja roja entre cuatro clases posibles (`left`, `ahead`, `right`, `not_visible`). Se trata de un mundo de prueba para desarrolladores, no de un modelo de proposito general.

El modelo se basa en una arquitectura MobileNetV3 de vision por computador, con entrada RGB de 160x120 pixeles y una cabeza de clasificacion de 4 clases. Fue generado con la factoria de modelos de BOT-MMORPG-AI (`factory.py make miniworld`) y las etiquetas se derivan de la geometria del motor y de una prueba de visibilidad, filtrando las imagenes que no concuerdan.

Es relevante como ejemplo de pipeline completo de entrenamiento de agentes para videojuegos: datos sinteticos generados por el motor, etiquetado automatico por geometria, evaluacion en salas nuevas y empaquetado reproducible con verificacion de hash de pesos. Su utilidad practica se limita al ajuste y validacion de la infraestructura de entrenamiento del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificacion de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida en etiquetas fijas: `left`, `ahead`, `right`, `not_visible`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash de pesos verificado) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3, una red convolucional ligera disenada para inferencia eficiente en dispositivos con recursos limitados. La entrada es una imagen RGB de 160x120 pixeles y la salida es una distribucion sobre cuatro clases discretas que describen la posicion relativa de una caja roja respecto a la camara en primera persona.

Los datos de entrenamiento proceden de los mundos OneRoom y FourRooms de Miniworld. Las etiquetas se generan automaticamente a partir de la geometria del motor, midiendo la posicion de la caja respecto a la camara y aplicando la prueba de visibilidad del propio motor; solo se conservan las muestras en las que la imagen coincide con la etiqueta geometrica, y se excluyen los angulos intermedios entre zonas para evitar ambiguedad. No se documenta el numero de imagenes de entrenamiento, el numero de epocas ni si hubo aumentos de datos.

## Capacidades

- Clasificacion de imagen en primera persona en entornos 3D de Miniworld.
- Prediccion de la direccion relativa de un objeto (caja roja) en cuatro clases: `left`, `ahead`, `right`, `not_visible`.
- Inferencia sobre imagenes RGB de 160x120 pixeles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.
- No procesa audio ni video; solo fotogramas individuales.

## Casos de uso

- Validacion de pipelines de etiquetado automatico: sirve como referencia para comprobar que la generacion de etiquetas por geometria del motor y el filtrado de visibilidad producen datos coherentes antes de escalar a tareas mas complejas.
- Pruebas de integracion de la factoria de modelos BOT-MMORPG-AI: permite verificar que `factory.py make miniworld` genera artefactos cargables con `torch.load(weights_only=True)` y hash verificado.
- Deteccion basica de objetivos en entornos de simulacion: en un bucle de agente, el modelo puede alimentar una politica sencilla que decida girar a la izquierda, avanzar, girar a la derecha o buscar el objeto cuando no es visible.
- Benchmark interno de vision para agentes de videojuego: las salas nuevas con otra semilla permiten medir la generalizacion de un clasificador de vision en un entorno controlado y reproducible.
- Docencia y experimentacion en aprendizaje por refuerzo con vision: el modelo ofrece un punto de partida minimo para ensenar como se combinan datos sinteticos, etiquetado por motor y evaluacion en entornos no vistos.
- Pruebas de regresion de infraestructura de inferencia: al ser un modelo pequeno y de carga rapida, es adecuado para comprobar entornos de despliegue (contenedores, GPU/CPU, versiones de PyTorch) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imagenes reservadas de las salas de entrenamiento | 300 / 300 |
| Salas nuevas, grabadas despues con otra semilla | 1345 / 1346 |
| Linea base que siempre predice `not_visible` | 775 / 1346 (58%) |

El propio autor senala que se trata de una tarea de imagen sencilla (una caja roja en salas grises), por lo que las cifras deben interpretarse en ese contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano de MobileNetV3 con entrada 160x120, la huella es muy reducida y cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo es ejecutable en CPU y en GPU de gama baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (por ejemplo, series GTX/RTX de NVIDIA), aunque no se han publicado mediciones concretas.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(weights_only=True)`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AutoTeach · Miniworld (este modelo) | Clasificador de imagen (MobileNetV3) | no disponible | no aplica | 1345/1346 en salas nuevas | Apache-2.0 | Hugging Face |
| MobileNetV3 estandar (ImageNet) | Clasificador de imagen | no disponible en la informacion | no aplica | no comparable (otra tarea) | Apache-2.0 | Ampliamente disponible |
| Otros modelos de BOT-MMORPG-AI | Clasificadores de vision para agentes | no disponible | no aplica | no disponible | Apache-2.0 | Repositorio del proyecto |

No se dispone de datos publicados para establecer una comparativa cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Modelo de proposito muy restringido: solo distingue cuatro clases sobre una caja roja en salas de Miniworld; no generaliza a otros objetos, colores o entornos.
- Mundo de prueba para desarrolladores: el propio autor indica que no esta pensado para jugar, sino para ajustar y probar el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede clasificar erroneamente cuando la caja esta parcialmente ocluida o en angulos intermedios, zonas que se excluyeron del entrenamiento.
- Limitaciones de contexto o idioma: no aplica; la salida son etiquetas fijas en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; Miniworld es de Maxime Chevalier-Boisvert y la Farama Foundation, tambien Apache-2.0, y no se incluyen archivos del juego.
- Caveat para produccion: el modelo no incluye documentacion sobre datos de sesgo, numero de muestras de entrenamiento ni evaluacion en condiciones de iluminacion o texturas distintas a las salas grises.
- El repositorio figura con 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar publicados o son de tamano despreciable; conviene verificar la disponibilidad de los archivos antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-miniworld-box
- Video de demostracion: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-miniworld-box.mp4
- Miniworld (Farama Foundation): https://miniworld.farama.org/
