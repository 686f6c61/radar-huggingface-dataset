# ruslanmv/autoteach-crafter-play

## Resumen

`ruslanmv/autoteach-crafter-play` es un agente jugador para el entorno Crafter, una colección de tareas de investigación en aprendizaje por refuerzo con observaciones visuales pixeladas. El objetivo concreto del agente es el de la primera tarea: localizar árboles, recoger madera y fabricar un pico de madera. Lo publica el autor ruslanmv bajo licencia MIT y no es un modelo de lenguaje, sino un controlador híbrido compuesto por un clasificador de terrenos entrenado y un planificador fijo.

La pieza aprendida es muy pequena: un clasificador que distingue tres clases de terreno a partir de observaciones RGB de 64 × 64 píxeles y que consulta el contador de madera del inventario como entrada adicional. El planificador que decide las acciones está codificado de forma prototípica y no aprende nada. La publicación incluye un reproductor Python independiente (`player.zip`) que instala Crafter localmente y ejecuta la política sin conexión en CPU.

El resultado medido es 40/40 en 40 mundos reservados, frente a 22/40 de un recogedor ciego y 0/40 de acciones aleatorias, con una mediana de 16 acciones para completar el pico. Es relevante ahora como ejemplo reproducible de evaluación de agentes en un entorno de juego household y como plantilla de publicación de artefactos con trazabilidad de evaluación, checksums y registros de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador híbrido: clasificador de terrenos (3 clases) sobre observaciones RGB 64×64 + planificador fijo basado en reglas y contador de madera del inventario |
| Parametros totales | 63 coeficientes aprendidos (sin datos de conteo de parámetros equivalente a un modelo neuronal estándar) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el modelo se distribuye como archivo `model.pth` en JSON plano |
| Idiomas soportados | no disponibles (n/a; no procesa lenguaje natural) |
| Licencia | MIT (pesos del modelo); la fuente del reproductor incluye su propia licencia (BOT-MMORPG-AI, Apache-2.0) y Crafter se instala bajo sus propios términos |
| Formato de pesos | `model.pth` declarado en `student_manifest.json` como JSON plano |
| Entorno de juego | Crafter 1.8.3 |
| Acciones permitidas por episodio | 300 |
| Pipeeline | other |
| Tamano del repo | 0.0 GB (registrado en Hugging Face) |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| fecha de creacion | 2026-12-31T08:53:11.000Z |
| fecha de actualizacion | 2026-12-31T08:56:24.000Z |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje. Es un controlador híbrido en dos etapas: un clasificador entrenado que asigna tres clases de terreno a partir de observaciones RGB de 64 × 64 píxeles, complementado con el número de madera presente en el inventario, y un planificador fijo que localiza árboles y ejecuta la receta de fabricación del pico de madera. El mapa del simulador solo se utilizó para generar las etiquetas de entrenamiento; no se inyectó como entrada en inferencia. Los 63 coeficientes aprendidos se almacenan en `model.pth` en formato JSON plano y su esquema se declara en `student_manifest.json`.

El entrenamiento utilizó 57.078 casillas etiquetadas procedentes de 32 mundos de entrenamiento. Durante la validación el jugador obtuvo éxito en 19 de 20 mundos y murió en una ocasión. Los 40 mundos finales se mantuvieron reservados hasta congelar el controlador. No se documenta en la información proporcionada el uso de RLHF, DPO ni otros métodos de ajuste por preferencias, ni el número total de tokens o pasos de entrenamiento. Tampoco se reportan innovaciones como decodificación especulativa o atención lineal: el cómputo del controlador es de clasificación y reglas en CPU.

## Capacidades

- Reconocimiento de tres clases de terreno sobre observaciones RGB de 64 × 64 píxeles.
- Planificación determinista de una receta concreta: localizar árboles, recolectar madera y fabricar un pico de madera.
- Consulta del inventario (contador de madera) como señal de estado durante la ejecución.
- Ejecución offline en CPU dentro del reproductor independiente `player.zip`, con Python 3.12.
- Material adicional para comparación: reproductor autónomo, tutoriales en vídeo (16:9 y 9:16), subtítulos en inglés y repetición lenta de la partida (`evidence.mp4`).
- Ejecución sin ventana con la opción `--headless` y selección de semilla (`--seed 15502`).
- No soporta tool calling, function calling, agentes multi-paso generales, visión general fuera de Crafter ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de agentes en entornos de juego: el repositorio incluye `evaluation.json` con todos los ensayos sobre 40 mundos reservados, lo que permite replicar la medida 40/40 y comparar contra líneas base.
- Investigación en aprendizaje por refuerzo con observaciones visuales: sirve como punto de partida para sustituir el clasificador de 63 coeficientes por una red mayor y medir el impacto en éxito y número de acciones.
- Reproducción de resultados en local: con `player.zip` y Python 3.12 se ejecuta el agente sin conexión en CPU, útil para verificar pipelines de evaluación antes de escalar.
- Pruebas de comparación de políticas: el entorno permite comparar el híbrido (40/40), el recogedor ciego (22/40) y acciones aleatorias (0/40) con el mismo presupuesto de 300 acciones por episodio.
- Auditoría de artefactos de publicación: el repositorio publica checksums (`factory.json`), registros de acciones (`play-events`) y evidencia en vídeo, un patrón replicable para otras investigaciones.
- Docencia y demostraciones: los tutoriales en vídeo y la repetición lenta con semilla fija (15501) permiten mostrar el ciclo observación-decisión-acción paso a paso.
- Construcción de controladores híbridos: el desglose clasificador + planificador fijo es una plantilla concreta para tareas de un solo objetivo donde no se justifica un modelo grande.

## Benchmarks y rendimiento

| Sistema | Éxito en 40 mundos reservados | Muertes | Presupuesto |
|---|---|---|---|
| Controlador híbrido (este modelo) | 40/40 | 0 | 300 acciones por episodio |
| Recogedor ciego | 22/40 | no disponible | 300 acciones por episodio |
| Acciones aleatorias | 0/40 | no disponible | 300 acciones por episodio |
| Validación del híbrido (20 mundos) | 19/20 | 1 | no disponible |

La mediana de acciones para fabricar el pico de madera es de 16. Los resultados corresponden a una única receta en Crafter 1.8.3 y el autor advierte explícitamente de que no dicen nada sobre supervivencia a largo plazo ni sobre otros juegos. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje por tratarse de un agente de juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el reproductor se ejecuta en CPU según la documentación del repositorio.
- GPU recomendadas: no se requieren. No hay indicaciones de uso de GPU en la información disponible.
- Cabe en cualquier equipo con Python 3.12 y espacio para instalar Crafter y sus dependencias; el repositorio pesa 0.0 GB.
- Opciones de despliegue: reproductor autónomo con `play.py` (ventana o `--headless`), instalación mediante `venv` y `requirements.txt`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La demostración con semilla 15501 «puede terminar rápidamente» según la model card, sin cifras.
- Nota de instalación: la model card advierte de no instalar las dependencias fijadas en un entorno existente de BOT.

## Comparativa con modelos similares

| Sistema | Tipo | Aprendido | Éxito (40 mundos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Controlador híbrido `ruslanmv/autoteach-crafter-play` | Clasificador + planificador fijo | 63 coeficientes | 40/40 | MIT (pesos) | Hugging Face, `player.zip` |
| Blind gatherer (recogedor ciego) | Línea base heurística | No documentado | 22/40 | sigue la del paquete que lo distribuye | documentado en la model card |
| Acciones aleatorias | Línea base aleatoria | No | 0/40 | sigue la del paquete que lo distribuye | documentado en la model card |
| Entorno Crafter 1.8.3 | Simulador de investigación | n/a | n/a | términos propios de Crafter | GitHub danijar/crafter |
| Modelos coherentes con PPO, Dreamer u otros agentes de Crafter | Agente RL generalista | no disponible | no disponible | no disponible | no se ofrecen datos en la información proporcionada |

No se han publicado en la información disponible resultados de terceros en Crafter comparables directamente con este controlador. La comparación únicamente puede hacerse contra las líneas base del mismo autor.

## Limitaciones y advertencias

- Alcance muy restringido: resuelve una única receta (primer pico de madera) en Crafter 1.8.3; no generaliza a supervivencia prolongada ni a otros juegos según el propio autor.
- El modelo es un clasificador de 63 coeficientes más un planificador codificado a mano: no tiene capacidad de razonamiento, lenguaje natural ni transferencia fuera del entorno.
- Sesgos conocidos: no aplicable a sesgos sociales típicos, pero el agente depende de las etiquetas derivadas del mapa del simulador para entrenar el clasificador.
- Riesgo de alucinación: no aplicable; en su lugar, los riesgos son fallos del clasificador de terreno o de la coincidencia con el planificador, mitigados por el contador de madera.
- Idiomas: no procesa lenguaje; no hay soporte multilingüe.
- En la validación interna hubo una muerte en 20 mundos, mientras que en los 40 mundos reservados finales hubo 0 muertes; el rendimiento puede degradarse en mundos nuevos de características distintas.
- Restricciones de licencia: los pesos del modelo son MIT, pero el código del reproductor (`player.zip`, procedente de BOT-MMORPG-AI) está bajo Apache-2.0 y Crafter se instala bajo sus propios términos; la nota de desarrollo incluida en el ZIP es anterior a esta publicación pública.
- Verificación del artefacto: conviene comprobar el SHA-256 del ZIP (`218990b7ca196e3949c3966708f321435f6b15492f3964265964fab6a0e6e04e`) antes de ejecutarlo.
- El reproductor requiere Python 3.12 y la primera instalación descarga Crafter; las dependencias fijadas pueden entrar en conflicto con un entorno preexistente de BOT.
- El tutorial utiliza un mundo de demostración distinto al de la evaluación, y la mediana de 16 acciones remarka el reemplazo del mundo de demostración; no confundir ambos.

## Enlaces

- [Página del modelo en Hugging Face](https://huggingface.co/ruslanmv/autoteach-crafter-play)
- [Descarga del reproductor (player.zip)](https://huggingface.co/ruslanmv/autoteach-crafter-play/resolve/main/player.zip?download=true)
- [Tutorial en vídeo 16:9](https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/ce83b858620f2f7ff06e7e702179d092d8522079/tutorials/autoteach-crafter-play/tutorial-16x9.mp4)
- [Tutorial en vídeo 9:16 (Short)](https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/ce83b858620f2f7ff06e7e702179d092d8522079/tutorials/autoteach-crafter-play/tutorial-9x16.mp4)
- [Subtítulos en inglés (16:9)](https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/ce83b858620f2f7ff06e7e702179d092d8522079/tutorials/autoteach-crafter-play/captions-en.vtt)
- [Subtítulos del Short](https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/ce83b858620f2f7ff06e7e702179d092d8522079/tutorials/autoteach-crafter-play/captions-short-en.vtt)
- [Repetición lenta de la partida (evidence.mp4)](https://huggingface.co/ruslanmv/autoteach-crafter-play/resolve/main/evidence.mp4)
- [Resultados de evaluación (evaluation.json)](https://huggingface.co/ruslanmv/autoteach-crafter-play/blob/main/evaluation.json)
- [Registros de acciones (play-events)](https://huggingface.co/ruslanmv/autoteach-crafter-play/tree/main/play-events)
- [Checksums de la publicación (factory.json)](https://huggingface.co/ruslanmv/autoteach-crafter-play/blob/main/factory.json)
- [Repositorio BOT-MMORPG-AI](https://github.com/ruslanmv/BOT-MMORPG-AI)
- [Simulador Crafter](https://github.com/danijar/crafter)
