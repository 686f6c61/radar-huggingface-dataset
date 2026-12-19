# ruslanmv/autoteach-supertux-world

## Resumen

`ruslanmv/autoteach-supertux-world` es un clasificador de imágenes experimental entrenado para identificar a qué mundo pertenece un nivel del videojuego libre SuperTux a partir de una captura de pantalla. Las clases objetivo son `ice` (Icy Island), `forest` (Rooted Forest) y `night` (niveles de Halloween). Lo desarrolla ruslanmv como parte de su proyecto BOT-MMORPG-AI, mediante un pipeline denominado Premium AutoTeach que genera las etiquetas automáticamente a partir de los propios archivos de nivel del juego, sin anotación humana.

El modelo se publica explícitamente como "developer test world": su finalidad es validar el funcionamiento del pipeline BOT-MMORPG-AI, no servir como modelo de producción. El repositorio ocupa 0.0 GB y no incluye información sobre arquitectura, número de parámetros ni longitud de contexto, ya que se trata de un clasificador de imágenes y no de un modelo generativo de lenguaje.

Su relevancia es acotada: sirve como caso de estudio de etiquetado automático (AutoTeach) en un dominio de videojuego con muy pocos datos por clase, y muestra un resultado desigual que el propio autor documenta con transparencia (perfecto en `ice` y `forest`, muy deficiente en `night`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes basado en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (librería declarada: pytorch; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura concreta del clasificador (backbone, número de capas, resolución de entrada, función de pérdida). La model card únicamente indica que se trata de un modelo de `image-classification` implementado con PyTorch y entrenado mediante el pipeline Premium AutoTeach de BOT-MMORPG-AI.

El aspecto técnico destacable es el método de etiquetado: las respuestas se extraen directamente de los archivos de nivel de SuperTux, de modo que no hubo anotación manual. El conjunto de evaluación consta de 13 niveles no vistos durante el entrenamiento. El autor señala que SuperTux solo contiene 6 niveles de Halloween, de los cuales únicamente 3 se usaron para entrenar, lo que explica el bajo rendimiento en la clase `night`. No se documenta el número total de ejemplos de entrenamiento ni si se aplicó aumento de datos, regularización o ajuste de hiperparámetros.

## Capacidades

- Clasificación de capturas de pantalla de SuperTux en tres clases: `ice`, `forest` y `night`.
- Reconocimiento perfecto en niveles no vistos de `ice` (92/92) y `forest` (38/38).
- Capacidad muy limitada en `night`: 12/101 aciertos en niveles no vistos, con confusión mayoritaria hacia `forest`.
- Integración con la aplicación BOT-MMORPG-AI (menú ModelHub → Download models → Test worlds → Try it).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión general más allá de la clasificación de escenas de este juego.

## Casos de uso

- Validación del pipeline AutoTeach: se emplea para comprobar de extremo a extremo que la generación automática de etiquetas desde archivos de nivel produce un clasificador funcional en un dominio controlado.
- Prueba de integración en BOT-MMORPG-AI: permite verificar que la descarga de modelos desde ModelHub y la inferencia sobre capturas del usuario funcionan correctamente antes de entrenar modelos más ambiciosos.
- Detección de mundo para agentes de bot en SuperTux: un bot podría usar la clase predicha para seleccionar la política de navegación o la configuración de controles adecuada al entorno (hielo, bosque o Halloween), aunque solo sería fiable en `ice` y `forest`.
- Investigación sobre clasificación con pocos datos por clase: el caso `night` (3 niveles de entrenamiento) sirve como ejemplo documentado de degradación del rendimiento cuando una clase está infrarepresentada.
- Benchmark interno de etiquetado automático: los resultados (142/231, macro-F1 0.56 frente a 0.20 por azar) permiten comparar futuras versiones del pipeline AutoTeach sobre el mismo conjunto de evaluación.
- Docencia y demostración: el modelo y el vídeo de ejemplo ilustran cómo construir un clasificador de escenas de videojuego sin anotación manual, con métricas honestas por clase.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 13 niveles no vistos:

| Clase | Aciertos |
|---|---|
| Ice | 92 / 92 |
| Forest | 38 / 38 |
| Night (Halloween) | 12 / 101 (mayoritariamente clasificado como forest) |
| Total | 142 / 231 (macro-F1 0.56; azar 0.20) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se detalla el número de parámetros, aunque por la naturaleza del modelo (clasificador de imágenes de un videojuego 2D) es previsible que quepa en cualquier GPU consumer.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: no confirmada explícitamente, pero no se documenta ningún requisito de GPU de datacenter.
- Opciones de despliegue: la vía documentada es la aplicación BOT-MMORPG-AI (ModelHub → Download models → Test worlds → Try it). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (clasificadores de escenas de SuperTux o de videojuegos similares) en la información disponible.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "developer test world" y advierte de que no es un modelo recomendado para uso general.
- Rendimiento muy bajo en la clase `night`: 12/101 en niveles no vistos, con confusión sistemática hacia `forest`, debido a que solo 3 de los 6 niveles de Halloween disponibles se usaron para entrenar.
- Evaluación reducida: solo 13 niveles no vistos, lo que limita la fiabilidad estadística de las métricas, especialmente en `night`.
- Riesgo de sobreajuste a las texturas y paletas de los niveles concretos de SuperTux; no hay evidencia de generalización a otros juegos, resoluciones o mods.
- No se documentan sesgos, pero al ser un clasificador de imágenes de un juego concreto no es aplicable fuera de ese dominio.
- Licencia GPL-3.0: es una licencia copyleft que impone obligaciones de distribución del código fuente derivado; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- No hay información sobre arquitectura, parámetros ni requisitos de hardware, lo que dificulta planificar su despliegue en producción.
- El juego SuperTux no se incluye en el repositorio y debe obtenerse de su sitio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-supertux-world
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-supertux-world.mp4
- Sitio oficial de SuperTux: https://www.supertux.org/
