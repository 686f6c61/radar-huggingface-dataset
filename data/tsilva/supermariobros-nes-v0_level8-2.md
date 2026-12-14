# tsilva/SuperMarioBros-Nes-v0_Level8-2

## Resumen

SuperMarioBros-Nes-v0_Level8-2 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) para completar el nivel 8-2 de Super Mario Bros. de NES partiendo del inicio canónico del nivel. Lo desarrolla tsilva como parte del proyecto GradLab, una librería de experimentación en RL, y se publica en Hugging Face como un artefacto reproducible de un experimento concreto (run `gradlab-b94f25d7f2960b060093f46aeca74ac7`, checkpoint `checkpoint-10780672-70ede32bc9d7c909`).

No se trata de un modelo de lenguaje ni de un transformer: es una política de control entrenada mediante RL sobre el entorno `SuperMarioBros-Nes-v0`, empaquetada en `model.zip` junto con metadatos (`model.json`) y la receta ejecutada (`recipe.yaml`). Su relevancia es la de un caso de estudio reproducible: documenta métricas de entrenamiento (10.780.672 transiciones de entorno), tasas de éxito en entrenamiento y una evaluación independiente con acciones estocásticas sobre el checkpoint congelado.

El interés práctico es acotado: sirve como referencia para reproducir el pipeline de GradLab, comparar recetas de RL por nivel y verificar el comportamiento de una política PPO en un entorno de plataformas con reinicio canónico. No hay información publicada sobre arquitectura de red, hiperparámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO; red no descrita en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entorno de episodios de Super Mario Bros. NES) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en `model.zip`; no se documentan formatos de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con `model.json` y `recipe.yaml`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal de la política. Lo que sí documenta es el procedimiento: entrenamiento desde cero con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, con una única semilla de entrenamiento (`seed 12`), cada episodio contado comenzando en el inicio canónico del nivel 8-2. El run acumuló 10.780.672 transiciones de entorno y produjo el checkpoint `checkpoint-10780672-70ede32bc9d7c909`, identificado por el run `gradlab-b94f25d7f2960b060093f46aeca74ac7`.

El bundle publicado incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite reproducir el experimento. No se detallan en la información disponible la composición del dataset (no aplica, es RL online), el número de tokens (no aplica), ni si hubo ajuste posterior tipo RLHF/DPO (no aplica). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, por tratarse de un entorno de control y no de generación de texto.

## Capacidades

- Control de política para Super Mario Bros. NES, nivel 8-2, desde el inicio canónico del nivel.
- Ejecución con acciones estocásticas en evaluación (así se generaron las métricas independientes).
- Reproducibilidad: el bundle incluye receta (`recipe.yaml`) y metadatos (`model.json`) del run.
- Integración con la CLI de GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-2' --rom-path ...`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM; su "razonamiento" es la política de control del juego.
- No tiene capacidades multilingües, de visión, audio ni modo thinking.
- Requiere un ROM de Super Mario Bros. NES aportado por el usuario y que coincida con el esperado por GradLab.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con GradLab y verificar la tasa de éxito publicada (210/300 en evaluación independiente) sobre el mismo entorno y ROM, para validar el pipeline antes de lanzar nuevos entrenamientos.
- Punto de partida para fine-tuning por nivel: usar esta política como inicialización para niveles cercanos o para estudiar transferencia entre niveles de Super Mario Bros. NES, aprovechando que la receta está incluida en el bundle.
- Benchmark interno de recetas PPO: comparar nuevas recetas de GradLab contra este checkpoint como referencia de nivel 8-2, con las métricas de clears por semilla base (`20000`, `30000`, `40000`) como línea base.
- Docencia y divulgación de RL: demostrar en clase o en un artículo cómo una política PPO desde cero alcanza un 70,0% de clears en evaluación independiente tras ~10,8 millones de transiciones, con datos auditables.
- Estudio de robustez y estocasticidad: analizar la variabilidad de resultados entre semillas base de evaluación (69, 67 y 74 clears sobre 100 episodios) para caracterizar la varianza de la política.
- Verificación de entornos: usar el checkpoint como "smoke test" del entorno `SuperMarioBros-Nes-v0` y de la CLI de GradLab en una máquina nueva, comprobando que la política juega y completa el nivel cuando la instalación es correcta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clears en los últimos 100 episodios de entrenamiento | 83 / 100 |
| Clears acumulados en entrenamiento | 5.253 / 33.266 |
| Transiciones de entorno | 10.780.672 |
| Clears en evaluación independiente (checkpoint congelado, acciones estocásticas, CPU) | 210 / 300 (70,0%) |
| Clears por semilla base `20000` | 69 / 100 |
| Clears por semilla base `30000` | 67 / 100 |
| Clears por semilla base `40000` | 74 / 100 |

No se han publicado resultados frente a otros modelos o políticas comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la evaluación independiente se ejecutó en CPU con acciones estocásticas, lo que sugiere que la inferencia no requiere GPU.
- GPU recomendadas: no disponible; no se documenta requisito de GPU para jugar con el checkpoint.
- Cabe en GPU de consumo: previsiblemente sí, dado que la evaluación se hizo en CPU, pero no se especifican requisitos formales.
- Opciones de despliegue: CLI de GradLab (`gradlab play`) con un ROM de Super Mario Bros. NES aportado por el usuario; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de RL comparables (mismo entorno, mismo nivel u otros checkpoints de GradLab) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no declara licencia; no hay autorización explícita para uso comercial ni para redistribución del checkpoint.
- Requiere un ROM de Super Mario Bros. NES aportado por el usuario; la legalidad de ese ROM es responsabilidad del usuario y no se cubre en el bundle.
- Entrenada con una única semilla (`seed 12`); no hay evidencia publicada de robustez frente a variaciones de entrenamiento.
- El rendimiento está acotado al nivel 8-2 desde el inicio canónico; no se documenta comportamiento en otros niveles ni desde estados intermedios.
- La evaluación independiente usa acciones estocásticas; los resultados pueden variar entre ejecuciones (69, 67 y 74 clears por semilla base sobre 100 episodios).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es fallo de la política (no completar el nivel) en episodios concretos.
- No se documentan sesgos, composición del dataset ni detalles de la red, lo que limita la auditoría técnica del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-2
- Informe de entrenamiento (nivel 8-2): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level8-2--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo del run verificado (privado en Hugging Face): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/2ec88e5373f7a18a07817c47792d2307e8e7adb6/gradlab-b94f25d7f2960b060093f46aeca74ac7.tar.zst
- Colección Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
