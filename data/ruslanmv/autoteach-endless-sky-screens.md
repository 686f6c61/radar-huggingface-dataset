# ruslanmv/autoteach-endless-sky-screens

## Resumen

`ruslanmv/autoteach-endless-sky-screens` es un clasificador de imágenes basado en PyTorch que identifica qué pantalla está abierta en el videojuego libre Endless Sky: `landed` (en un planeta), `flying` (en el espacio), `map` (mapa galáctico) o `info` (información del piloto). Lo desarrolla el autor ruslanmv dentro del proyecto BOT-MMORPG-AI, concretamente mediante su sistema "Premium AutoTeach".

El modelo se presenta explícitamente como un "developer test world": una pieza de validación del pipeline de entrenamiento automático de bots para videojuegos, no un modelo destinado a producción. Su relevancia es metodológica: demuestra que el sistema puede generar datos etiquetados sin intervención humana (el grabador abre cada pantalla con atajos de teclado y la etiqueta es verdad conocida) y entrenar un clasificador que generaliza a 12 sistemas estelares no vistos con un 96 % de acierto.

El repositorio tiene un tamaño de 0.0 GB, no declara idiomas soportados y su pipeline es `image-classification`. La información disponible sobre arquitectura, número de parámetros y detalles de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes en PyTorch; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (librería `pytorch`; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del clasificador: solo indica que es un modelo de clasificación de imágenes en PyTorch con cuatro clases de salida (`landed`, `flying`, `map`, `info`). No se especifica el backbone, el número de parámetros, la resolución de entrada ni la función de pérdida.

El proceso de entrenamiento sí se describe con cierto detalle: se generó con el sistema Premium AutoTeach de BOT-MMORPG-AI, en el que un grabador abre cada pantalla mediante atajos de teclado, de modo que la etiqueta es verdad conocida sin etiquetado humano. La evaluación se realizó sobre 12 sistemas estelares no vistos durante el entrenamiento. No se indica el número de tokens (no aplica), la composición del dataset, ni si hubo técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación de capturas de pantalla de Endless Sky en cuatro clases: `landed`, `flying`, `map` e `info`.
- Generalización a sistemas estelares no vistos durante el entrenamiento (evaluado en 12 sistemas nuevos).
- Generación automática de datos de entrenamiento etiquetados mediante atajos de teclado (AutoTeach), sin etiquetado humano.
- Integración con el ecosistema BOT-MMORPG-AI (descarga desde ModelHub y prueba sobre capturas propias).
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión general más allá de la clasificación de pantallas del juego.

## Casos de uso

- Validación del pipeline AutoTeach: sirve como "test world" para comprobar que el grabador automático y el entrenamiento sin etiquetado humano funcionan de extremo a extremo antes de aplicarlos a juegos o tareas más complejas.
- Automatización de bots en Endless Sky: el clasificador permite a un bot saber en qué estado de la interfaz se encuentra (por ejemplo, si está en el mapa o en vuelo) para decidir la siguiente acción de teclado.
- Detección de estado en scripts de automatización de pruebas: un script puede consultar la clase predicha para verificar que una secuencia de atajos ha llevado al juego a la pantalla esperada.
- Investigación en aprendizaje por imitación para videojuegos: como ejemplo reproducible de cómo generar etiquetas fiables sin anotación humana en un juego de código abierto.
- Prototipado de clasificadores de interfaz de usuario: el enfoque de clasificar pantallas completas es transferible a otros juegos o aplicaciones con estados visualmente diferenciados.
- Demostración educativa: la model card incluye un vídeo de funcionamiento sobre una grabación no vista, útil como material de referencia para explicar el flujo de AutoTeach.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 12 sistemas estelares no vistos:

| Pantalla | F1 |
|---|---|
| Map | 1.00 |
| Info | 1.00 |
| Flying | 0.96 |
| Landed | 0.86 |
| Global | 104 / 108 correctas (96 %), macro-F1 0.95; azar 0.15 |

El autor señala que los únicos errores fueron 4 imágenes de vuelo clasificadas como `landed`, y advierte de que las pantallas son visualmente muy distintas entre sí, por lo que la tarea es más sencilla que reconocer objetos dentro del juego. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0.0 GB y no se especifica el backbone; por el tipo de tarea, un clasificador de imágenes suele caber en GPU consumer, pero no hay dato confirmado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible explícitamente; el uso de PyTorch sugiere que puede ejecutarse en GPU consumer, pero no se documenta.
- Opciones de despliegue: inferencia con PyTorch; el flujo previsto es la integración en BOT-MMORPG-AI (ModelHub → Download models → Test worlds → Try it). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un clasificador específico de un videojuego concreto, sin benchmarks frente a alternativas. No disponible.

## Limitaciones y advertencias

- El autor lo declara explícitamente como "developer test world": no es un modelo recomendado para uso en producción.
- La tarea es relativamente fácil (pantallas visualmente muy distintas), por lo que el 96 % de acierto no implica capacidad para reconocer elementos dentro del juego.
- Los errores observados se concentran en confundir `flying` con `landed` (4 casos), lo que sugiere fragilidad en transiciones o capturas ambiguas.
- No hay información sobre sesgos, robustez a resoluciones o configuraciones distintas, ni sobre el dataset de entrenamiento.
- Licencia GPL-3.0: impone obligaciones de copyleft; cualquier uso o redistribución debe respetar las condiciones de la GPL, lo que puede ser restrictivo para integración en productos propietarios.
- No se declaran idiomas soportados ni se documenta el formato de pesos, lo que dificulta la reproducibilidad y el despliegue fuera del ecosistema BOT-MMORPG-AI.
- El juego Endless Sky no se incluye en el repositorio y debe obtenerse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-endless-sky-screens
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Endless Sky (juego): https://endless-sky.github.io/
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-endless-sky-screens.mp4
