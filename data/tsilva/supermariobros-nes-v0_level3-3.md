# tsilva/SuperMarioBros-Nes-v0_Level3-3

## Resumen

SuperMarioBros-Nes-v0_Level3-3 es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 3-3 de Super Mario Bros. de NES. Lo desarrolla el usuario tsilva mediante la librería GradLab, una herramienta propia de entrenamiento RL, y se publica en Hugging Face con el pipeline `reinforcement-learning`. No es un modelo de lenguaje: es un agente que recibe fotogramas del emulador y emite acciones de control del mando de NES.

El interés del artefacto es metodológico: combina PPO con self-imitation learning (SIL), max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. El resultado reportado es un 100 % de clears (310/310) en un panel fijo de selección de checkpoints, con 485,3 ± 0,4 pasos por clear y 20.971.520 transiciones de entrenamiento.

El repositorio pesa 0,1 GB e incluye el policy en `model.zip`, un manifiesto `model.json`, la receta resuelta `recipe.yaml` y un vídeo de previsualización `replay.mp4`. La licencia no está declarada y el modelo requiere que el usuario aporte su propia ROM de Super Mario Bros. NES, por lo que no se distribuyen pesos de un modelo generativo ni datos con licencia clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL (red neuronal) entrenada con PPO + self-imitation learning; arquitectura concreta de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente por fotograma, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con `model.json` y `recipe.yaml`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO combinado con self-imitation learning, aplicando max pooling sobre fotogramas de entrada y arranques muestreados uniformemente con 0–30 fotogramas de no-op. El objetivo es que el agente aprenda a superar el nivel 3-3 de Super Mario Bros. NES desde distintos estados iniciales, lo que aumenta la robustez frente a la posición de arranque y reduce el sobreajuste a una única secuencia.

El entrenamiento consumió 20.971.520 transiciones en el entorno. El checkpoint seleccionado pertenece a la semilla de entrenamiento 4401, dentro del run `gradlab-297fda69aa9b4f58aca375d741f6be83` (attempt `attempt-621fad3aa1804729`), con SHA-256 `e01705ffc2ed0c5b52d2b328dc08b786e01c6578f88a485211a63e65e8ba0da0`. La selección de checkpoint se hizo sobre un panel fijo con acciones estocásticas y diez episodios por cada retardo de arranque. No se detalla la composición del dataset (no hay dataset supervisado: es RL puro sobre recompensa del juego) ni si hubo fases adicionales de ajuste.

## Capacidades

- Control de un agente sobre el nivel 3-3 de Super Mario Bros. NES emitiendo acciones del mando a partir de fotogramas.
- Superación del nivel desde arranques con 0 no-ops (10/10 clears) y con 1–30 no-ops (300/300 clears) en el panel de selección.
- Política estocástica: el panel de evaluación usó acciones muestreadas, no deterministas.
- Robustez a distintos retardos de arranque gracias al muestreo uniforme de no-ops durante el entrenamiento.
- No soporta tool calling, function calling, agentes multi-step genéricos, multilingüismo, visión general, audio ni modo thinking: es un agente específico de un único entorno.
- No es un modelo de propósito general ni un modelo de lenguaje.

## Casos de uso

- Investigación en RL reproducible: sirve como referencia de un run PPO+SIL con receta, manifiesto y hash de checkpoint publicados, útil para replicar o comparar algoritmos en un entorno clásico de NES.
- Estudio de self-imitation learning: el bundle permite analizar cómo SIL y el max pooling de fotogramas afectan a la tasa de clears y a la varianza en pasos por episodio.
- Evaluación de robustez ante condiciones iniciales: el panel con 0–30 no-ops es un banco de pruebas para medir generalización a estados de arranque distintos.
- Benchmark de entornos de RL: Super Mario Bros. NES es un entorno de referencia; esta política puede usarse como baseline en comparaciones de algoritmos o de wrappers de preprocesado.
- Demostraciones y material docente: el `replay.mp4` incluido permite mostrar un episodio exitoso sin no-ops en clases o tutoriales de RL.
- Integración en pipelines de GradLab: el comando `gradlab play` permite cargar la política directamente desde Hugging Face para inspección o para continuar experimentos.
- Reproducción de artefactos: los hashes y la receta resuelta permiten auditar la procedencia del checkpoint en un contexto de investigación.

## Benchmarks y rendimiento

Los únicos datos publicados son los del panel de selección del propio autor, no comparables con benchmarks estándar de modelos de lenguaje.

| Metrica | Resultado |
|---|---|
| Clears en panel de selección | 310/310 (100,0 %) |
| Clears con cero no-ops | 10/10 |
| Clears con 1–30 no-ops | 300/300 |
| Pasos por clear exitoso | 485,3 ± 0,4 |
| Transiciones de entrenamiento | 20.971.520 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB, por lo que la política cabe holgadamente en cualquier GPU consumer, pero no se especifica el tamaño de la red.
- GPU recomendadas: no disponible; para un agente de NES basta con CPU o cualquier GPU modesta, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del bundle, aunque no se confirma en la información disponible.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level3-3' --rom-path /path/to/SuperMarioBros.nes`); requiere una ROM de Super Mario Bros. NES aportada por el usuario. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; dependen del emulador y del hardware.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La colección del autor (Mario policy collection) podría contener políticas equivalentes para otros niveles, pero no se detallan sus métricas ni características en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level3-3 | no disponible | no aplica | 310/310 clears en panel propio | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para el nivel 3-3 de Super Mario Bros. NES; no generaliza a otros niveles, juegos ni tareas.
- Dependencia de una ROM externa: el usuario debe aportar su propia ROM de Super Mario Bros. NES; el repositorio no la incluye y su uso queda sujeto a la legalidad de la copia.
- Licencia no declarada: no se especifican términos de uso comercial ni de redistribución, lo que impide asumir permisos.
- Evaluación limitada: los resultados provienen de un panel fijo del propio autor con una única semilla de entrenamiento; no hay validación independiente ni comparación con baselines publicados.
- Política estocástica: el rendimiento reportado usa acciones muestreadas; el comportamiento en modo determinista no se documenta.
- Sin datos sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje; esos riesgos no aplican en el sentido habitual.
- Ausencia de información sobre la arquitectura exacta de la red, número de parámetros y requisitos de cómputo, lo que dificulta la reproducibilidad completa.
- El archivo de run verificado enlazado es privado, lo que limita la auditoría externa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level3-3
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código de runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo de run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bcdbf72124d81f5d321371eee68ee629ceb8b869/gradlab-297fda69aa9b4f58aca375d741f6be83.tar.zst
