# tsilva/SuperMarioBros-Nes-v0_Level1-1

## Resumen

SuperMarioBros-Nes-v0_Level1-1 es una política de aprendizaje por refuerzo entrenada para completar el nivel 1-1 de Super Mario Bros. de NES. Lo desarrolla tsilva dentro del proyecto GradLab, una librería propia de entrenamiento de agentes, y se publica como un artefacto de investigación reproducible más que como un modelo de lenguaje. El problema que resuelve es acotado: controlar al personaje en un entorno concreto de Atari/NES mediante observaciones de píxeles y un conjunto discreto de acciones.

El modelo no es un transformer ni un modelo fundacional: es una política neuronal entrenada con PPO combinado con self-imitation learning (SIL), max pooling de fotogramas y arranques uniformemente muestreados con entre 0 y 30 fotogramas sin operación (no-ops). Se entrenó desde cero durante 31.219.712 transiciones de entorno. Su relevancia es la de un ejemplo reproducible de entrenamiento de RL con receta y pesos abiertos, útil para estudiar estabilidad de PPO, SIL y evaluación estocástica de políticas.

El repositorio ocupa unos 0,1 GB e incluye la política en `model.zip`, un manifiesto `model.json`, la receta resuelta `recipe.yaml` y una repetición en vídeo `replay.mp4`. La model card reporta 299/310 episodios completados en un panel de selección de checkpoint (96,5%), con 10/10 sin no-ops y 289/300 con entre 1 y 30 no-ops.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal de RL (no se especifica la topología en la model card); entrenada con PPO + self-imitation learning |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones de fotogramas del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con `model.json`, `recipe.yaml` y `replay.mp4` |
| Entorno | SuperMarioBros-Nes-v0, nivel 1-1 |
| Algoritmo | PPO + self-imitation learning, frame max pooling |
| Transiciones de entrenamiento | 31.219.712 |
| Semilla de entrenamiento | 4401 |
| SHA-256 del checkpoint | 476d9acf06aeda68daa9b335c9ca58064487ffc3ad481d8ad015bdd45f96d383 |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red (capas, canales, tamaño de la representación). Lo que sí documenta es el procedimiento: entrenamiento desde cero con PPO y self-imitation learning, max pooling sobre fotogramas consecutivos para reducir el ruido temporal de las observaciones, y una distribución de arranques uniforme con entre 0 y 30 no-ops para que la política no dependa de un estado inicial fijo. El entrenamiento consumió 31.219.712 transiciones de entorno en una única ejecución (run `gradlab-86643a94a2624d50aaf7749e19e86398`, intento `attempt-2cf32ca91c784435`, semilla 4401).

La evaluación se hizo con un panel fijo de 310 episodios (10 por cada retardo de arranque entre 0 y 30 no-ops) usando acciones estocásticas, y ese panel se empleó para seleccionar el checkpoint. La repetición publicada corresponde a un episodio exitoso sin no-ops de ese mismo panel. El bundle incluye la receta resuelta (`recipe.yaml`) y el manifiesto (`model.json`), lo que permite reproducir el entrenamiento con la misma versión del runtime de GradLab.

## Capacidades

- Control de un agente en el nivel 1-1 de Super Mario Bros. de NES a partir de observaciones de píxeles.
- Robustez a retardos de arranque: la política funciona con 0 no-ops y con hasta 30 no-ops iniciales, según la evaluación reportada.
- Completado del nivel con alta tasa de éxito en el panel de selección (299/310, 96,5%).
- Evaluación estocástica: el panel se ejecutó con acciones muestreadas, no deterministas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso fuera del propio entorno de juego.
- No tiene capacidades multilingües: no procesa ni genera texto.
- No dispone de modo thinking, visión general ni audio; la entrada es la observación del emulador.

## Casos de uso

- Reproducción de investigación en RL: cargar el bundle con GradLab y reejecutar la política sobre el mismo entorno para verificar los resultados reportados (96,5% de niveles completados en el panel).
- Estudio de PPO con self-imitation learning: usar `recipe.yaml` y los pesos como línea base para comparar variantes de SIL, max pooling o distribución de arranques.
- Evaluación de robustez a condiciones iniciales: el panel con 0 a 30 no-ops sirve como protocolo para medir sensibilidad al estado de arranque en otros entornos.
- Generación de datos de demostración: la política puede producir trayectorias de juego para entrenar modelos de imitación o para construir datasets de vídeo.
- Docencia de aprendizaje por refuerzo: ejemplo completo y pequeño (0,1 GB) con pesos, receta y vídeo, adecuado para prácticas de RL profundo.
- Pruebas de infraestructura de RL: validar pipelines de evaluación estocástica, checkpointing y reproducibilidad con semilla fija (4401) y hash de checkpoint verificable.

## Benchmarks y rendimiento

Los únicos resultados publicados son los de la model card, medidos sobre el panel de selección de checkpoint con acciones estocásticas:

| Medición | Resultado |
|---|---:|
| Niveles completados en el panel de selección | 299/310 (96,5%) |
| Niveles completados con 0 no-ops | 10/10 |
| Niveles completados con 1–30 no-ops | 289/300 |
| Transiciones de entrenamiento | 31.219.712 |

No se han publicado resultados de benchmarks comparables (por ejemplo, media de recompensa, puntuación o comparación con otras políticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la política es de tamaño reducido, por lo que cabe en cualquier GPU consumer, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible; por el tamaño del bundle, una GPU consumer (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia, aunque no hay datos publicados.
- Cabe en GPU consumer: sí, presumiblemente, dado el tamaño del artefacto; sin cifras confirmadas.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level1-1' --rom-path ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.
- Requisito adicional: se necesita una ROM de Super Mario Bros. de NES compatible, que el usuario debe aportar; no se distribuye con el modelo.

## Comparativa con modelos similares

No se dispone de datos de otras políticas comparables en la información proporcionada (parámetros, contexto, rendimiento, licencia). La colección del autor (GradLab SuperMarioBros-Nes-v0) podría contener otras políticas del mismo entorno, pero no se han incluido sus métricas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level1-1 | no disponible | no aplica | 96,5% en panel propio | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específica de un único entorno y nivel (Super Mario Bros. NES, 1-1); no generaliza a otros juegos ni a otros niveles sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento general.
- El 96,5% reportado proviene de un panel fijo usado para seleccionar el checkpoint, con acciones estocásticas; puede existir un sesgo optimista respecto a una evaluación independiente.
- Requiere una ROM de Super Mario Bros. de NES que el usuario debe aportar; el uso de la ROM está sujeto a sus propias condiciones legales.
- Licencia no declarada: no hay garantía de uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos de comportamiento ni riesgos de alucinación en el sentido habitual, pero la política puede fallar en estados no vistos durante el entrenamiento (por ejemplo, posiciones del personaje poco frecuentes).
- La reproducibilidad depende de la versión del runtime de GradLab indicada en la model card; cambios en el emulador o en la receta pueden alterar los resultados.
- El enlace al archivo de la ejecución verificada apunta a un repositorio privado, por lo que la verificación externa completa no está disponible públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level1-1
- Colección de políticas Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0
- Repositorio GradLab e instrucciones de instalación: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento (commit fijado): https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-run-86643a94a2624d50aaf7749e19e86398/blob/03465c6c30126f45369d580975982668116e43d6/gradlab-86643a94a2624d50aaf7749e19e86398.tar.zst
