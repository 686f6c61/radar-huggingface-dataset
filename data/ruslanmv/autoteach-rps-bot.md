# ruslanmv/autoteach-rps-bot

## Resumen

`ruslanmv/autoteach-rps-bot` no es un modelo de lenguaje ni una red neuronal entrenada: es un bot escrito a mano (reglas y búsqueda) para el juego Piedra, Papel o Tijera, empaquetado como artefacto reproducible en Hugging Face dentro del proyecto AutoTeach / BOT-MMORPG-AI de Ruslan Magana Vsevolodovna. El bot ejecuta varios predictores del siguiente movimiento del rival y juega la contra del predictor que ha acertado con más frecuencia en las últimas jugadas.

El repositorio se presenta explícitamente como "mundo de prueba" (test world) y no como un modelo recomendado. Su interés es metodológico: documenta un protocolo de evaluación congelado (criterio de victoria >= 90 % frente a los 7 bots integrados de Kaggle, semillas 5001-5010 con intercambio de lados), incluye el código congelado en `bot.zip`, los registros por partida en `final-test/*.jsonl`, un manifiesto de reproducción y un vídeo de evidencia.

Es relevante ahora como ejemplo de publicación reproducible de agentes de juego: el artefacto no contiene pesos ni arquitectura de red, sino código ejecutable, hashes y evidencia verificable, lo que permite auditar el resultado sin reentrenar nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y búsqueda (predictores del rival + selección del contrapunto); no es una red neuronal |
| Parametros totales | no disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el artefacto es código; la model card está en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el artefacto es `bot.zip` (código Python congelado, sha256 `ff5d48c8e6bd79b79c7b2a43bf17d53385614002affc6e8fe586192a873b483e`) |

Otros datos del repositorio: ID `ruslanmv/autoteach-rps-bot`, pipeline no disponible, tamaño del repo 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-23. Etiquetas: `game-ai`, `bot-mmorpg-ai`, `autoteach`, `research`, `bot`, `puzzle`, `dev-test-world`.

## Arquitectura y entrenamiento

No hay entrenamiento. El bot es código determinista escrito a mano: mantiene en paralelo varios predictores del siguiente movimiento del oponente (entre ellos los patrones que explotan los bots de referencia de Kaggle, como "copiar al oponente", "reacción" y "contra-reacción") y, en cada turno, elige el movimiento que bate al predictor con mejor historial reciente. Es esencialmente un meta-predictor con selección por rendimiento acumulado, sin parámetros aprendidos ni fases de ajuste.

El entorno de ejecución es `kaggle-environments==1.33.3` (el juego Piedra, Papel o Tijera de Kaggle, licencia Apache-2.0), que no se incluye en el repositorio y debe obtenerse de su página oficial. La reproducibilidad se garantiza mediante el hash del zip, el manifiesto `play_manifest.json` (formato `play-package.v1`) y los ficheros `final-test/*.jsonl` con una línea por partida. El comando de reproducción indicado en la model card es `python devtools/rps/duel.py --a finder --seeds 5001-5010 --out final.jsonl`.

## Capacidades

- Jugar partidas completas de Piedra, Papel o Tijera de forma autónoma contra los bots integrados de Kaggle.
- Detectar patrones en la secuencia de movimientos del rival mediante múltiples predictores en paralelo.
- Seleccionar el contrapunto del predictor con mejor tasa de acierto reciente (meta-selección adaptativa).
- Registro de evidencia: genera trazas por partida (`final-test/*.jsonl`) y un manifiesto de reproducción.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento general, código, matemáticas, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Banco de pruebas de pipelines de evaluación de agentes: sirve como caso de referencia para validar un arnés que ejecute duelos con semillas fijas, intercambio de lados y criterio de aceptación definido antes de la prueba.
- Docencia de teoría de juegos y detección de patrones: el bot ilustra cómo un meta-predictor que elige entre predictores simples bate a oponentes con estrategias fijas, sin necesidad de aprendizaje automático.
- Verificación de reproducibilidad en investigación: el hash del zip, el manifiesto y los JSONL permiten comprobar que un resultado publicado se reproduce bit a bit desde el código congelado.
- Integración en el framework BOT-MMORPG-AI: el bot se puede usar como ejemplo de empaquetado de un agente de juego dentro de un proyecto mayor de bots para entornos tipo MMORPG.
- Generación de datos sintéticos de interacción: las trazas de partidas pueden alimentar el entrenamiento o la evaluación de modelos que aprendan a predecir secuencias de oponentes en juegos de suma cero.
- Pruebas de regresión de motores de juego: al ejecutarse contra `kaggle-environments` con semillas concretas, funciona como test de integración de la versión del motor (1.33.3) y de sus bots integrados.

## Benchmarks y rendimiento

Resultados del test final declarados en la model card (una ejecución sobre partidas nuevas, semillas 5001-5010, con intercambio de lados; criterio de aprobado fijado antes de la prueba en >= 90 % de victorias contra cada oponente):

| Oponente | Partidas ganadas | Necesario |
|---|---|---|
| statistical | 20 / 20 | 90 % |
| counter reactionary | 20 / 20 | 90 % |
| reactionary | 20 / 20 | 90 % |
| copy opponent | 20 / 20 | 90 % |
| rock | 20 / 20 | 90 % |
| paper | 20 / 20 | 90 % |
| scissors | 20 / 20 | 90 % |

Veredicto declarado: PASS. No se han publicado otros benchmarks en la información disponible. La propia model card advierte de que estos oponentes son los bots simples integrados en Kaggle y no jugadores fuertes.

## Requisitos de hardware

- VRAM: no aplica; el bot es código Python sin pesos, por lo que no requiere GPU.
- GPU recomendadas: ninguna; se ejecuta en CPU.
- Cabe en cualquier equipo capaz de ejecutar Python y `kaggle-environments==1.33.3` (dependencia a instalar con `pip`).
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. La ejecución se realiza descomprimiendo `bot.zip` y lanzándolo con el motor de Kaggle; el duelo de reproducción se invoca con `python devtools/rps/duel.py --a finder --seeds 5001-5010 --out final.jsonl`.
- Latencia y throughput: no disponibles de forma explícita; al tratarse de reglas y búsqueda sobre un espacio de tres acciones, el coste por turno es despreciable frente al del propio motor de juego.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. Como referencia cualitativa, los oponentes integrados de `kaggle-environments` (statistical, reactionary, counter reactionary, copy opponent, rock, paper, scissors) son los únicos comparables citados, y el bot los supera en el test final con 20/20 en cada caso.

| Oponente | Resultado del bot | Licencia del oponente |
|---|---|---|
| statistical | 20 / 20 | Apache-2.0 (kaggle-environments) |
| counter reactionary | 20 / 20 | Apache-2.0 (kaggle-environments) |
| reactionary | 20 / 20 | Apache-2.0 (kaggle-environments) |
| copy opponent | 20 / 20 | Apache-2.0 (kaggle-environments) |
| rock | 20 / 20 | Apache-2.0 (kaggle-environments) |
| paper | 20 / 20 | Apache-2.0 (kaggle-environments) |
| scissors | 20 / 20 | Apache-2.0 (kaggle-environments) |

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, arquitectura de red ni datos de entrenamiento; cualquier expectativa de inferencia de lenguaje es incorrecta.
- Los oponentes de evaluación son los bots simples integrados en Kaggle; el propio autor reconoce que no son jugadores fuertes, por lo que el 20/20 no debe extrapolarse a rivales adaptativos o humanos expertos.
- El repositorio se etiqueta como `dev-test-world` y la model card indica que no es un modelo recomendado; es un artefacto de prueba.
- Dependencia externa no incluida: el juego proviene de `kaggle-environments` (versión fijada 1.33.3); cambios de versión pueden alterar la reproducibilidad.
- Sin datos de sesgo, alucinación o multilingüismo aplicables, al no ser un modelo de lenguaje; no obstante, el comportamiento del bot depende por completo de la implementación de sus predictores y de las reglas del motor.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; el código del juego y del framework BOT-MMORPG-AI tiene su propia licencia Apache-2.0.
- En el momento de la consulta el repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-rps-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Juego Piedra, Papel o Tijera de Kaggle (kaggle-environments): https://github.com/Kaggle/kaggle-environments
