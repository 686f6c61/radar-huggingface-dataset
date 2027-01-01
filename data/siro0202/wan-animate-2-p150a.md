# Siro0202/wan-animate-2-p150a

## Resumen

Wan-Animate-2 p150a es un port del modelo Wan-Animate-2 (14B, versión destilada) al acelerador Tenstorrent p150a (arquitectura Blackhole, 32 GB), publicado por el usuario Siro0202. El modelo original, desarrollado por Wan-AI, resuelve la tarea de animación de personajes a partir de una sola imagen: dada una fotografía de un personaje y un vídeo de una persona o personaje en movimiento, genera un vídeo en el que el personaje de la imagen reproduce los mismos movimientos.

La relevancia de esta publicación reside en que demuestra la ejecución de un modelo de generación de vídeo de 14B parámetros sobre hardware no-GPU (Tenstorrent Blackhole), mediante el stack TTNN y kernels compilados con SFPI. El repositorio es una liberación únicamente de código: no contiene pesos, sino un script `generate.py` que descarga los pesos originales (50 GB) en la primera ejecución y verifica sus hashes SHA-256.

El resultado está restringido a una salida concreta: 60 fotogramas, 2,5 segundos a 24 fps y resolución 528x944 (formato 9:16), con un tiempo de generación de aproximadamente 94 segundos por vídeo con 6 pasos de difusión, tras 2-3,5 minutos de carga y preparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para image-to-video (no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | 14B (versión destilada del modelo base Wan-Animate-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; generación de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko (etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales descargados por el script (formato no especificado); el repositorio no incluye pesos |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un port de Wan-Animate-2 (14B, destilada), un modelo image-to-video orientado a animación de personajes. No se detallan en la documentación proporcionada detalles sobre la arquitectura interna (tipo de backbone, mecanismo de atención, codificador de imagen) ni sobre el proceso de entrenamiento, la composición del dataset o el uso de técnicas como RLHF o DPO.

El aspecto técnico destacable es la adaptación al hardware Tenstorrent Blackhole p150a (32 GB) mediante TTNN y la compilación de kernels con el compilador SFPI de Tenstorrent. El modelo emplea un esquema de destilación que permite generar vídeo con solo 6 pasos de difusión (frente a los 10 completos), reutilizando el último resultado en los pasos omitidos; según el autor, los 10 pasos no ofrecen mejoras medibles. No se documenta ninguna otra innovación técnica en la información disponible.

## Capacidades

- Animación de personajes a partir de una imagen: transfiere el movimiento de un vídeo guía a un personaje estático.
- Generación de vídeo con salida fija de 60 fotogramas, 2,5 segundos a 24 fps y resolución 528x944 (9:16); otras resoluciones son rechazadas por el script.
- Procesamiento por lotes: un archivo JSON permite procesar varios vídeos en una sola ejecución, cargando el modelo una única vez.
- Ajuste automático de imágenes de entrada: se escalan y rellenan con blanco para encajar en el formato de salida, sin recorte; las zonas transparentes se convierten en blanco.
- Acepta un prompt descriptivo del personaje y del fondo (en los ejemplos se emplea formato en chino).
- Modo de prueba sin hardware (`--mock`) y batería de tests (`pytest`) para validar la instalación.
- Soporte multilingüe limitado a inglés y coreano según las etiquetas del repositorio; las instrucciones de la tarjeta están en inglés y coreano.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión más allá de la imagen de entrada.

## Casos de uso

- Animación de avatares para vídeo vertical: el formato fijo 9:16 a 528x944 y la duración de 2,5 segundos lo hacen adecuado para piezas cortas de redes sociales o contenidos para plataformas de vídeo vertical, generadas a partir de una foto del personaje y un clip de movimiento.
- Pruebas de concepto de generación de vídeo fuera de GPU: permite a investigadores evaluar modelos de difusión de vídeo de 14B sobre aceleradores Tenstorrent sin depender de GPUs NVIDIA.
- Prototipado de personajes para animación: una ilustración o concept art puede cobrar movimiento usando un vídeo de referencia, útil para validar diseños de personajes antes de la producción.
- Procesamiento por lotes de animaciones: mediante el archivo JSON de lote, se pueden generar varios clips en una sesión, reutilizando el modelo cargado y reduciendo el coste de carga (2-3,5 minutos) entre vídeos.
- Investigación en portabilidad de modelos de difusión: el repositorio sirve como referencia de integración de un modelo de image-to-video con TTNN y kernels SFPI sobre Blackhole.
- Demostraciones educativas de animación de personajes: con ejemplos basados en material CC BY (Blender Foundation), puede ilustrarse el flujo imagen + vídeo guía -> vídeo animado en talleres o documentación técnica.
- Validación de instalaciones de hardware Tenstorrent: el modo `--mock` y los tests permiten comprobar el entorno antes de ejecutar inferencias reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son de inferencia en hardware Tenstorrent p150a: entre 2 y 3,5 minutos de carga y preparación y aproximadamente 94 segundos por vídeo con 6 pasos a 528x944 (robot: 94,7 s; shepherd: 93,3 s; bunny: 93,4 s, medidos en ejecución por lotes). Con 10 pasos la generación es más lenta y, según el autor, no mejora de forma medible.

## Requisitos de hardware

- Acelerador: una Tenstorrent p150a (Blackhole) con 32 GB de memoria, con driver funcional (medido con TT-KMD 2.13.0) y sin ningún otro programa usando la tarjeta.
- Sistema: Linux x86-64, Python 3.12.
- RAM: las ejecuciones se midieron con 110 GB de RAM; el mínimo no se conoce.
- Disco: 55 GB libres para pesos (46 GB quedan en uso tras la descarga y limpieza), más espacio para paquetes de Python.
- VRAM estimada para inferencia: no disponible (no es GPU); los pesos descargados ocupan 50 GB en disco, 46 GB en uso.
- GPU recomendadas: no aplica; no se documenta soporte GPU en esta publicación.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: script `generate.py` ejecutado directamente sobre el p150a con TTNN; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: carga inicial y compilación de kernels en la primera ejecución (unos minutos adicionales); ~94 s por vídeo a 6 pasos.
- Procesamiento por lotes con carga única del modelo para varios vídeos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / duracion de salida | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan-Animate-2 p150a (este port) | 14B (destilado) | 528x944, 60 frames, 2,5 s a 24 fps | Tenstorrent p150a (Blackhole, 32 GB) | Apache 2.0 | Repo público en Hugging Face; solo código, pesos descargados por script |
| Wan-Animate-2 original (Wan2.2-Animate-2-14B) | 14B | no disponible en la información | GPU (no detallado) | no disponible en la información | Hugging Face (enlace en la model card) |
| Otras alternativas de image-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada más allá del modelo original del que este port deriva.

## Limitaciones y advertencias

- Apertura directa de la tarjeta no probada: todas las ejecuciones realizadas usaron una ruta de servidor de dispositivo en la que otro programa ya había abierto la tarjeta; `generate.py` la abre directamente con los mismos ajustes, pero esa ruta no está demostrada en hardware.
- Riesgo de bloqueo del dispositivo: abrir la tarjeta poco después de que otro proceso la haya cerrado puede dejarla colgada; solo un reinicio (`tt-smi -r 0`) la recupera. Se recomienda partir de una máquina recién arrancada y detenerse al primer error.
- Restricciones de salida: solo se acepta 528x944 (9:16); otras resoluciones son rechazadas. Los vídeos de entrada usan los primeros 2,5 segundos (los más cortos se reproducen en bucle); los formatos distintos de 9:16 reciben barras negras.
- Prompt obligatorio en los ejemplos con formato en chino: la tarjeta indica que el original espera chino en el formato mostrado; solo `--mock` funciona sin prompt.
- No se sobrescriben archivos existentes de salida.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse las licencias de los pesos originales descargados de Wan-AI (no detalladas aquí) y de los materiales de ejemplo (CC BY 3.0/4.0 de Blender Foundation).
- Idiomas soportados limitados a en y ko en las etiquetas del repositorio.
- No se conoce la RAM mínima (medido con 110 GB).
- Sesgos y riesgo de alucinación: no se documentan análisis específicos en la información disponible; al tratarse de un modelo generativo de vídeo, cabe esperar artefactos visuales propios de la difusión, aunque no se cuantifican aquí.
- Repositorio sin descargas ni likes en el momento de la consulta, con fecha de actualización reciente; madurez de producción no demostrada.

## Enlaces

- [Hugging Face: Siro0202/wan-animate-2-p150a](https://huggingface.co/Siro0202/wan-animate-2-p150a)
- [Modelo original Wan-AI/Wan2.2-Animate-2-14B](https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B)
- [Ejemplo de imagen: Charge concept art robot (Blender Foundation, CC BY 4.0)](https://commons.wikimedia.org/wiki/File:Charge-concept_art-robot_01.png)
- [Vídeo guía: Glass Half (Blender Foundation, CC BY 4.0)](https://commons.wikimedia.org/wiki/File:Glass_Half_-_Blender_Open_Movie-full_movie.webm)
- [Ejemplo de imagen: Spring concept art (Blender Foundation, CC BY 4.0)](https://commons.wikimedia.org/wiki/File:Spring-concept_art-Spring.png)
- [Vídeo guía: Sprite Fright (Blender Studio, CC BY 4.0)](https://commons.wikimedia.org/wiki/File:Sprite_Fright_-_Open_Movie_by_Blender_Studio.webm)
- [Ejemplo de imagen: Big Buck Bunny portrait (Blender Foundation, CC BY 3.0)](https://commons.wikimedia.org/wiki/File:Big.Buck.Bunny.-.Bunny.Portrait.png)
- [Vídeo guía: Wing It! (Blender Studio, CC BY 4.0)](https://commons.wikimedia.org/wiki/File:WING_IT!_-_Blender_Open_Movie-full_movie.webm)
