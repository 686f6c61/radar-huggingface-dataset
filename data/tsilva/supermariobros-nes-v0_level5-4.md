# tsilva/SuperMarioBros-Nes-v0_Level5-4

## Resumen

SuperMarioBros-Nes-v0_Level5-4 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) en GradLab, un framework de RL desarrollado por el autor del modelo, tsilva. El modelo resuelve un problema muy concreto y acotado: completar el nivel 5-4 de Super Mario Bros. para NES partiendo siempre del punto de inicio canónico del nivel, sin estado previo ni continuación desde checkpoints intermedios. No es un modelo de lenguaje ni un sistema multimodal: es un agente de control que recibe observaciones del emulador y emite acciones de botón.

El interés de esta ficha es limitado para el público habitual de un blog de IA generativa, ya que se trata de un artefacto de investigación en RL con muy baja difusión (0 descargas, 0 likes en el momento de la consulta) y un tamaño de repositorio de 0.0 GB. Aun así, resulta relevante como ejemplo de receta reproducible de PPO aplicada a un entorno de Atari/NES con requisitos de precisión alta, y como referencia para quienes trabajan con entornos de Gym retro o pipelines de RL en CPU.

La model card reporta una tasa de éxito del 92,0% en evaluación independiente (276 de 300 episodios) sobre el checkpoint congelado, y un 95% de clears en los últimos 100 episodios de entrenamiento. Estos datos proceden de una única semilla de entrenamiento (seed 12) y de una evaluación con acciones estocásticas en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL entrenada con PPO (no se especifica la topología de red en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; agente de control) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab), junto con `model.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una política entrenada desde cero con PPO dentro de GradLab, sobre el entorno `SuperMarioBros-Nes-v0` (entorno de NES con observaciones de píxeles y acciones discretas de botones). La model card no detalla la arquitectura de red concreta (número de capas, canales, función de activación, uso de CNN o MLP), por lo que este dato debe considerarse no disponible. Tampoco se documentan hiperparámetros de PPO (learning rate, clipping, GAE, número de entornos paralelos) más allá de la receta ejecutada que se incluye en el bundle (`recipe.yaml`).

El entrenamiento acumuló 4.120.576 transiciones del entorno y produjo un checkpoint identificado como `checkpoint-4120576-8c347d1fe7357f32`, dentro de la ejecución `gradlab-054e7c52878b67c632a71cc39d687a4c`. El entrenamiento se realizó con una única semilla (seed 12) y los episodios contados parten siempre del inicio canónico del nivel 5-4. La evaluación independiente se hizo con el checkpoint congelado, el entorno de evaluación registrado para el nivel y acciones estocásticas en CPU, con 100 episodios por cada semilla base (20000, 30000, 40000). No se mencionan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos, ya que no aplican a este tipo de modelo.

## Capacidades

- Control de un agente en Super Mario Bros. para NES, nivel 5-4, desde el inicio canónico del nivel.
- Toma de decisiones secuenciales a partir de observaciones del emulador (píxeles) y emisión de acciones discretas de botón.
- Generalización limitada a variaciones de semilla: la evaluación por semilla base arroja 89/100, 94/100 y 93/100 clears.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la política de control entrenada.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- No se documentan capacidades de transferencia a otros niveles u otros juegos.

## Casos de uso

- Reproducción de experimentos de RL en entornos NES: sirve como referencia para validar que una receta PPO en GradLab alcanza una tasa de éxito alta en un nivel concreto, comparando contra el reporte de entrenamiento enlazado.
- Benchmark de entornos retro: puede usarse como baseline de dificultad para el nivel 5-4, dado que reporta 276/300 clears en evaluación independiente con acciones estocásticas.
- Docencia y divulgación de RL: ejemplo tangible de entrenamiento desde cero con PPO y de cómo se reporta una evaluación con semillas separadas de las de entrenamiento.
- Pruebas de infraestructura de emulación: al requerir un ROM propio de Super Mario Bros. NES, permite validar pipelines de carga de ROM, emulación determinista y ejecución en CPU.
- Investigación sobre estabilidad de políticas: el contraste entre el 95% en entrenamiento y el 92% en evaluación ofrece un caso de estudio sobre brecha train/eval en RL.
- Desarrollo de herramientas GradLab: el bundle (`model.zip`, `model.json`, `recipe.yaml`) sirve para probar el comando `gradlab play` y el flujo de carga desde Hugging Face.

## Benchmarks y rendimiento

| Métrica | Resultado reportado |
|---|---|
| Clears en los últimos 100 episodios de entrenamiento | 95 / 100 |
| Clears acumulados en entrenamiento | 4.274 / 16.109 |
| Transiciones de entorno | 4.120.576 |
| Clears en evaluación independiente | 276 / 300 (92,0%) |
| Clears por semilla base 20000 | 89 / 100 |
| Clears por semilla base 30000 | 94 / 100 |
| Clears por semilla base 40000 | 93 / 100 |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo. Tampoco se reportan métricas de retorno medio, longitud de episodio ni latencia.

## Requisitos de hardware

- Inferencia en CPU: la model card indica que la evaluación independiente se ejecutó con acciones estocásticas en CPU, por lo que no se requiere GPU.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y no se documenta el tamaño del checkpoint.
- GPU recomendadas: no disponibles; no se reporta uso de GPU ni requisitos de memoria.
- ¿Cabe en GPU de consumo? No se dispone de datos para determinarlo; por el tipo de tarea (emulación NES + política pequeña) es plausible, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-4' --rom-path /path/to/SuperMarioBros.nes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de RL comparables en el mismo entorno, ni datos de parámetros, contexto o licencia de alternativas. La propia colección de Mario del autor (enlace en la model card) podría contener políticas para otros niveles, pero no se aportan sus métricas en esta ficha.

## Limitaciones y advertencias

- Entrenado con una única semilla (seed 12); no se reporta variabilidad entre ejecuciones de entrenamiento.
- La evaluación es sobre un único nivel (5-4) y desde el inicio canónico; no se documenta comportamiento desde otros puntos del nivel ni en otros niveles.
- Requiere un ROM de Super Mario Bros. NES aportado por el usuario; la distribución del ROM no está incluida y su uso puede estar sujeto a restricciones legales según la jurisdicción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se documentan sesgos del modelo; en un agente de control de un juego, el concepto de sesgo no aplica de la misma forma que en modelos de lenguaje, pero la política puede estar sobreajustada a la dinámica exacta del emulador y del ROM utilizados.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la ejecución de acciones incorrectas o la degradación del rendimiento si cambia el emulador, la versión del ROM o la configuración del entorno.
- El enlace al archivo de ejecución verificada apunta a un dataset privado en Hugging Face, por lo que la reproducibilidad completa no es verificable públicamente en el momento de la consulta.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-4
- Reporte de entrenamiento (nivel 5-4): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level5-4--2026-11-16
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo de la ejecución verificada (dataset privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/65ddf0653c171d8cc3a7c7e086f0ccd741178e90/gradlab-054e7c52878b67c632a71cc39d687a4c.tar.zst
- Colección Mario del autor: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
