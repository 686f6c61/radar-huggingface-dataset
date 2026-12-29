# Siro0202/wan-animate-2-p150a

## Resumen

Wan-Animate-2 p150a es un port del modelo Wan-Animate-2 (14B, versión destilada) al acelerador Tenstorrent p150a (Blackhole, 32 GB), publicado por el usuario Siro0202. El modelo original, desarrollado por Wan-AI, resuelve una tarea de animación de personajes: a partir de una imagen de un personaje y un vídeo de referencia con movimiento humano o animado, genera un vídeo donde el personaje de la imagen reproduce los gestos y movimientos del vídeo conductor. Es una tarea de image-to-video con control de movimiento por vídeo.

La relevancia de este port es su enfoque en hardware alternativo a GPU: demuestra que un modelo de difusión de vídeo de 14B parámetros puede ejecutarse íntegramente en una única tarjeta Tenstorrent p150a con 32 GB de memoria, mediante el stack TTNN y kernels SFPI. La salida está restringida a 60 fotogramas (2,5 s a 24 fps) en resolución 528x944 (formato 9:16), con un tiempo de generación de aproximadamente 94 segundos por vídeo a 6 pasos.

El repositorio Hugging Face no contiene pesos: es una release solo de código donde `generate.py` descarga los pesos originales (~50 GB) en la primera ejecución y verifica sus hashes SHA-256. Los idiomas declarados son inglés y coreano, y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión de vídeo; el modelo base Wan-Animate-2 usa arquitectura de difusión, variante destilada) |
| Parámetros totales | 14B (modelo base Wan-Animate-2 destilado) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (generación de vídeo; ventana de 60 fotogramas / 2,5 s a 24 fps) |
| Tipos de cuantización | No disponible (los pesos descargados ocupan ~50 GB, sin detalle de precisión numérica) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (descarga automática de los pesos originales con verificación SHA-256; repo de 0,0 GB, solo código) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura del port más allá de que es una adaptación de Wan-Animate-2 (14B, destilado) al stack Tenstorrent (TTNN, kernels SFPI para Blackhole). El modelo usa un proceso de generación por pasos de difusión: por defecto 6 pasos, donde se calculan 6 de los 10 pasos y se reutiliza el último resultado para los restantes; con 10 pasos completos el resultado no mejora de forma medible según la documentación del autor.

Respecto al entrenamiento, la información proporcionada no detalla datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. Se indica únicamente que el modelo es destilado y que el prompt de ejemplo (en chino) pide describir la apariencia del personaje y del fondo.

## Capacidades

- Animación de personajes image-to-video: una imagen de un personaje adopta los movimientos de un vídeo conductor (persona o personaje animado).
- Generación de vídeo de 60 fotogramas, 2,5 s a 24 fps, resolución fija 528x944 (9:16).
- Escalado automático y relleno con blanco de imágenes de cualquier proporción; las partes transparentes se convierten en blanco.
- Procesamiento de vídeos de entrada: se usan los primeros 2,5 s; los vídeos más cortos se reproducen hacia delante y hacia atrás; las formas distintas de 9:16 reciben barras negras.
- Procesamiento por lotes: varios vídeos en una ejecución con carga única de modelos mediante `--batch` y archivo JSON.
- Modo mock sin tarjeta (`--mock`) y tests (`pytest`) para validar la instalación.
- No se documentan capacidades de tool calling, agentes, razonamiento multiturno, visión general, audio o multilingüismo más allá de la declaración de en/ko y del prompt en chino de los ejemplos.

## Casos de uso

- Prototipado de animación de personajes para estudios pequeños: dado un render o concept art de un personaje y una captura de actuación, se obtiene un clip animado de 2,5 s listo para revisión, sin necesidad de GPU dedicada.
- Pipeline de previsualización en Blender o herramientas de animación: usar vídeos de referencia de bibliotecas abiertas (por ejemplo los ejemplos de Blender Studio) como vídeo conductor para generar animaciones públicas de prueba.
- Investigación en hardware alternativo: evaluar y reproducir cargas de difusión de vídeo sobre Tenstorrent Blackhole p150a, comparando tiempos (2–3,5 min de carga y ~94 s por vídeo) frente a GPU.
- Generación de clips verticales para redes sociales: la resolución fija 528x944 en 9:16 encaja directamente en formatos de móvil, con 60 fotogramas suficientes para clips cortos.
- Creación de contenido para influencers virtuales o avatares: sustituir el personaje de un vídeo real por un personaje ficticio manteniendo los gestos.
- Test de regresión visual en CI: ejecutar el modo mock y la batería pytest para verificar la instalación y el pipeline de datos sin hardware, y ejecutar el modelo real en máquinas equipadas con p150a.
- Demostraciones educativas de difusión de vídeo en entornos con hardware no convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicamente se documentan medidas de rendimiento del port:

| Medida | Valor |
|---|---|
| Tiempo de carga y preparación | 2 a 3,5 minutos |
| Tiempo de generación por vídeo (6 pasos, 528x944) | ~94 s (robot 94,7 s; shepherd 93,3 s; bunny 93,4 s) |
| Pasos de difusión | 6 (por defecto) o 10 |
| Salida | 60 fotogramas, 2,5 s, 24 fps, 528x944 |
| Disco para pesos | 50 GB de descarga, 46 GB en uso |
| RAM medida | 110 GB (mínimo desconocido) |

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent p150a (Blackhole, 32 GB) con driver Tenstorrent operativo (medido con TT-KMD 2.13.0) y sin otro proceso usando la tarjeta.
- Sistema: Linux x86-64 y Python 3.12.
- Memoria del sistema: 110 GB de RAM medidos; mínimo no conocido.
- Disco: 50 GB de descarga de pesos (46 GB retenidos) más espacio para paquetes Python; se recomiendan 55 GB libres.
- Cabe en GPU consumer: no aplica; el port está diseñado para Tenstorrent, no para CUDA. El modelo original de 14B requeriría GPU de datacenter para ejecución cómoda, pero no se proporcionan datos de VRAM.
- Opciones de despliegue: solo el script `generate.py` del repositorio (con `--batch` para lotes y `--mock` sin hardware). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~94 s por vídeo de 60 fotogramas tras una carga inicial de 2–3,5 min; procesamiento secuencial de vídeos en un lote tras codificar todas las entradas.
- Advertencia de hardware: la ruta de apertura directa de la tarjeta por parte de `generate.py` no está probada en hardware; todas las ejecuciones realizadas usaron un device-server con otro programa que ya había abierto la tarjeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan-Animate-2 p150a (este port) | 14B (destilado) | 60 fotogramas, 2,5 s, 24 fps, 528x944 | Tenstorrent p150a (32 GB) | Apache 2.0 | Repo solo de código; pesos descargados del original |
| Wan-Animate-2 14B (Wan-AI) | 14B | No disponible en la información | GPU | No disponible en la información | Hugging Face (Wan-AI/Wan2.2-Animate-2-14B) |
| Otros modelos image-to-video de animación de personajes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre el port y el modelo original ni con otras alternativas.

## Limitaciones y advertencias

- Resolución y duración fijas: solo se acepta 528x944 y se generan 60 fotogramas (2,5 s); cualquier otro tamaño se rechaza.
- El prompt de los ejemplos está en chino con un formato concreto de descripción de personaje y fondo; el prompt genérico por defecto está declarado como no probado.
- La apertura directa de la tarjeta Tenstorrent por parte del script no está verificada en hardware; solo se ha probado la ruta con device-server.
- Requisitos exigentes de RAM (110 GB medidos, mínimo desconocido) y disco (50 GB de descarga).
- El repositorio no contiene pesos (0,0 GB): la primera ejecución requiere conexión y compilación de kernels SFPI, que añade varios minutos.
- El modelo es destilado; con 10 pasos no se observa mejora medible frente a 6 pasos según el autor.
- Riesgo de alucinación y artefactos propio de modelos de difusión de vídeo; no se documentan evaluaciones cualitativas ni cuantitativas.
- Sesgos no documentados: no se proporciona información sobre sesgos demográficos, culturales o de representación.
- Idiomas declarados en/ko; el resto de idiomas no están garantizados.
- Licencia Apache 2.0, sin restricciones comerciales adicionales indicadas, pero los vídeos de ejemplo usan material CC BY de Blender Foundation con obligaciones de atribución.
- No hay soporte documentado de tool calling, agentes ni integración con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Siro0202/wan-animate-2-p150a
- Modelo original Wan-Animate-2 14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B
- README en coreano: README.ko.md (en el repositorio)
- Recursos de ejemplo (Blender Foundation / Wikimedia Commons, CC BY):
  - https://commons.wikimedia.org/wiki/File:Charge-concept_art-robot_01.png
  - https://commons.wikimedia.org/wiki/File:Glass_Half_-_Blender_Open_Movie-full_movie.webm
  - https://commons.wikimedia.org/wiki/File:Spring-concept_art-Spring.png
  - https://commons.wikimedia.org/wiki/File:Sprite_Fright_-_Open_Movie_by_Blender_Studio.webm
  - https://commons.wikimedia.org/wiki/File:Big.Buck.Bunny.-.Bunny.Portrait.png
  - https://commons.wikimedia.org/wiki/File:WING_IT!_-_Blender_Open_Movie-full_movie.webm
- Licencias de los recursos: https://creativecommons.org/licenses/by/4.0/ y https://creativecommons.org/licenses/by/3.0/
