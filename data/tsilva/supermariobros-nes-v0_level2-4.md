# tsilva/SuperMarioBros-Nes-v0_Level2-4

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo entrenada para jugar el nivel 2-4 del videojuego Super Mario Bros. de NES. Lo desarrolla el usuario tsilva dentro del ecosistema GradLab, una librería propia de experimentación en RL, y se publica bajo la etiqueta de pipeline `reinforcement-learning`. El problema que resuelve es concreto: controlar de forma autónoma el personaje a partir de fotogramas de pantalla hasta completar el nivel, con independencia del retardo inicial de la partida.

La política se entrenó desde cero combinando PPO (proximal policy optimization) con aprendizaje por autoimitación (self-imitation learning, SIL), agrupación máxima de fotogramas (frame max pooling) e inicios muestreados uniformemente con entre 0 y 30 fotogramas sin operación (no-ops). Según la model card, el checkpoint seleccionado completa el nivel en 304 de 310 episodios de un panel de evaluación (98,1 %), con una media de 484,2 pasos por partida superada.

Es relevante como referencia reproducible de entrenamiento de agentes en entornos discretos con observaciones visuales de baja resolución, y por documentar de forma explícita el número de transiciones de entrenamiento (25 165 824), la semilla y el hash del checkpoint. No es un modelo de propósito general ni admite prompts en lenguaje natural: su única función es emitir acciones de control del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con PPO + self-imitation learning; no se especifica la topología de la red (no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; el agente observa fotogramas del entorno con frame max pooling |
| Tipos de cuantizacion | no disponible (pesos en `model.zip`, no en formatos de cuantizacion estándar) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab) junto con `model.json`, `recipe.yaml` y `replay.mp4`; no usa safetensors ni GGUF |
| Entorno | SuperMarioBros-Nes-v0, nivel 2-4 |
| Transiciones de entrenamiento | 25 165 824 |
| Semilla de entrenamiento | 4401 |
| SHA-256 del checkpoint | 784ddab5b2d8d531a4de539569fb730454a0a1951e3b15ca81dc2fa57bde4c67 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card describe el procedimiento de entrenamiento pero no la arquitectura interna de la red neuronal: se indica que la política se entrenó desde cero con PPO combinado con self-imitation learning, que las observaciones se procesan con frame max pooling y que los episodios de entrenamiento arrancan con un número de no-ops muestreado uniformemente entre 0 y 30. Esta aleatorización de los fotogramas iniciales busca que la política no dependa de una posición temporal concreta del nivel y generalice a distintos retardos de arranque.

El entrenamiento consumió 25 165 824 transiciones de entorno en una única semilla (4401), dentro de la ejecución `gradlab-661bdeed3d6a4bb694523d0c4b330552`, intento `attempt-d527fdcfb117489e`. El operador detuvo la campaña tras guardar este checkpoint periódico, por lo que no se trata necesariamente del punto final de convergencia. El bundle incluye la receta resuelta (`recipe.yaml`), lo que permite reproducir la configuración de entrenamiento si se dispone del código de GradLab en el commit referenciado.

## Capacidades

- Control de un agente en el entorno SuperMarioBros-Nes-v0, nivel 2-4, a partir de observaciones visuales del juego.
- Superación del nivel con alta fiabilidad: 304 de 310 episodios en el panel de selección de checkpoint (98,1 %).
- Robustez al retardo inicial: 10 de 10 episodios superados con cero no-ops y 294 de 300 con entre 1 y 30 no-ops.
- Política estocástica: el panel de evaluación se ejecutó con acciones muestreadas, no deterministas.
- Eficiencia en pasos: 484,2 ± 0,5 pasos por partida superada.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, capacidades multilingües ni visión general fuera del entorno de juego.

## Casos de uso

- Reproducción de experimentos de RL: el bundle incluye `recipe.yaml` y los identificadores de ejecución, lo que permite replicar el entrenamiento con GradLab y comparar variantes de PPO y SIL bajo las mismas condiciones.
- Evaluación de algoritmos de autoimitación: sirve como línea base entrenada con SIL para medir el efecto de esta técnica frente a PPO puro en un entorno con recompensa dispersa.
- Estudio de robustez ante retardos de arranque: el muestreo de 0 a 30 no-ops y el panel de evaluación por retardos permiten analizar la sensibilidad de la política a la fase inicial del episodio.
- Docencia y divulgación de RL: el nivel 2-4 de Super Mario Bros. es un entorno visual discreto y bien delimitado, útil para explicar políticas entrenadas desde cero con métricas de éxito claras.
- Generación de demostraciones y vídeos: el repositorio incluye `replay.mp4` con un episodio exitoso sin no-ops, aprovechable como material de presentación o para inspección cualitativa del comportamiento.
- Investigación en entornos NES con ROM propia: el comando `gradlab play` permite ejecutar la política localmente aportando una ROM legal del juego, lo que facilita pruebas de inferencia en máquinas sin GPU dedicada.
- Comparación de checkpoints dentro de la colección de políticas de Mario del autor, para estudiar la transferencia entre niveles y la estabilidad del entrenamiento entre semillas.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas del panel de selección de checkpoint, no comparaciones con otros modelos.

| Metrica | Resultado |
|---|---|
| Nivel superado en el panel de seleccion | 304/310 (98,1 %) |
| Nivel superado con cero no-ops | 10/10 |
| Nivel superado con 1-30 no-ops | 294/300 |
| Pasos por partida superada | 484,2 ± 0,5 |
| Transiciones de entrenamiento | 25 165 824 |

No se han publicado resultados de benchmarks comparativos con otras políticas en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier disco y en memoria RAM convencional.
- No se especifica el tamaño de la red ni la VRAM necesaria para inferencia; no disponible.
- Al ser una política de RL para NES, es previsible que la inferencia funcione en CPU, aunque la model card no lo confirma explícitamente.
- No se documentan GPU recomendadas (A100, H100, RTX 4090 u otras) ni requisitos mínimos.
- Despliegue mediante la herramienta propia de GradLab: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level2-4' --rom-path /path/to/SuperMarioBros.nes`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica de exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level2-4 | Política RL (PPO + SIL) | SuperMarioBros-Nes-v0, nivel 2-4 | 304/310 (98,1 %) | no disponible | Hugging Face, colección del autor |
| Otras políticas de la colección `policies-supermariobros-nes-v0` de tsilva | Políticas RL del mismo autor | Distintos niveles del mismo entorno | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Políticas RL para Atari/NES de referencia (por ejemplo, las publicadas en trabajos de PPO o Agent57) | Políticas RL | Suite Atari o NES | no disponible en la informacion proporcionada | habitualmente no disponible o de investigación | Publicaciones y repositorios académicos |

No se dispone de datos verificables para comparar parámetros, contexto o rendimiento con alternativas concretas; la comparación se limita a la categoría de artefacto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no admite instrucciones en lenguaje natural.
- La política está especializada en un único nivel (2-4) del entorno SuperMarioBros-Nes-v0; no hay evidencia de generalización a otros niveles o juegos.
- Los resultados provienen de una sola semilla de entrenamiento (4401) y de un panel de evaluación del propio autor, sin validación externa independiente.
- El entrenamiento se detuvo de forma manual tras guardar un checkpoint periódico, por lo que el modelo puede no representar el máximo rendimiento alcanzable con la misma receta.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Requiere una ROM de Super Mario Bros. de NES que el usuario debe aportar legalmente; el repositorio no la incluye.
- Depende de la librería GradLab y de un commit concreto del código de entrenamiento, lo que limita la portabilidad a otros frameworks.
- No se documentan sesgos, riesgos de alucinación ni comportamientos fuera de distribución más allá del panel de evaluación publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level2-4
- Colección de políticas de Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Repositorio de GradLab: https://github.com/tsilva/gradlab
- Instrucciones de instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento (commit referenciado): https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
