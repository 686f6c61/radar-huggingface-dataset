# tsilva/SuperMarioBros-Nes-v0_Level5-3

## Resumen

`tsilva/SuperMarioBros-Nes-v0_Level5-3` es una política de aprendizaje por refuerzo (RL) entrenada desde cero para superar el nivel World 5-3 del videojuego Super Mario Bros. de NES. El repositorio lo publica el usuario tsilva dentro de su colección de políticas para entornos de Mario Bros., y se distribuye como paquete de inferencia para la librería `gradlab` (no como pesos de una red de lenguaje). El problema que resuelve es el control automático a nivel de píxel: dada una observación basada en fotogramas apilados (*pooled frames*) del emulador, la política emite acciones para completar el nivel.

El entrenamiento combina PPO con *self-imitation learning* (SIL), una receta habitual para tareas de plataformas con recompensas dispersas. Según la model card, la política alcanza 302/310 despejes (97,4 % ± 3,0 pp) sobre un panel de evaluación que varía el retardo inicial del entorno entre 0 y 30 fotogramas del emulador, con 529,5 ± 5,0 pasos de política por despeje y 10/10 despejes con retardo inicial cero. Se trata de un artifact muy especializado (un nivel concreto, un único ROM), útil como referencia reproducible de entrenamiento RL más que como componente general.

Es relevante ahora porque demuestra una metodología completa y auditable: checkpoint seleccionado, semilla de entrenamiento, receta ejecutada, manifiesto y vídeo de repetición, todo versionado y enlazado a un archivo privado de *run*. Para desarrolladores e investigadores que trabajan en RL para juegos retro, ofrece un punto de partida para evaluar robustez frente a variaciones de arranque y para reproducir pipelines de PPO+SIL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL en el paquete `gradlab`; la model card no detalla la red) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantización | no disponible (no se distribuyen pesos cuantizados; el bundle son archivos de política) |
| Idiomas soportados | no disponible (entrada basada en fotogramas del emulador, sin texto) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política) + `model.json` (manifiesto), `recipe.yaml` (receta ejecutada) y `replay.mp4` (vídeo de repetición) |

Otros metadatos del repositorio: ID `tsilva/SuperMarioBros-Nes-v0_Level5-3`, pipeline `reinforcement-learning`, librería `gradlab`, tamaño del repo 0,1 GB, 0 descargas, 0 likes, creado el 2026-11-20 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

La model card describe una política entrenada desde cero sobre el nivel World 5-3 con fotogramas apilados (*pooled frames*) y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El algoritmo es PPO combinado con *self-imitation learning* (SIL). No se especifica la red concreta (tipo de codificador, número de capas, dimensión de la capa oculta) ni el número de fotogramas apilados.

Datos de entrenamiento y evaluación según la model card:

| Métrica | Valor del checkpoint seleccionado |
|---|---:|
| Despejes en el panel de evaluación | 302/310 (97,4 % ± 3,0 pp) |
| Despejes con retardo inicial cero | 10/10 |
| Pasos de política por despeje | 529,5 ± 5,0 |
| Transiciones de entrenamiento | 19.181.568 |

La evaluación usa una política estocástica congelada, con diez episodios por cada retardo inicial de 0 a 30 fotogramas crudos del emulador, y selecciona el checkpoint sobre ese mismo panel. La variación reportada es la desviación típica muestral entre lotes de semillas de acción; los pasos de política se promedian por semilla antes de agregar.

Procedencia del artefacto: semilla de entrenamiento `4401`, run `gradlab-0757775731762bd961170dadb607af6b`, checkpoint `checkpoint-19181568-7148d9c21ef98388`.

## Capacidades

- Control de una política estocástica en el entorno Super Mario Bros. NES, nivel World 5-3, a partir de observaciones de fotogramas apilados.
- Tolerancia a variaciones de arranque: entrenamiento y evaluación cubren retardos iniciales de 0 a 30 fotogramas del emulador.
- Completar el nivel de principio a fin sin supervisión externa (despejes registrados con vídeo de repetición `replay.mp4`).
- Integración con la CLI de GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-3'`.
- Reproducibilidad del entrenamiento: se incluye la receta ejecutada (`recipe.yaml`), el manifiesto (`model.json`) y un archivo privado de la run.
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes, capacidades multilingües, visión general ni razonamiento simbólico fuera del entorno de juego.

## Casos de uso

- Reproducción de experimentos de RL: cargar el bundle en GradLab y reejecutar `gradlab play` para verificar los 302/310 despejes reportados y servir de línea base reproducible en estudios de PPO+SIL.
- Evaluación de robustez al arranque: usar el panel de retardos iniciales de 0 a 30 fotogramas para comparar políticas propias contra la referencia (529,5 pasos por despeje, 10/10 a retardo cero).
- Docencia en aprendizaje por refuerzo: el paquete incluye receta, manifiesto y vídeo, lo que permite mostrar un caso completo de entrenamiento, selección de checkpoint y evaluación con política estocástica congelada.
- Generación de datos de demostración: extraer trayectorias de la política para alimentar algoritmos de imitación (SIL, BC, DAgger) sobre el mismo nivel.
- *Fuzzing* y pruebas de emulador: ejecutar la política estocástica durante muchas partidas para detectar inconsistencias de emulación en World 5-3 bajo distintos retardos de arranque.
- Investigación sobre *checkpoint selection*: reproducir el protocolo de selección sobre un panel con varianza medida en lotes de semillas de acción y analizar sesgos de selección sobre el mismo conjunto de evaluación.
- Benchmarking de frameworks RL: comparar el rendimiento y el *throughput* de GradLab con otras librerías ejecutando la misma política y el mismo ROM legalmente obtenido.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint seleccionado:

| Estrategia de evaluación | Resultado |
|---|---|
| Panel de evaluación (diez episodios por retardo inicial entre 0 y 30 fotogramas) | 302/310 despejes = 97,4 % ± 3,0 pp |
| Retardo inicial cero | 10/10 despejes |
| Pasos de política por despeje | 529,5 ± 5,0 |
| Transiciones de entrenamiento consumidas | 19.181.568 |

No se han publicado otros resultados de benchmarks (comparaciones con políticas alternativas, tasa de despeje por retardo concreto, ni puntuación in-game) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se detallan parámetros de la red; el tamaño del repo es de 0,1 GB, lo que sugiere una política pequeña ejecutable en CPU).
- GPU recomendadas: no disponibles; el cuello de botella habitual en este tipo de políticas es el emulador de NES y el renderizado de fotogramas, no el cálculo de la red.
- Cabida en GPU de consumo: no verificable con los datos disponibles; por el tamaño del paquete es esperable que tanto CPU como cualquier GPU de consumo sean suficientes, pero no hay cifras oficiales.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-3'`), con el paquete `model.zip` y `model.json` como artefactos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de RL.
- Latencia y *throughput*: no disponible. Como referencia indirecta de comportamiento de la política, el nivel se completa en 529,5 ± 5,0 pasos de política.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno / nivel | Desempeño reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tsilva/SuperMarioBros-Nes-v0_Level5-3` | Política PPO+SIL | Super Mario Bros. NES, World 5-3 | 302/310 despejes (97,4 % ± 3,0 pp), 529,5 ± 5,0 pasos | no disponible | Hugging Face, librería GradLab |
| Otras políticas de la colección `tsilva/policies-supermariobros-nes-v0` | Políticas RL del mismo autor | Distintos niveles de Super Mario Bros. NES | no disponible en esta ficha | no disponible | Colección en Hugging Face |
| Alternativas de terceros (OpenAI Retro Contest, librerías de referencia) | Políticas RL | Super Mario Bros. NES | no disponible en esta ficha | no disponible | no disponible |

No hay en la información proporcionada datos numéricos de modelos competidores que permitan una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada y evaluada únicamente en World 5-3 de Super Mario Bros. NES. No hay evidencia de que generalice a otros niveles ni a otros juegos.
- Requiere un ROM de Super Mario Bros. NES obtenido legalmente por el usuario. El modelo no incluye el ROM y su uso está condicionado a esas condiciones legales.
- Licencia no disponible: no se indica licencia en el repositorio, por lo que no puede asumirse permiso de uso comercial o de redistribución del bundle o de sus derivados. Debe consultarse al autor antes de un uso productivo.
- El tamaño del "panel de evaluación" (310 episodios en total, 31 retardos × 10 episodios) corresponde al mismo panel empleado para seleccionar el checkpoint: las métricas reportadas (97,4 % ± 3,0 pp) están potencialmente optimistas por selección sobre el conjunto evaluado.
- No hay datos sobre la arquitectura de red ni sobre la robustez ante cambios en la emulación, los fotogramas de entrada o las distribuciones de acciones.
- La variación reportada (pp) se calcula como desviación típica muestral entre lotes de semillas de acción, no como intervalo de confianza.
- No se indican sesgos de comportamiento, pero cualquier política entrenada con RL hereda los sesgos del entorno (recompensa del juego) y puede sobreajustar patrones específicos de World 5-3.
- Las capacidades de lenguaje natural, tool calling y agentes no existen en este modelo; no debe usarse en esos escenarios.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-3
- Repositorio de GradLab: https://github.com/tsilva/gradlab
- Código del runtime de entrenamiento (commit referenciado): https://github.com/tsilva/gradlab/tree/70266f9a1008a725df3170ef8901a44b6316397d
- Colección de políticas de Mario Bros.: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo privado de la run (dataset, commit referenciado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/326fb2ac275b295d0b2df435833f4be9218195db/gradlab-0757775731762bd961170dadb607af6b.tar.zst
