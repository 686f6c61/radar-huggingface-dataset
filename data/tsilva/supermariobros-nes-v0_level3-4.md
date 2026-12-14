# tsilva/SuperMarioBros-Nes-v0_Level3-4

## Resumen

SuperMarioBros-Nes-v0_Level3-4 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) en el framework GradLab. No es un modelo de lenguaje: es un agente que juega al nivel 3-4 de Super Mario Bros. de NES, partiendo siempre del inicio canónico del nivel. Lo desarrolla el usuario tsilva y se publica en Hugging Face bajo el pipeline `reinforcement-learning`, con la librería propietaria GradLab.

El modelo resuelve una tarea concreta y acotada: completar de forma fiable un único nivel del juego clásico. Según la model card, en las últimas 100 episodias de entrenamiento completa 95 de 100, y en evaluación independiente con acciones estocásticas alcanza 265 de 300 episodios (88,3%) repartidos en tres semillas base distintas. Acumula 2.580.480 transiciones de entorno y 2.503 despejes sobre 10.729 episodios de entrenamiento.

Su relevancia es limitada fuera del ámbito de la investigación en RL y videojuegos: sirve como referencia reproducible de un pipeline PPO aplicado a un entorno de control discreto con recompensa escasa (llegar al final del nivel). No dispone de arquitectura transformer ni de parámetros en el sentido habitual de los modelos generativos; la información disponible no detalla la topología de la red neuronal de la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal entrenada con PPO; topología no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones del entorno, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `model.zip`, sin formatos de cuantización documentados) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab), con `model.json` de metadatos y `recipe.yaml` |
| Entorno | SuperMarioBros-Nes-v0, nivel 3-4, inicio canónico |
| Algoritmo | PPO |
| Framework | GradLab |
| Transiciones de entrenamiento | 2.580.480 |
| Checkpoint | `checkpoint-2580480-cec220f5264c8f17` |
| Semilla de entrenamiento | 12 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal de la política: solo indica que se entrena desde cero con PPO en GradLab. No se especifican capas, funciones de activación, tamaño de las observaciones ni espacio de acciones. El bundle publicado incluye la política serializada (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite reproducir el pipeline dentro de GradLab.

El entrenamiento se realizó en un único run con semilla 12, acumulando 2.580.480 transiciones de entorno y 2.503 despejes sobre 10.729 episodios. No se documenta si hubo recompensas conformadas, currículo, aumentación de observaciones ni técnicas auxiliares de exploración. La evaluación independiente se hizo con el checkpoint congelado, el entorno de evaluación de nivel 3-4 registrado y acciones estocásticas sobre CPU, con 100 episodios por cada semilla base (20000, 30000 y 40000).

## Capacidades

- Jugar el nivel 3-4 de Super Mario Bros. de NES desde el inicio canónico del nivel.
- Completar el nivel con alta fiabilidad: 95/100 en las últimas 100 episodias de entrenamiento y 88,3% en evaluación independiente.
- Generalizar parcialmente entre semillas base de evaluación: 89/100, 87/100 y 89/100 para las semillas 20000, 30000 y 40000.
- Ejecución estocástica de acciones (evaluada con muestreo, no con política determinista).
- Reproducibilidad mediante la receta `recipe.yaml` y los metadatos del checkpoint.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de RL: sirve como checkpoint de referencia para comparar recetas PPO en GradLab sobre el mismo entorno y nivel, usando la receta y los metadatos publicados.
- Benchmark de algoritmos de RL: permite medir la brecha entre un nuevo entrenamiento y esta política en tasa de despeje (95/100 en entrenamiento, 88,3% en evaluación) bajo el mismo protocolo de evaluación.
- Docencia y divulgación: ejemplo concreto y verificable de un agente que resuelve una tarea de control discreto con recompensa escasa, útil para explicar PPO y evaluación estocástica.
- Pruebas de infraestructura de evaluación: al fijar el entorno, el checkpoint y las semillas base (20000, 30000, 40000), se puede usar para validar pipelines de evaluación deterministas y estocásticos.
- Investigación en generalización: las tres semillas de evaluación permiten estudiar la varianza del rendimiento de una política congelada frente a cambios en la inicialización del entorno.
- Base para fine-tuning o currículos: el checkpoint puede servir como punto de partida para experimentos de transferencia a otros niveles o variantes del entorno, aunque la model card no documenta resultados en ese sentido.
- Demostración interactiva: mediante `gradlab play` con una ROM válida, se puede visualizar la política en ejecución, útil para demos y material docente.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la propia model card, referidos al entorno SuperMarioBros-Nes-v0 nivel 3-4:

| Metrica | Valor |
|---|---:|
| Despejes en las últimas 100 episodias de entrenamiento | 95 / 100 |
| Despejes acumulados en entrenamiento | 2.503 / 10.729 |
| Transiciones de entorno | 2.580.480 |
| Despejes en evaluación independiente | 265 / 300 (88,3%) |
| Evaluación con semilla base 20000 | 89 / 100 |
| Evaluación con semilla base 30000 | 87 / 100 |
| Evaluación con semilla base 40000 | 89 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje. Tampoco se ofrecen comparaciones con otras políticas del mismo entorno en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la topología de la red no se documenta, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponibles. La evaluación independiente se realizó en CPU con acciones estocásticas, lo que sugiere que la inferencia es ligera y no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: probable dada la naturaleza del agente y la evaluación en CPU, pero no confirmada por el autor.
- Opciones de despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level3-4' --rom-path /path/to/SuperMarioBros.nes` previa instalación de GradLab y con una ROM de Super Mario Bros. NES válida en propiedad.
- Latencia y throughput: no disponibles. Dependen del emulador NES y del hardware; no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo entorno, ni datos de modelos de RL similares (por ejemplo, agentes PPO sobre Super Mario Bros. en otros repositorios) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para el nivel 3-4 desde el inicio canónico; no se documenta comportamiento en otros niveles, otras posiciones de inicio ni otras variantes del juego.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial, redistribución o modificación; hay que contactar con el autor antes de cualquier uso en producción.
- Dependencia de una ROM externa: el modelo no incluye el juego; el usuario debe aportar su propia ROM de Super Mario Bros. NES, lo que introduce requisitos legales y de propiedad intelectual ajenos al modelo.
- Reproducibilidad dependiente de GradLab: la ejecución requiere el framework GradLab y una versión compatible del entorno; cambios en el emulador o en la definición del entorno pueden alterar los resultados.
- Evaluación limitada: 300 episodios en tres semillas base; no se reportan intervalos de confianza ni evaluaciones con política determinista.
- Sin información sobre sesgos, alucinación o robustez frente a perturbaciones: no aplica en el sentido habitual de modelos de lenguaje, pero tampoco se documenta la sensibilidad de la política a cambios en la observación.
- Un único run de entrenamiento (semilla 12): no se reporta variabilidad entre semillas de entrenamiento, lo que limita las conclusiones sobre estabilidad del método.
- Fecha de creación futura en los metadatos (2026-11-20): conviene verificar la vigencia del checkpoint y de los enlaces antes de usarlo como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level3-4
- Informe de entrenamiento (nivel 3-4): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level3-4--2026-11-16
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/be3c14d9f7015623eebd208165b77c6ba362c802/gradlab-0e4aa3be8c4ec268bf212c2b852d25be.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
