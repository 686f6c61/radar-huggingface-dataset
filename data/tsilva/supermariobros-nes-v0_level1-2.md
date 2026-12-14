# tsilva/SuperMarioBros-Nes-v0_Level1-2

## Resumen

SuperMarioBros-Nes-v0_Level1-2 es una política de aprendizaje por refuerzo entrenada para completar la fase 1-2 del videojuego Super Mario Bros. de NES. No es un modelo de lenguaje ni un transformer generativo: se trata de un agente entrenado desde cero mediante PPO (Proximal Policy Optimization) combinado con self-imitation learning (SIL), con max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. Lo desarrolla el usuario tsilva dentro del ecosistema GradLab, una librería propia de experimentación en RL.

El modelo resuelve una tarea acotada y bien definida: controlar a Mario en un nivel concreto del emulador de NES a partir de observaciones visuales. Su relevancia es limitada fuera de ese dominio, pero resulta útil como referencia reproducible de entrenamiento RL en entornos de Atari/NES, con métricas de éxito publicadas y artefactos de procedencia (semilla, run ID, hash del checkpoint) que permiten auditar el experimento.

El repositorio ocupa aproximadamente 0,1 GB e incluye la política serializada en model.zip, un manifiesto model.json, la receta de entrenamiento recipe.yaml y una reproducción en replay.mp4. No se dispone de información sobre licencia, idiomas ni parámetros del modelo en el sentido habitual de un modelo neuronal generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + self-imitation learning) sobre observaciones visuales de NES; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL episódico, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | model.zip (bundle GradLab), con model.json, recipe.yaml y replay.mp4 |
| Entorno | SuperMarioBros-Nes-v0, fase Level 1-2 |
| Algoritmo | PPO con self-imitation learning |
| Transiciones de entrenamiento | 31.096.832 |
| Semilla de entrenamiento | 4301 |
| Run ID | gradlab-fe1129fe249244f68734278c2bc29b47 |
| SHA-256 del checkpoint | 4bd3f3f5b2f4aba52c0944fdc6f888973822080a2f9c65fd36f868f81e0cd6c3 |
| Tamano del repo | ~0,1 GB |

## Arquitectura y entrenamiento

La política se entrenó desde cero con PPO y self-imitation learning, incorporando max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. El max pooling de fotogramas es una técnica habitual en RL sobre Atari/NES para reducir el ruido temporal de las observaciones visuales y estabilizar el aprendizaje. Los arranques aleatorios con no-ops buscan que la política no dependa de una condición inicial fija y generalice a distintos retardos de arranque.

El entrenamiento acumuló 31.096.832 transiciones en el entorno. La model card indica que el checkpoint publicado se seleccionó a partir de un panel fijo de evaluación con acciones estocásticas y diez episodios por cada retardo de arranque, lo que da un total de 310 episodios de selección. No se especifica la topología exacta de la red (número de capas, canales, tamaño de la representación latente) ni detalles del bucle de self-imitation learning más allá de su presencia en la receta.

## Capacidades

- Control de Mario en la fase 1-2 de Super Mario Bros. de NES a partir de fotogramas del emulador.
- Generalización a distintos retardos de arranque: 10/10 episodios superados con cero no-ops y 293/300 con entre 1 y 30 no-ops.
- Tasa de éxito global del 97,7% (303/310) en el panel de selección de checkpoint.
- Ejecución de políticas estocásticas (la evaluación se realizó con acciones muestreadas, no deterministas).
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento tipo thinking.
- No procesa texto, audio ni imágenes fuera del dominio del emulador NES.

## Casos de uso

- Reproducción de experimentos de RL: sirve como referencia reproducible de un entrenamiento PPO+SIL con semilla, run ID y hash de checkpoint documentados, útil para comparar recetas propias en GradLab.
- Benchmark de algoritmos de RL en NES: permite evaluar variantes de PPO, SIL o técnicas de exploración contra una línea base con tasa de éxito publicada del 97,7%.
- Estudio de robustez ante condiciones iniciales: los resultados desglosados por retardo de no-op (0 frente a 1-30) permiten analizar la sensibilidad de la política al estado inicial.
- Docencia y divulgación: el bundle incluye replay.mp4, lo que facilita demostraciones visuales del comportamiento aprendido sin necesidad de reentrenar.
- Investigación en self-imitation learning: la receta resuelta en recipe.yaml permite inspeccionar cómo se combinó SIL con PPO y max pooling de fotogramas.
- Pruebas de infraestructura de emulación: el comando `gradlab play` con ROM propia permite validar pipelines de inferencia RL sobre emuladores NES en entornos controlados.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de éxito del panel de selección de checkpoint, no benchmarks estándar de RL (como media de recompensa normalizada o puntuación media por episodio).

| Medicion | Resultado |
|---|---|
| Episodios superados en el panel de selección | 303/310 (97,7%) |
| Episodios superados con cero no-ops | 10/10 |
| Episodios superados con 1-30 no-ops | 293/300 |
| Transiciones de entrenamiento | 31.096.832 |

No se han publicado resultados de benchmarks comparables (por ejemplo, frente a otras políticas sobre SuperMarioBros-Nes-v0) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa ~0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en cualquier GPU consumer, pero no se especifica.
- GPU recomendadas: no disponible. Por el tamaño del bundle, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque es una estimación, no un dato publicado.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del artefacto, sin confirmación oficial.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level1-2' --rom-path /path/to/SuperMarioBros.nes`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Requisito adicional: el usuario debe aportar su propia ROM de Super Mario Bros. de NES compatible.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables publicadas para la misma fase o el mismo entorno en la documentación proporcionada. La colección del autor (gradlab-supermariobros-nes-v0) podría contener otras políticas, pero no se han detallado sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level1-2 | no disponible | no aplica | 97,7% en panel de 310 episodios | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: la política solo se ha evaluado en la fase 1-2 de Super Mario Bros. de NES; no hay evidencia de transferencia a otras fases, juegos o entornos.
- Selección de checkpoint sobre el mismo panel de evaluación: la tasa del 97,7% se usó para elegir el checkpoint, lo que puede introducir un sesgo optimista respecto al rendimiento en episodios no vistos.
- Evaluación estocástica: los resultados se obtuvieron con acciones muestreadas; el rendimiento con política determinista no se reporta.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del bundle.
- Dependencia de una ROM externa: el usuario debe aportar su propia ROM de Super Mario Bros., lo que puede tener implicaciones legales según la jurisdicción.
- Riesgo de sobreajuste al nivel y al emulador: no se documenta variabilidad entre semillas ni intervalos de confianza; los resultados provienen de un único run.
- Sin información sobre sesgos, alucinación o idioma, ya que no es un modelo generativo de lenguaje.
- El archivo de verificación del run está alojado en un repositorio privado de Hugging Face, lo que limita la auditoría externa completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level1-2
- Colección de políticas Mario del autor: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0
- Repositorio GradLab (instalación): https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bd6f6951efddf811c26a86e44385201910182444/gradlab-fe1129fe249244f68734278c2bc29b47.tar.zst
