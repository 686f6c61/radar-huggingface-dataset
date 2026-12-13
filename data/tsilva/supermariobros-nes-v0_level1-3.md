# tsilva/SuperMarioBros-Nes-v0_Level1-3

## Resumen

SuperMarioBros-Nes-v0_Level1-3 es una política de aprendizaje por refuerzo entrenada para jugar al nivel 1-3 de Super Mario Bros. de NES. No es un modelo de lenguaje: es un agente que recibe fotogramas del emulador como observación y emite acciones de control del mando. Lo desarrolla tsilva como parte del proyecto GradLab, una librería de entrenamiento de agentes con algoritmos como PPO, y se publica en Hugging Face con el pipeline `reinforcement-learning`.

El agente se ha entrenado desde cero con PPO (Proximal Policy Optimization) combinado con self-imitation learning (SIL), max pooling sobre fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. El entrenamiento consumió 16.777.216 transiciones del entorno. El checkpoint seleccionado completa el nivel en 310 de 310 episodios de un panel fijo de evaluación con acciones estocásticas, incluyendo 10 de 10 episodios sin no-ops iniciales.

Su relevancia es acotada y práctica: sirve como referencia reproducible de un agente que supera un nivel concreto de un entorno clásico de RL, con artefactos de procedencia (semilla, hash del checkpoint, receta y replay) que permiten auditar el resultado. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + self-imitation learning; no se detalla la red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el agente opera sobre observaciones del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.zip` dentro del bundle de GradLab, con manifiesto `model.json` |
| Entorno | SuperMarioBros-Nes-v0 (nivel 1-3) |
| Algoritmo | PPO + self-imitation learning |
| Transiciones de entrenamiento | 16.777.216 |
| Semilla de entrenamiento | 4401 |
| SHA-256 del checkpoint | `4c82bb45b744b41eb5864f364078be74b9c43c00ab6d8fb87e19eab947824f11` |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal (número de capas, canales, tamaño de las capas fully connected). Lo que sí se especifica es el procedimiento de entrenamiento: PPO como algoritmo base, complementado con self-imitation learning, una técnica que reutiliza trayectorias pasadas exitosas como señal auxiliar para acelerar el aprendizaje en entornos con recompensa dispersa. Se aplica max pooling sobre fotogramas consecutivos, una práctica habitual para reducir la varianza de la observación y dar al agente información de movimiento.

Los episodios de entrenamiento arrancan desde posiciones muestreadas uniformemente y con un número de no-ops iniciales entre 0 y 30, lo que obliga a la política a ser robusta ante distintos retardos de arranque. El entrenamiento se ejecutó en una única run de GradLab identificada como `gradlab-aa030c6f83df48f28042a8b8bd709d23`, attempt `attempt-9bf57781354e4e87`, con semilla 4401. El bundle publicado incluye la política (`model.zip`), su manifiesto (`model.json`), la receta resuelta (`recipe.yaml`) y un replay (`replay.mp4`).

## Capacidades

- Control de Super Mario Bros. NES en el nivel 1-3: recibe fotogramas del emulador y emite acciones del mando.
- Robustez ante retardos de arranque: completa el nivel tanto sin no-ops como con entre 1 y 30 no-ops iniciales.
- Política estocástica: la evaluación se realizó con acciones muestreadas, no deterministas.
- Reproducibilidad: receta, semilla y hash del checkpoint publicados junto con el modelo.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, capacidades multilingües ni modos de razonamiento. No procesa texto ni imágenes genéricas.

## Casos de uso

- Reproducción de resultados en RL: cargar el checkpoint con GradLab y verificar el 100 % de clears sobre el panel de evaluación, usando la receta y la semilla publicadas.
- Línea base para comparativas: servir como referencia de rendimiento en SuperMarioBros-Nes-v0 nivel 1-3 frente a nuevas políticas entrenadas con PPO, SIL u otros algoritmos.
- Estudio de self-imitation learning: analizar el efecto de SIL combinado con PPO en un entorno de recompensa dispersa comparando curvas de aprendizaje con la receta `recipe.yaml`.
- Evaluación de robustez ante no-ops: el modelo está entrenado y evaluado con retardos de 0 a 30 fotogramas, lo que permite usarlo como banco de pruebas de técnicas de domain randomization en el arranque de episodios.
- Docencia y divulgación de RL: el bundle incluye un replay en vídeo y un comando de reproducción, lo que facilita demostraciones reproducibles en cursos o talleres.
- Investigación en preprocesado de observaciones: el uso de max pooling sobre fotogramas puede evaluarse de forma aislada reentrenando con y sin esta técnica sobre el mismo entorno.
- Integración en pipelines de GradLab: el formato `hf://` permite invocar la política directamente desde la herramienta de GradLab para experimentos internos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Clears en el panel de selección de checkpoint | 310/310 (100,0 %) |
| Clears con cero no-ops | 10/10 |
| Clears con 1-30 no-ops | 300/300 |
| Transiciones de entrenamiento | 16.777.216 |

El panel fijo utiliza acciones estocásticas y diez episodios por cada retardo de arranque. No se han publicado resultados comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la información disponible. El repositorio ocupa 0,1 GB, por lo que el almacenamiento necesario es mínimo.
- Al tratarse de una política de RL de tamaño no especificado, es probable que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Despliegue: la vía documentada es GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level1-3' --rom-path /path/to/SuperMarioBros.nes`. Se requiere una ROM de Super Mario Bros. NES propia y compatible; no se distribuye con el modelo.
- No hay datos de latencia ni throughput publicados.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Contexto/observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level1-3 (tsilva) | SuperMarioBros-Nes-v0 nivel 1-3 | PPO + SIL | Fotogramas con max pooling | MIT | Hugging Face |
| Otros agentes de la colección GradLab SuperMarioBros-Nes-v0 | SuperMarioBros-Nes-v0 | No disponible | No disponible | No disponible | Colección de Hugging Face de tsilva |
| Alternativas externas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada únicamente para el nivel 1-3 de Super Mario Bros. NES; no se garantiza su comportamiento en otros niveles ni en otras versiones del juego.
- Dependencia de la ROM: el usuario debe aportar su propia ROM compatible; el modelo no incluye ni distribuye el juego.
- Evaluación limitada: los resultados del 100 % provienen de un panel fijo de 310 episodios con acciones estocásticas; no hay evaluación en entornos externos ni con variaciones del emulador.
- Sin datos de arquitectura ni de parámetros: no es posible estimar coste computacional de inferencia ni comparar tamaño con otras políticas.
- Riesgo de sobreajuste al panel de selección: el checkpoint se eligió precisamente por su rendimiento en ese panel, lo que puede inflar la métrica reportada.
- No apto para tareas de lenguaje, visión general, tool calling ni agentes conversacionales.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de la ROM y del emulador empleados, que son ajenos al modelo.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level1-3
- Colección de políticas Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0
- Repositorio GradLab (instalación): https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Archivo verificado de la run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bd6f6951efddf811c26a86e44385201910182444/gradlab-aa030c6f83df48f28042a8b8bd709d23.tar.zst
