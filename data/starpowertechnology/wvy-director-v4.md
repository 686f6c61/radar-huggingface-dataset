# StarpowerTechnology/WVY-Director-v4

## Resumen

WVY-Director-v4 es un modelo de generacion de video texto-a-video e imagen-a-video publicado por StarpowerTechnology el 27 de diciembre de 2026. Su peculiaridad principal es que sus 78,6 millones de parametros no se han entrenado con descenso de gradiente: el autor afirma que todos los pesos se calculan de forma determinista a partir de formas 3D descritas por reglas (`build.sh` reconstruye los pesos desde cero). El pipeline combina un lector de lenguaje basado en la jerarquia de WordNet, un motor de escena 3D (`stage.py`), un renderizador en C++ (`camera.cpp`), un paso de difusion de 14 iteraciones con formula cerrada por regla de Bayes y una capa de puntuacion musical y efectos de sonido.

El modelo cubre un vocabulario cerrado de 303 objetos, 72 lugares, 70 personajes, mas de 60 acciones y 52.555 palabras, con control de camara (orbita 360, dolly zoom, drone, handheld, focales de 10 mm a 300 mm) y estilos visuales (noir, VHS, glitch, rotoscopia, vision nocturna, camara de seguridad). Es relevante como experimento reproducible de generacion de video sin entrenamiento y como herramienta creativa de bajo coste: el repositorio ocupa 0,2 GB y se ejecuta en CPU con Python, ffmpeg y un compilador de C++.

No dispone de datos de licencia declarados, no se han publicado benchmarks y las descargas e interacciones en el Hub eran cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida procedural: escena 3D renderizada en C++ + difusion de 14 pasos con formula cerrada; pesos calculados, no entrenados |
| Parametros totales | 78.881.969 segun metadatos del Hub (78.637.275 pesos declarados en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada por prompt en lenguaje natural; el vocabulario cubre 52.555 palabras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; tamano de repo 0,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido convencional. Segun la model card, el proceso se divide en cinco etapas: lectura del prompt con `reader.py` y `writer.py` usando reglas escritas y la jerarquia de sinonimos de WordNet 3.0; construccion de la escena con `stage.py`, que coloca personajes y objetos, define movimientos y orienta la camara; filmacion con `camera.cpp`, que convierte las formas geometricas almacenadas en los pesos en fotogramas; difusion con 14 pasos partiendo de ruido puro, donde la tinta final de cada pieza se estima con una formula exacta derivada de la regla de Bayes al conocer todo excepto el tono; y puntuacion con `score.py`, que genera musica a partir del estado de animo y sincroniza efectos de sonido con el fotograma correspondiente.

Los pesos se regeneran ejecutando `bash build.sh` (requiere `scikit-image` y `scipy`). La model card advierte explicitamente de que la mayor parte de la imagen procede de la escena 3D y que el paso de difusion tiene un papel pequeno: decidir el color final de cada pieza. No hay RLHF, DPO ni ajuste por preferencias; el comportamiento linguistico depende de reglas y del arbol de WordNet.

## Capacidades

- Generacion de video a partir de texto (text-to-video) e imagen (image-to-video), incluyendo prompts genericos como "love story" que el sistema expande a una secuencia de planos.
- Control de vocabulario cerrado: 303 objetos, 72 lugares (con iluminacion y clima variables), 70 personajes con ropa, pelo y sombreros en cualquier color, y mas de 60 acciones (besar, luchar, pedir matrimonio, conducir, rapear, llorar, volar, esgrima, etc.).
- Control de camara: orbita de 360 grados, grúa, dolly zoom, crash zoom, drone, handheld, whip pan, rack focus, focales de 10 mm a 300 mm, ojo de pez, macro, contrapicado y angulo holandes.
- Estilos visuales: blanco y negro, noir, VHS, glitch, apagado de television, rotoscopia, comic, vision nocturna, psicodelico y camara de seguridad.
- Conversion de imagenes a geometria 3D aproximada (objetos redondeados, reverso de cartas, lomo y paginas de libros, profundidad en casas) y filmacion desde cualquier angulo.
- Sincronizacion de musica y efectos de sonido con la accion en pantalla; las lineas entre comillas se muestran como subtitulos.
- No hay soporte de tool calling, function calling ni razonamiento multi-paso agentico documentado.
- Capacidades multilingues limitadas al ingles; el lector sigue reglas fijas y puede perder detalles en frases largas o retorcidas.
- Capacidad especial: pesos reconstruibles de forma determinista sin GPU ni entrenamiento.

## Casos de uso

- Prototipado rapido de storyboards: a partir de un prompt de una linea se generan secuencias de varios planos que permiten validar encuadres, angulos de camara y ritmo antes de producir con un pipeline generativo de mayor coste.
- Previsualizacion de planos para cine o videoclip: el control explicito de focales (10 mm a 300 mm), dolly zoom, grúa y orbita de 360 grados permite comunicar al equipo tecnico la intencion de camara escena por escena.
- Creacion de contenido artistico de estilo low-poly: la estetica deliberadamente low-poly y los modos VHS, noir, rotoscopia o vision nocturna encajan en piezas de animacion independiente, fondos para visuales de concierto o videojuegos indie.
- Educacion y demostraciones sobre generacion de video sin entrenamiento: el codigo de lectura, escena, filmacion y difusion es inspeccionable y reproducible con `bash build.sh`, lo que lo convierte en material docente para explicar inferencia bayesiana y renderizado procedural.
- Generacion de video imagen-a-video para productos o maquetas: transformar la foto de un objeto en una geometria cerrada y filmarla desde cualquier lado sirve para presentaciones de producto en baja fidelidad.
- Produccion sin GPU: al ocupar 0,2 GB y depender solo de Python, ffmpeg y g++, se puede ejecutar en portatiles, servidores de CPU o entornos de integracion continua para generar clips de forma automatizada.
- Musica y atmosfera para clips: la sincronizacion automatica de la banda sonora con el estado de animo de la escena y de los efectos con el fotograma reduce el trabajo de sonorizacion en piezas cortas.
- Subtitulado rapido de dialogos: las lineas en comillas se renderizan como subtitulos sin necesidad de un modulo de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en la practica; el repositorio pesa 0,2 GB y la ejecucion es en CPU con Python, ffmpeg y g++.
- GPU: no se documenta ninguna GPU recomendada ni requisito de aceleracion; el renderizado de la escena es con `camera.cpp` y los pesos se cargan en memoria del sistema.
- Cabe en cualquier equipo con una cantidad moderada de RAM y unos 0,2 GB de disco libre, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ejecucion local con `python make.py "<prompt>" film.mp4` (y una variante con imagen de entrada); demo en navegador en el Space `StarpowerTechnology/WVY-Director-v2`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican tiempos por clip ni numero de fotogramas por segundo.
- Dependencias de software: Python, ffmpeg, g++ y los paquetes `numpy`, `pillow`, `opencv-python-headless`, `safetensors` y `matplotlib` (mas `scikit-image` y `scipy` para reconstruir los pesos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-Director-v4 | 78,88 M | no disponible | no publicado | no disponible | safetensors en Hugging Face, 0 descargas |
| WVY-Director-v3 | no disponible | no disponible | no publicado | no disponible | Hugging Face |
| Modelos texto-a-video como Sora, Runway Gen-3 o Veo | no disponible | no disponible | no disponible en esta ficha | propietaria | servicios en la nube |
| Modelos open source de difusion de video (Wan, HunyuanVideo, LTX-Video) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face y repositorios propios |

La comparativa cuantitativa no esta disponible: el autor no publica resultados frente a otros sistemas texto-a-video y las diferencias de enfoque (pesos calculados con escena 3D frente a modelos de difusion entrenados con miles de millones de parametros) hacen que la comparacion directa no sea homogenea.

## Limitaciones y advertencias

- Riesgo de sustitucion silenciosa: "anything" significa "lo mas parecido que tiene". Si se pide un gofre se obtiene un pastel y el sistema avisa; solo una imagen de entrada garantiza el objeto exacto.
- El lector sigue reglas fijas: frases largas o con construcciones enrevesadas pueden perder detalles del prompt; la model card recomienda corregir cada plano en lenguaje llano.
- Imagen-a-video con una sola vista: el reverso se genera como espejo del frontal, por lo que la geometria trasera es una suposicion.
- Las personas que aparecen en imagenes se convierten en estatuas: se pueden colocar y filmar, pero no se mueven.
- No hay voces; los dialogos entre comillas se muestran como subtitulos.
- La estetica es low-poly de forma deliberada; no es adecuado si se requiere fotorrealismo.
- La mayor parte de la imagen procede del renderizado 3D; el paso de difusion solo decide el color final, por lo que la capacidad de generalizacion fuera del vocabulario cerrado es muy limitada.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Ademas, el lector usa WordNet 3.0 (© 2006 Princeton University) bajo su licencia, que conviene revisar antes de redistribuir.
- Idioma limitado a ingles.
- Modelo sin benchmarks publicados y sin traccion en el Hub (0 descargas, 0 likes) en la fecha de consulta; no hay evidencia externa de calidad en produccion.
- Dependencia de un compilador de C++ (g++) y de ffmpeg en el entorno de ejecucion, lo que complica el despliegue en contenedores o plataformas gestionadas sin compilador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Director-v4
- Space de demostracion: https://huggingface.co/spaces/StarpowerTechnology/WVY-Director-v2
- Version anterior v3: https://huggingface.co/StarpowerTechnology/WVY-Director-v3
- Version anterior v2: https://huggingface.co/StarpowerTechnology/WVY-Director-v2
- Version anterior v1: https://huggingface.co/StarpowerTechnology/WVY-Director-v1
- Video de ejemplo "SUPER WVY": https://huggingface.co/StarpowerTechnology/WVY-Director-v4/resolve/main/super-wvy.mp4
- Video de ejemplo "love story": https://huggingface.co/StarpowerTechnology/WVY-Director-v4/resolve/main/love-story.mp4
- Frames de ejemplo: https://huggingface.co/StarpowerTechnology/WVY-Director-v4/resolve/main/frames.jpg
- WordNet 3.0: https://wordnet.princeton.edu/
- ffmpeg: https://ffmpeg.org/download.html
