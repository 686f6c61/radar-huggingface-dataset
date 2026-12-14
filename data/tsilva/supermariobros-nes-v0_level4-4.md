# tsilva/SuperMarioBros-Nes-v0_Level4-4

## Resumen

SuperMarioBros-Nes-v0_Level4-4 es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 4-4 de Super Mario Bros. de NES, el castillo final del juego original. Lo desarrolla el usuario tsilva dentro del proyecto GradLab, un framework de RL propio, y se publica en Hugging Face con el pipeline `reinforcement-learning`. No es un modelo de lenguaje: es un agente que recibe el estado del emulador (frames del juego) y emite acciones de control del mando de NES.

El modelo se entrena con PPO (Proximal Policy Optimization) combinado con SIL (Self-Imitation Learning), una variante que reutiliza trayectorias pasadas exitosas para reforzar comportamientos que ya han funcionado. El checkpoint publicado acumula 16.900.096 transiciones de entorno y alcanza un 90,0 % ± 1,0 puntos porcentuales de clears en evaluación independiente (270 de 300 episodios), lo que lo convierte en una referencia útil para estudiar estabilidad de entrenamiento en entornos con recompensa dispersa y alta varianza.

Su relevancia es acotada pero clara: el nivel 4-4 es un laberinto con secciones que se repiten, lo que exige memoria de estado y control preciso de saltos. Un agente que lo resuelve de forma consistente desde el inicio canónico es un buen banco de pruebas para reproducibilidad en RL y para comparar recetas de PPO+SIL. El repositorio ocupa 0,1 GB e incluye la política (`model.zip`), metadatos (`model.json`) y la receta ejecutada (`recipe.yaml`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL; red neuronal no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en observaciones del emulador NES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente sobre entorno de juego) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab con `model.json` y `recipe.yaml`) |
| Algoritmo de entrenamiento | PPO + SIL |
| Entorno | SuperMarioBros-Nes-v0, nivel 4-4, inicio canónico |
| Transiciones de entrenamiento | 16.900.096 |
| Semilla del run | 2801 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal de la política. Lo que sí se documenta es el procedimiento: entrenamiento desde cero con PPO+SIL en GradLab, un único run con semilla 2801, cada episodio contado arrancando en el punto de inicio canónico del nivel 4-4. Se acumulan 16.900.096 transiciones de entorno y 37.336 episodios de entrenamiento, de los cuales 5.613 terminan en clear. En los últimos 100 episodios de entrenamiento, 95 terminan en clear.

SIL actúa como mecanismo de refuerzo sobre trayectorias exitosas previas, lo que ayuda en entornos con recompensa dispersa como este nivel, donde el agente solo recibe señal al completar el recorrido o al morir. El checkpoint publicado corresponde al run `gradlab-70e0db4b50c9f4170f267a45b8379b7c` y al artefacto `checkpoint-16900096-1ca0a9ffc55043ee`. La evaluación independiente se realizó sobre el entorno grabado de nivel 4-4 con acciones estocásticas en CPU, con tres semillas base que dieron 90/100, 91/100 y 89/100 clears.

## Capacidades

- Control de un agente sobre Super Mario Bros. NES, nivel 4-4, desde el inicio canónico.
- Política entrenada con PPO+SIL para entornos con recompensa dispersa.
- Evaluación estocástica: el checkpoint produce un 90,0 % de clears con acciones muestreadas.
- Reproducibilidad documentada mediante semilla (2801), receta (`recipe.yaml`) y metadatos (`model.json`).
- Reproducción de partidas mediante el comando `gradlab play` con una ROM propia.
- No soporta tool calling, function calling, razonamiento multi-paso general ni capacidades multilingües: es un agente específico de un entorno.
- No dispone de modo thinking, visión general ni audio; la entrada es el estado del emulador NES.

## Casos de uso

- Reproducción de investigaciones en RL: sirve como referencia reproducible de PPO+SIL en un entorno con recompensa dispersa, con semilla, receta y métricas documentadas, para comparar variantes del algoritmo.
- Benchmark de estabilidad de entrenamiento: el nivel 4-4 exige memoria de estado y control fino de saltos, por lo que es útil para medir si una receta nueva mantiene la tasa de clears a lo largo de millones de transiciones.
- Estudio de Self-Imitation Learning: permite analizar el efecto de SIL sobre la tasa de éxito frente a PPO puro, ya que el run acumula 5.613 clears sobre 37.336 episodios.
- Demostraciones y material docente: el comando `gradlab play` con una ROM propia permite mostrar en vivo al agente completando el castillo final del juego.
- Pruebas de evaluación estocástica: el protocolo de 300 episodios con tres semillas y desviación estándar es un ejemplo de cómo reportar robustez en RL.
- Integración en pipelines de GradLab: el bundle (`model.zip`, `model.json`, `recipe.yaml`) se puede cargar como artefacto para experimentos derivados, como ajuste fino o destilación.
- Comparación de checkpoints: existe un checkpoint anterior enlazado en el repositorio, lo que permite estudiar la evolución del rendimiento entre versiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clears en los ultimos 100 episodios de entrenamiento | 95 / 100 |
| Clears acumulados en entrenamiento | 5.613 / 37.336 |
| Transiciones de entorno | 16.900.096 |
| Evaluacion independiente (300 episodios) | 270 / 300 (90,0 % ± 1,0 pp) |
| Semilla base 1 | 90 / 100 |
| Semilla base 2 | 91 / 100 |
| Semilla base 3 | 89 / 100 |

No se han publicado resultados de benchmarks comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- La inferencia se ejecuta en CPU: la evaluación independiente documentada se realizó en CPU con acciones estocásticas.
- No se especifica VRAM necesaria; el repositorio ocupa 0,1 GB y contiene la política y metadatos, por lo que el peso del modelo es reducido.
- No se detallan GPU recomendadas ni si cabe en GPU de consumo; al ejecutarse en CPU, no es un requisito.
- Despliegue: GradLab, mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-4' --rom-path /path/to/SuperMarioBros.nes`.
- Requiere una ROM de Super Mario Bros. NES propia y compatible; no se distribuye con el modelo.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Clears evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level4-4 | SuperMarioBros-Nes-v0, nivel 4-4 | PPO+SIL | 270/300 (90,0 %) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Checkpoint anterior del mismo autor | SuperMarioBros-Nes-v0, nivel 4-4 | PPO+SIL | no disponible | no disponible | Hugging Face (rama anterior) |
| Otros agentes de RL sobre Super Mario Bros. NES | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para el nivel 4-4 desde el inicio canónico; no generaliza a otros niveles ni a posiciones iniciales distintas.
- Dependencia de la ROM: requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; el modelo no la incluye por motivos legales.
- Licencia no disponible: no se especifican términos de uso comercial ni de redistribución, lo que impide asumir permisos.
- Sesgos: no documentados; al operar sobre un emulador, los sesgos se limitan a los patrones de la política entrenada y a posibles comportamientos repetitivos.
- Riesgo de fallo: la tasa de clears es del 90,0 %, no del 100 %; en producción o demostraciones en vivo puede fallar aproximadamente uno de cada diez episodios.
- Entrenamiento con un solo run y una sola semilla (2801): no hay evidencia de robustez entre semillas de entrenamiento más allá de la evaluación con tres semillas base.
- Arquitectura y número de parámetros no documentados: dificulta estimar coste de inferencia y comparar con otras políticas.
- Idiomas no aplicables; no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- Fecha de creación del repositorio (2026-11-20) posterior a la fecha actual de referencia en muchos entornos; verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-4
- Checkpoint anterior: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-4/tree/0e398bcd1cc1010102ed1b03608dc74b8c535a0a
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/07229049cd2fea5a0e59b3e193130dcd4fb746b4/gradlab-70e0db4b50c9f4170f267a45b8379b7c.tar.zst
- Colección Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
