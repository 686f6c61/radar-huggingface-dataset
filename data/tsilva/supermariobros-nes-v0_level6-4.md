# tsilva/SuperMarioBros-Nes-v0_Level6-4

## Resumen

`tsilva/SuperMarioBros-Nes-v0_Level6-4` es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 6-4 de Super Mario Bros. en Nintendo Entertainment System (NES). El desarrollo corre a cargo de `tsilva`, dentro del conjunto de políticas publicadas para entornos de Super Mario Bros. bajo la librería propia GradLab. La política se optimiza con PPO combinado con aprendizaje por autoimitación (*self-imitation learning*) y observa frames agrupados (*pooled frames*), con retrasos iniciales muestreados de forma uniforme entre 0 y 30 frames del emulador.

El problema que resuelve es concreto: aprender una política estocástica con capacidad de generalizar a variaciones en el momento de arranque de la partida en un nivel de *romhack* con patrones y temporizaciones del original. En la evaluación del panel de selección alcanza 222/310 niveles completados (71,6 % ± 5,0 pp), con 9/10 con retraso inicial cero y una mediana de 523,0 ± 8,0 pasos de política por nivel completado.

El interés técnico está en que la definición de "modelo" no corresponde a un transformer ni a un LLM: es un fichero `model.zip` con una política de control para un emulador concreto. No hay pesos en safetensors, ni cuantización, ni capacidad de generación de lenguaje; es relevante para quienes estudian RL en videojuegos y para quien quiera reproducir el pipeline de evaluación de GradLab. Tamaño total del repositorio: 0,1 GB. Descargas actuales: 0; likes: 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + self-imitation learning) sobre observaciones de frames agrupados; arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de control por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle con `model.zip`, `model.json`, `recipe.yaml`, `replay.mp4`) |
| Libreria | gradlab |
| Pipeline | reinforcement-learning |
| Tamano del repositorio | 0,1 GB |
| Entorno | Super Mario Bros. NES, nivel 6-4 (`SuperMarioBros-Nes-v0`) |
| Presupuesto de entrenamiento | 33.554.432 transiciones |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO en el nivel 6-4 de Super Mario Bros. (NES) utilizando GradLab. La receta combina PPO con *self-imitation learning* (SIL) para reforzar transiciones propias de buena calidad. Las observaciones son frames agrupados y las condiciones iniciales se muestrean de forma uniforme con un retraso de 0 a 30 frames del emulador, de modo que la política aprende a activar los controladores en momentos variables del nivel. La receta ejecutada queda registrada en el repositorio como `recipe.yaml`.

Datos de procedencia y entrenamiento: semilla `4401`, run `gradlab-28cb6d4fd35310b2c5a0de5367401232`, checkpoint `checkpoint-33554432-6fd256b42551c6b6` y un total de 33.554.432 transiciones de entrenamiento. La model card no publica detalles de la red (capas, tamaño del estado, función de recompensa, uso de DPO/RLHF ni composición de datos, que en este caso es experiencia generada por interacción con el emulador). El archivo `replay.mp4` muestra la ejecución de la política.

Sobre la evaluación: se usó una evaluación congelada de la política estocástica con diez episodios para cada retraso inicial de 0 a 30 frames (310 episodios en total). El checkpoint fue seleccionado sobre ese mismo panel, sin conjunto de *holdout* independiente. Los valores ± indican la desviación estándar muestral entre diez semillas de acción; los tiempos de nivel completado se promedian dentro de cada semilla que completó el nivel.

## Capacidades

- Control de un agente en Super Mario Bros. (NES) en el nivel 6-4, con acciones del joypad del emulador en cada paso de política.
- Robustez a retrasos iniciales entre 0 y 30 frames del emulador, por entrenamiento con muestreo uniforme de esa ventana.
- Política estocástica (se evalúa con muestreo, no como política determinista).
- Evaluación reproducida a través de la librería GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-4'`).
- No es un modelo de lenguaje: no hay generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni soporte multilingüe.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como referencia de PPO + SIL en un nivel concreto de NES; se puede reproducir la evaluación del panel (310 episodios, 10 semillas, retrasos 0-30) para validar implementaciones propias.
- Reproducción de la receta: el bundle incluye `recipe.yaml` y `model.json`, lo que permite auditar hiperparámetros, semilla y checkpoint; útil en estudios de reproducibilidad.
- Generación de trayectorias para análisis: `replay.mp4` y la política permiten extraer demos para estudiar temporización y toma de decisiones en el nivel 6-4.
- Benchmarking de algoritmos de RL en entornos NES: la métrica de "clears on the evaluation panel" (71,6 % ± 5,0 pp) y "policy steps per clear" (523,0 ± 8,0) ofrecen cifras cuantitativas reproducibles con las que comparar nuevas variantes.
- Integración en gimnasios/proyectos de RL con Atari o NES: GradLab actúa como capa de carga de políticas; este bundle permite fijar una línea base y probar perturbaciones de estado inicial.
- Educación y divulgación: la política estocástica con retrasos variables es un ejemplo didáctico de cómo la aleatoriedad en condiciones iniciales afecta a la robustez de una polít ica entrenada.
- Estudio de mecanismos de self-imitation learning: el éxito de PPO+SIL en un nivel de romhack permite analizar cuándo la autoimitación aporta frente a PPO puro en el mismo entorno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Niveles completados en el panel de evaluacion | 222/310 (71,6 % ± 5,0 pp) |
| Niveles completados con retraso inicial 0 | 9/10 |
| Pasos de politica por nivel completado | 523,0 ± 8,0 |
| Transiciones de entrenamiento | 33.554.432 |
| Semillas de accion en evaluacion | 10 por retraso inicial (0-30 frames) |

Nota de la model card: los valores corresponden a una evaluación de la política estocástica congelada sobre el mismo panel empleado para seleccionar el checkpoint y no hay *holdout* independiente. No es una estimación insesgada de rendimiento en episodios nuevos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay datos de arquitectura ni número de parámetros; por el tamaño del repositorio (0,1 GB) y la naturaleza de una política de RL en NES, la inferencia es ligera y presumiblemente ejecutable en CPU.
- GPU recomendadas: no disponible. No se indican modelos como A100, H100 o RTX 4090. Para entrenamiento no se informa hardware; para inferencia no se informa tampoco.
- Cabe en GPU de consumo: no disponible. Por el tamaño, la política sería ejecutable en CPU y, previsiblemente, en cualquier GPU de consumo, pero no está explicitado en la información proporcionada.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-4'`); no se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. No se publican cifras de tiempo real ni *fps* alcanzables; solo pasos de política por nivel completado (523,0 ± 8,0).

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Clear / evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level6-4 (tsilva) | PPO + SIL, politica RL | SMB NES nivel 6-4 | 222/310 (71,6 % ± 5,0 pp) | no disponible | Repo HF 0,1 GB |
| Otras politicas de la coleccion "Mario policy collection" (tsilva) | PPO + SIL | Niveles SMB NES | no disponible | no disponible | En HF (misma coleccion) |

No se han publicado resultados que permitan una comparativa numérica con modelos alternativos de la misma tarea (mismo nivel 6-4, mismo protocolo de evaluación con retrasos 0-30). Cualquier comparación con otros entrenadores PPO+SIL en NES exigiría replicar el panel de 310 episodios con las mismas semillas y condiciones.

## Limitaciones y advertencias

- Licencia: no disponible. Sin licencia publicada no se puede asumir uso comercial ni redistribución; conviene contactar con el autor antes de reutilizar el bundle.
- Evaluación no independiente: el checkpoint fue seleccionado y evaluado sobre el mismo panel (310 episodios), sin *holdout*. El 71,6 % ± 5,0 pp puede sobreestimar el rendimiento en episodios nuevos.
- Evaluación estocástica con 10 semillas por retraso inicial: la desviación estándar de 5,0 pp indica una incertidumbre apreciable en el porcentaje de niveles completados.
- Dominio muy estrecho: la política está entrenada para un nivel concreto (6-4) del ROM de Super Mario Bros. (NES). No hay evidencia en la model card de generalización a otros niveles ni a modificaciones del entorno.
- Requiere un ROM de Super Mario Bros. NES obtenido legalmente; la ejecución depende del emulador y de la librería GradLab.
- No es un modelo de lenguaje ni de visión general: no tiene capacidades de texto, código, tool calling, agentes ni multilingüismo. Cualquier atribución de ese tipo sería incorrecta.
- No se especifican arquitectura de red ni número de parámetros: si se necesita reentrenar o inspeccionar la política, hay que revisar `model.json` y `recipe.yaml` del bundle, no la model card.
- Semilla de entrenamiento única (`4401`): no se publican réplicas que permitan estimar la varianza del proceso de entrenamiento.
- Uso responsable: al ser un agente que interactúa con un emulador, no hay riesgos de contenido generado, pero sí es obligatorio respetar la titularidad del ROM y las políticas del emulador.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-4
- Repositorio de GradLab: https://github.com/tsilva/gradlab
- Código del runtime de entrenamiento (commit): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Coleccion de politicas Mario (tsilva): https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo privado verificado del run: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/486d15600d42d9964a912d6fca6305ba6e928c02/gradlab-28cb6d4fd35310b2c5a0de5367401232.tar.zst
