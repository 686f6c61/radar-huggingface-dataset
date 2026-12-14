# tsilva/SuperMarioBros-Nes-v0_Level5-2

## Resumen

SuperMarioBros-Nes-v0_Level5-2 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) mediante la librería GradLab, desarrollada por el autor tsilva. No se trata de un modelo de lenguaje, sino de un agente que aprende a completar el nivel 5-2 del juego Super Mario Bros. de NES desde su posición inicial canónica. El repositorio contiene los pesos de la política (model.zip), los metadatos del checkpoint y la receta de entrenamiento ejecutada.

El modelo resuelve una tarea concreta de control secuencial en un entorno de Atari/NES emulado (SuperMarioBros-Nes-v0), y su relevancia radica en servir como artefacto reproducible de un pipeline de RL: el autor publica el run ID, el seed, el número exacto de transiciones y las tasas de éxito tanto en entrenamiento como en evaluación independiente. Es un ejemplo de receta de RL "por nivel" con métricas de calificación explícitas.

El checkpoint publicado corresponde a un run con seed 12, tras 5.005.312 transiciones de entorno, y logra completar el nivel en el 89,0% de 300 episodios de evaluación independiente. La información disponible no incluye arquitectura de red, número de parámetros ni detalles del espacio de observación, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política entrenada con PPO en GradLab) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en model.zip, sin variantes GGUF/safetensors documentadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | model.zip (bundle GradLab con model.json y recipe.yaml) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal de la política (número de capas, tipo de encoder para observaciones visuales, tamaño de la capa oculta ni función de activación). El autor indica únicamente que la política se entrenó desde cero con PPO en GradLab, lo que implica un bucle de optimización con clipping de la ratio de probabilidad sobre rollouts del entorno `SuperMarioBros-Nes-v0`.

El entrenamiento se realizó en un único run con seed 12, acumulando 5.005.312 transiciones de entorno y 16.895 episodios, de los cuales 3.663 terminaron en victoria. El checkpoint publicado (`checkpoint-5005312-18d56433bf5222a6`, run `gradlab-117d89d33ef2315e87dc5b4c33c83f1b`) se seleccionó tras alcanzar 95/100 victorias en los últimos 100 episodios de entrenamiento. No se documentan en la información proporcionada detalles sobre composición del dataset (al ser RL, la experiencia se genera por interacción), uso de recompensas conformadas, currículo de niveles ni técnicas auxiliares como decodificación especulativa o attention linear, que no aplican a este tipo de agente.

## Capacidades

- Control secuencial de un agente en Super Mario Bros. (NES), nivel 5-2, desde el inicio canónico del nivel.
- Política estocástica: la evaluación independiente se realizó con acciones estocásticas, no deterministas.
- Generalización limitada al nivel entrenado: el artefacto está calificado específicamente para Level 5-2.
- Reproducibilidad: incluye receta (`recipe.yaml`), metadatos (`model.json`) y run ID verificable.
- Ejecución en CPU para la evaluación independiente según la model card.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `gradlab play` y verificar la tasa de éxito reportada (89,0% en 300 episodios) para validar pipelines de investigación.
- Benchmark de algoritmos PPO: usar este agente como línea base calificada en Level 5-2 para comparar nuevas variantes de PPO, cambios de hiperparámetros o recetas de recompensa.
- Docencia en aprendizaje por refuerzo: ejemplo tangible de un agente que resuelve una tarea de control discreta con métricas de entrenamiento y evaluación separadas.
- Estudio de estabilidad de políticas: analizar la diferencia entre el 95/100 en entrenamiento y el 89,0% en evaluación independiente para discutir sobreajuste y varianza entre seeds.
- Integración en entornos de emulación NES: servir como oponente o política de referencia en herramientas que emulan `SuperMarioBros-Nes-v0`.
- Auditoría de reproducibilidad: el run ID y el archivo de receta permiten reconstruir el experimento y comprobar la provenance del checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Victorias en los últimos 100 episodios de entrenamiento | 95 / 100 |
| Victorias acumuladas en entrenamiento | 3.663 / 16.895 |
| Transiciones de entorno | 5.005.312 |
| Victorias en evaluación independiente | 267 / 300 (89,0%) |
| Victorias por seed base 20000 | 90 / 100 |
| Victorias por seed base 30000 | 90 / 100 |
| Victorias por seed base 40000 | 87 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto es un agente de RL y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no especifica el tamaño de la red ni el consumo de memoria.
- GPU recomendadas: no disponible; la evaluación independiente se ejecutó en CPU.
- Compatibilidad con GPU de consumo: no confirmada, aunque por el tipo de tarea (emulación NES y política de tamaño presumiblemente pequeño) es plausible que funcione en CPU y en GPUs de consumo, sin datos que lo verifiquen.
- Opciones de despliegue: `gradlab play` con la URI `hf://tsilva/SuperMarioBros-Nes-v0_Level5-2` y una ROM de Super Mario Bros. NES proporcionada por el usuario.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario disponer de una ROM legal del juego; el repositorio no la incluye.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Métrica de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level5-2 | Política PPO (GradLab) | SuperMarioBros-Nes-v0, nivel 5-2 | 89,0% en 300 episodios | no disponible | Hugging Face |
| Otros checkpoints de la colección GradLab SuperMarioBros | Políticas PPO (GradLab) | Niveles individuales de SuperMarioBros-Nes-v0 | no disponible en esta ficha | no disponible | Colección de Hugging Face del autor |
| Agentes RL de referencia en Atari (p. ej., PPO/A2C de stable-baselines3) | Políticas RL genéricas | Entornos Atari | no comparable directamente (distinto entorno y protocolo) | MIT/Apache según implementación | Repositorios públicos |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas equivalentes; la comparativa se limita a la categoría de agentes RL para NES/Atari.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada y calificada únicamente para el nivel 5-2 desde el inicio canónico; no se garantiza su comportamiento en otros niveles, posiciones de inicio o variantes del juego.
- Sin información sobre sesgos: al no tratar lenguaje ni datos humanos, no aplican sesgos sociales típicos, pero tampoco se documentan sesgos de política (por ejemplo, dependencia de la seed).
- Riesgo de sobreajuste al entorno de entrenamiento: la diferencia entre el 95/100 en entrenamiento y el 89,0% en evaluación independiente sugiere cierta brecha de generalización.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del checkpoint; se debe contactar con el autor antes de usarlo en producción.
- Dependencia de una ROM externa: el usuario debe aportar su propia ROM de Super Mario Bros. NES, con las implicaciones legales que ello conlleva.
- Sin datos de arquitectura ni de parámetros: dificulta estimar coste computacional, memoria y latencia en producción.
- Repositorio de 0,0 GB y sin descargas ni likes: artefacto de nicho, sin validación comunitaria independiente más allá de la reportada por el autor.
- La evaluación independiente se realizó en CPU con acciones estocásticas; el rendimiento en otros modos de acción o hardware no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-2
- Colección GradLab SuperMarioBros-nes-v0: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Informe de entrenamiento (nivel 5-2): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level5-2--2026-11-16
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/07229049cd2fea5a0e59b3e193130dcd4fb746b4/gradlab-117d89d33ef2315e87dc5b4c33c83f1b.tar.zst
