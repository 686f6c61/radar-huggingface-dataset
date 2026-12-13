# ruslanmv/autoteach-luanti-look

## Resumen

`autoteach-luanti-luanti-look` es un clasificador de imágenes desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, un framework de investigación para crear bots que juegan a videojuegos. El modelo resuelve una tarea muy concreta: dada una captura de pantalla del juego de bloques libre Luanti (antes Minetest, con el mod de biomas Ethereal), identificar qué hay justo en el centro de la mira del jugador entre siete categorías posibles: cielo, suelo, árbol, hojas, piedra, agua o arena.

Se trata de un modelo experimental de pequeño tamaño, publicado como mundo de pruebas para desarrolladores, cuyo objetivo es validar el pipeline de etiquetado automático denominado Premium AutoTeach. En lugar de anotar manualmente miles de capturas, el sistema extrae la etiqueta directamente del propio juego (el bloque bajo la mira), lo que elimina la intervención humana en el etiquetado.

El modelo no está pensado para uso en producción ni como referencia de rendimiento: el propio autor lo describe como versión 1 congelada tras dos reentrenamientos fallidos. Su relevancia es metodológica, como ejemplo de entrenamiento auto-supervisado aplicado a agentes de juego, más que como modelo de visión de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes basado en PyTorch; la model card no detalla la red) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa texto; las etiquetas de clase están en inglés) |
| Licencia | LGPL-2.1 |
| Formato de pesos | no disponible (librería PyTorch; tamaño del repo 0.0 GB, pesos no verificables) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura concreta de la red neuronal. Se sabe que el modelo se implementa en PyTorch bajo la tarea `image-classification` y que produce una de siete clases discretas a partir de una captura de pantalla completa del juego. No se detalla el backbone, el tamaño de entrada, la resolución de las imágenes ni el número de parámetros.

El aspecto técnico más relevante es el método de entrenamiento: Premium AutoTeach, integrado en el repositorio BOT-MMORPG-AI. El proceso consiste en capturar pantallas del juego mientras un agente interactúa con el mundo y registrar simultáneamente el bloque que el motor del juego reporta bajo la mira del jugador. Esa etiqueta del propio entorno se usa como supervisión, sin anotación humana. El conjunto de entrenamiento se compone de tres mundos generados y el modelo se evalúa sobre tres mundos nuevos no vistos. No se indica el número de muestras, la composición del dataset ni si se aplicaron técnicas de aumento de datos o regularización.

## Capacidades

- Clasificación de imágenes de capturas de pantalla de Luanti en siete categorías: `sky`, `ground`, `tree`, `leaves`, `stone`, `water`, `sand`.
- Reconocimiento del elemento situado en el centro de la pantalla (bajo la mira), no de la escena completa.
- Funciona sobre mundos generados con Minetest Game y el mod de biomas Ethereal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente por sí mismo; está diseñado como componente perceptivo dentro de un pipeline mayor (BOT-MMORPG-AI).
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.
- No dispone de etiquetas think ni de ningún mecanismo de cadena de pensamiento.

## Casos de uso

- Investigación en agentes de juego: sirve como módulo de percepción para un bot que necesita saber sobre qué tipo de bloque está situado antes de decidir una acción (minar, nadar, construir). Es adecuado porque la etiqueta se obtiene automáticamente del entorno y el modelo aprende la correspondencia visual.
- Validación de pipelines de etiquetado automático: permite comprobar de extremo a extremo el flujo de Premium AutoTeach de BOT-MMORPG-AI, desde la captura hasta el entrenamiento y la evaluación en mundos nuevos.
- Prototipado de clasificadores específicos de dominio: su enfoque (capturas de pantalla más etiquetas del motor) se puede replicar para otros juegos de bloques o entornos 3D discretos donde el estado sea consultable programáticamente.
- Docencia y demostración de aprendizaje auto-supervisado: ejemplo realista de cómo sustituir la anotación manual por señales del propio sistema, con métricas honestas publicadas por el autor.
- Evaluación de robustez entre mundos: el modelo se ha probado en tres mundos no vistos, lo que lo convierte en un banco de pruebas para estudiar la generalización de clasificadores visuales en entornos procedurales.
- Detección de agua y cielo en tiempo real: con F1 de 0.89 y 0.79 respectivamente, es utilizable como señal fiable para navegación básica o para evitar caídas, aunque no para decisiones que dependan de árboles o arena.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tres mundos nuevos no vistos durante el entrenamiento:

| Clase observada | F1 |
|---|---|
| Water | 0.89 |
| Sky | 0.79 |
| Ground | 0.49 |
| Stone | 0.47 |
| Leaves | 0.35 |
| Tree | 0.12 |
| Sand | 0.06 |
| Global | 376/713 aciertos (53 %), macro-F1 0.45 |
| Línea base aleatoria | 0.06 |

El autor señala que cielo y agua son fiables, mientras que árboles y arena se fallan habitualmente por su baja frecuencia en los mundos de entrenamiento. Dos reentrenamientos con más mundos no superaron esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un clasificador de imágenes de tamaño no especificado y con un repositorio de 0.0 GB, es probable que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponibles. Por la naturaleza de la tarea, una GPU modesta sería suficiente, pero no se puede afirmar sin conocer la arquitectura.
- Compatibilidad con GPU consumer: no confirmada; presumiblemente sí, dado el tamaño aparente del artefacto.
- Opciones de despliegue: integración a través de BOT-MMORPG-AI (ModelHub → Download models → Test worlds → Try it). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un clasificador de dominio muy específico (siete clases sobre capturas de Luanti) sin equivalentes públicos identificados en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-luanti-look | no disponible | no aplica | macro-F1 0.45 en 3 mundos nuevos | LGPL-2.1 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado explícitamente por el autor como mundo de pruebas para desarrolladores; no recomendado para uso general.
- Rendimiento bajo en clases minoritarias: F1 de 0.12 en árboles y 0.06 en arena, prácticamente equivalente a azar en esta última.
- Fuerte dependencia del dominio: entrenado solo con Minetest Game y el mod Ethereal; probable degradación con otros mods, texturas o ajustes gráficos.
- Sin información sobre sesgos, pero al ser un clasificador visual de un entorno sintético, los sesgos estarían ligados a la distribución de los mundos de entrenamiento (por ejemplo, sobrerrepresentación de cielo y agua).
- Riesgo de clasificación errónea en escenas ambiguas (hojas frente a árbol, suelo frente a piedra), como reflejan las métricas.
- Licencia LGPL-2.1: permite uso comercial con condiciones de copyleft sobre la biblioteca; conviene revisar las obligaciones de distribución del código modificado.
- Sin datos sobre idiomas, ya que el modelo no procesa texto; las etiquetas de salida están en inglés.
- El repositorio aparece con tamaño de 0.0 GB y sin descargas ni likes, lo que sugiere que los pesos podrían no estar disponibles o no ser verificables desde la información consultada.
- No se documentan requisitos de hardware ni procedimientos de despliegue fuera de la aplicación BOT-MMORPG-AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-luanti-look
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de Luanti: https://www.luanti.org/
