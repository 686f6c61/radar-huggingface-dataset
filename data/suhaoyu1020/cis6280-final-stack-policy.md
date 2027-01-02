# SuhaoYu1020/cis6280-final-stack-policy

## Resumen

`cis6280-final-stack-policy` es un conjunto de checkpoints publicado por el usuario SuhaoYu1020 en Hugging Face para un proyecto final de la asignatura CIS 6280 (robótica y robot learning, a partir del contenido de la model card). No es un modelo de lenguaje, sino una política de control para una tarea de apilamiento de cubos (cube stacking) en un entorno simulado con un robot manipulador.

El repositorio contiene los checkpoints del sistema final evaluado en el conjunto de test *held-out* `final-project-test100-v1`, con resultados reportados de `mean_max_placed` de 4.00 para las semillas 0, 2 y 3 y un tiempo medio de agente de 6.8 s. El repositorio pesa 0.2 GB y se apoya en código del repositorio del proyecto, concretamente el commit `a8c94123626a872c665bbded0026c625c371b79c` y el agente `planners.grasp:Planner`.

La relevancia de esta publicación es acotada: se trata de artefactos académicos para reproducir un experimento concreto, no de un modelo generalista. No hay licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control + redes auxiliares; no se especifica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponibles (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), NumPy (`.npz`, `.npy`) |

Artefactos incluidos en el repositorio, según la model card:

| Archivo | Funcion |
|---|---|
| `checkpoints/policy/rsi2-v1/policy.pt` | Politica |
| `checkpoints/scene/s1/scene.pt` | Caracteristicas de la escena a partir de la camara |
| `checkpoints/props/p2/props.pt` | Propiedades de las cajas (ancho) a partir de la camara |
| `checkpoints/reach/r3/reach.pt` | Red de posicion de la mano |
| `checkpoints/scene/grip_table.npz` | Formas de agarre por ancho de caja |
| `checkpoints/scene/release_pattern.npy` | Patron de liberacion |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la política, los datos de entrenamiento, el número de tokens ni si se empleó RLHF, DPO o cualquier otro método de ajuste. Lo único que se documenta es la configuración del agente que consume estos checkpoints: un agente `planners.grasp:Planner` con `candidates=1`, `generate=16`, `execute=2`, `tau=0.25`, `temperature=0`, `servo_gain=0.5`, `grip_map="2:4,5:4"`, `order=true`, y rutas a las redes de escena, propiedades, alcance y tabla de agarre.

Según la model card, el sistema utiliza un modelo del mundo externo denominado `smwm-c3/model.pt`, que es la versión publicada en el curso y no forma parte de este repositorio. La innovación técnica documentada se reduce a la composición de módulos: una política (`rsi2-v1`), un estimador de características de escena y propiedades de cajas a partir de la cámara, una red de posición de la mano y una tabla de agarre indexada por ancho de caja.

## Capacidades

- Control robótico para apilamiento de cubos en un entorno simulado (_cube stacking_).
- Planificación con un agente (`planners.grasp:Planner`) que integra modelo del mundo, política y redes auxiliares.
- Percepción a partir de cámara mediante los módulos `scene.pt` y `props.pt` (características de escena y ancho de cajas).
- Estimación de posición de la mano con la red `reach.pt`.
- Selección de forma de agarre por ancho de caja mediante `grip_table.npz` y patrón de liberación `release_pattern.npy`.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).
- Capacidades especiales: no se documentan modo _thinking_, visión en el sentido de un VLM ni audio.

## Casos de uso

- Reproducción del experimento académico: colocar la carpeta `checkpoints/` en la raíz del repositorio de código en el commit indicado y ejecutar el agente `planners.grasp:Planner` para replicar los resultados de `mean_max_placed` = 4.00 en el test `final-project-test100-v1`.
- Evaluación comparativa de planificadores: el checkpoint `rsi2-v1/policy.pt` permite fijar una política de referencia y medir el efecto de cambiar hiperparámetros del agente (`generate`, `execute`, `tau`, `temperature`, `servo_gain`).
- Estudio de percepción simulada: los módulos `scene/s1` y `props/p2` se pueden analizar de forma aislada para medir la calidad de la extracción de características de escena y de la estimación de ancho de cajas.
- Ablación de módulos de agarre: `grip_table.npz` y `release_pattern.npy` permiten estudiar la contribución de la selección de agarre por ancho de caja y del patrón de liberación.
- Docencia e iteración sobre un modelo del mundo: el sistema usa el modelo `smwm-c3/model.pt` del curso, de modo que este repositorio sirve como base para probar variantes del modelo del mundo manteniendo la política y las redes auxiliares fijas.
- Análisis de coste computacional: el repositorio reporta un tiempo medio de agente de 6.8 s, útil como referencia para comparar tiempos de planificación con distintas configuraciones.

## Benchmarks y rendimiento

Datos reportados en la model card (conjunto `final-project-test100-v1`):

| Metrica | Valor |
|---|---|
| Semillas evaluadas | 0, 2 y 3 |
| `mean_max_placed` | 4.00 |
| `mean agent_s` | 6.8 s |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.2 GB en disco, por lo que los checkpoints son pequeños, pero la model card no detalla memoria necesaria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (no se documenta). Dado el tamaño del repositorio (0.2 GB), es plausible que el sistema se ejecute en hardware modesto, pero no es un dato publicado.
- Opciones de despliegue: el sistema se carga como pesos de PyTorch (`.pt`) y NumPy (`.npz`, `.npy`) desde el código del repositorio del proyecto en el commit indicado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: `mean agent_s` de 6.8 s por episodio en la evaluación reportada. No se informa throughput.

## Comparativa con modelos similares

No se dispone de información sobre sistemas comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SuhaoYu1020/cis6280-final-stack-policy` | no disponible | no disponible | `mean_max_placed` 4.00, `mean agent_s` 6.8 s | no disponible | disponible en Hugging Face (0.2 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance muy restringido: es un artefacto de proyecto de asignatura para una única tarea (apilamiento de cubos) en un entorno simulado concreto, no un modelo generalista.
- Depende de código externo: requiere el repositorio del proyecto en el commit `a8c94123626a872c665bbded0026c625c371b79c` y el modelo del mundo `smwm-c3/model.pt` publicado en el curso.
- Licencia no declarada: no se especifica ninguna licencia, por lo que el uso comercial no está autorizado de forma explícita y debe tratarse como incierto.
- Idiomas, pipeline y arquitectura no documentados en la ficha de Hugging Face.
- Evaluación reducida: los resultados reportados cubren tres semillas (0, 2 y 3) y un test de 100 episodios; no hay validación externa ni comparación con baselines.
- Sin documentación sobre sesgos, alucinación o restricciones de contexto, ya que no es un modelo de lenguaje.
- Los resultados de `mean_max_placed` y de tiempo por episodio dependen de la configuración exacta del agente (hiperparámetros JSON indicados en la model card) y del hardware de ejecución.
- Repositorio sin descargas ni _likes_ ni fecha de actualización posterior al día de creación: no hay evidencia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SuhaoYu1020/cis6280-final-stack-policy
- Repositorio del proyecto: no disponible (solo se referencia el commit `a8c94123626a872c665bbded0026c625c371b79c`, sin URL)
- Modelo del mundo `smwm-c3/model.pt`: no disponible (referenciado como publicación del curso, sin URL)
- Papers, blogs, demos: no disponibles en la información proporcionada.
