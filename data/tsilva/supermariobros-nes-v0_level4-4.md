# tsilva/SuperMarioBros-Nes-v0_Level4-4

## Resumen

SuperMarioBros-Nes-v0_Level4-4 es una política de aprendizaje por refuerzo (RL) entrenada desde cero con la librería GradLab para resolver el nivel 4-4 de Super Mario Bros. en NES. Desarrollada por el usuario tsilva, la política combina PPO con self-imitation learning (SIL), usa frames agrupados (pooled frames) y muestrea retardos iniciales uniformes entre 0 y 30 frames del emulador para robustecer el arranque del episodio.

El modelo no es un modelo de lenguaje ni una red neuronal de propósito general: es un paquete de pesos de un agente RL que consume observaciones del emulador y produce acciones del mando de NES. Su entrenamiento acumuló 8.388.608 transiciones y el repositorio ocupa aproximadamente 0,1 GB, incluyendo la política (`model.zip`), su manifiesto, la receta ejecutada y un vídeo de previsualización.

Es relevante ahora como ejemplo documentado de una política RL reproducible con trazabilidad completa (semilla, run, checkpoint y receta) y con una evaluación explícita que reporta 0 aciertos en 310 episodios, lo que sirve como referencia negativa honesta sobre un nivelParticularmente exigente (castillo con laberintos y saltos precisos) y sobre la dificultad de entrenar RL desde cero en un nivel tan complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + self-imitation learning; detalles de red no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (agente RL sobre observaciones del emulador; frames agrupados; retardos iniciales de 0 a 30 frames del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política empaquetada dentro de un bundle con `model.json`, `recipe.yaml` y `replay.mp4`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, activaciones, tamaño de entrada o número de parámetros). Sí especifica el método de entrenamiento: PPO con self-imitation learning, entrenado desde cero sobre el nivel 4-4 de Super Mario Bros. NES. Las observaciones se procesan como frames agrupados ("pooled frames") y el entorno muestrea retardos iniciales (delays) de forma uniforme entre 0 y 30 frames del emulador, una técnica para evitar que la política sobreajuste al estado inicial canónico del nivel.

El entrenamiento consumió 8.388.608 transiciones. La procedencia está documentada con la semilla 4401, el run `gradlab-c2f8a37f8f30f725b3226e471999c0f4` y el checkpoint `checkpoint-8388608-2b9801c10a6f7b4c`. No se reporta información sobre composición del dataset (procedente de interacción con el emulador, presumiblemente) ni sobre técnicas adicionales como decodificación especulativa o attention lineal, que en cualquier caso no resultan aplicables a un agente RL de este tipo.

## Capacidades

- Control de un agente sobre el entorno Super Mario Bros. NES en el nivel 4-4 mediante acciones del mando.
- Inferencia estocástica de política (la evaluación usa muestreo estocástico, no política codiciosa).
- Manejo de retardos iniciales aleatorios de 0 a 30 frames del emulador, lo que hace que la política sea (teóricamente) robusta frente a posiciones iniciales no canónicas.
- Procesamiento de observaciones basadas en frames agrupados.
- Reproducibilidad mediante bundle que incluye política, manifiesto, receta e vídeo de previsualización.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, herramientas, agentes conversacionales, visión generalista ni multilingüismo; el alcance es exclusivamente el entorno de juego mencionado.
- No hay soporte documentado de tool calling, function calling ni modos de razonamiento (thinking).

## Casos de uso

- Reproducción de experimentos RL: el bundle incluye `recipe.yaml`, manifiesto y trazabilidad de semilla y checkpoint, lo que permite reproducir exactamente el run para estudiar la curva de aprendizaje de PPO+SIL en un nivel difícil.
- Comparación de métodos RL: sirve como baseline documentado con resultados explícitos (0/310 aciertos) frente a otros algoritmos (DQN, A2C, SAC, Dreamer, etc.) sobre el mismo nivel 4-4.
- Estudio de fallos en RL desde cero: la evaluación en 310 episodios con retardos iniciales controlados permite analizar modos de fallo (atascos, muertes tempranas) y diseñar mecanismos de exploración o currículo.
- Investigación sobre self-imitation learning: cuantificar la contribución de SIL frente a PPO puro en un entorno de alto coste de recompensa escasa, usando las métricas publicadas como referencia.
- Entrenamiento de agentes por lotes: el tamaño del repositorio (0,1 GB) y la existencia de una colección de políticas (`policies-supermariobros-nes-v0`) sugieren uso como punto de partida para ajuste fino (fine-tuning) o continuación de entrenamiento en el mismo nivel.
- Docencia y demostraciones sobre RL: el vídeo `replay.mp4` y la documentación de métricas (aclaraciones, retardos iniciales, desviación estándar por semilla) facilitan explicar cómo se evalúa rigurosamente una política RL, incluidos los casos de fracaso total.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación del checkpoint seleccionado:

| Metrica | Valor |
|---|---:|
| Aciertos en el panel de evaluacion | 0/310 (0,0 % ± 0,0 pp) |
| Aciertos con retardo inicial cero | 0/10 |
| Pasos de politica por acierto | No hay aciertos |
| Transiciones de entrenamiento | 8.388.608 |

Notas relevantes: la evaluación se realizó con política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 frames (31 valores × 10 = 310 episodios). La selección del checkpoint se hizo por número de aciertos y, en caso de empate, por el checkpoint más temprano. Los valores ± son desviaciones estándar muestrales entre diez semillas de acción. No se usó conjunto de validación independiente. No hay benchmarks de MMLU, HumanEval, GSM8K ni equivalentes, por no ser aplicables.

## Requisitos de hardware

- El bundle completo ocupa 0,1 GB, por lo que cabe sin problemas en cualquier GPU consumer con 2 GB o más de VRAM, y presumiblemente incluso en CPU.
- GPU recomendadas: no hay requisitos documentados; cualquier GPU moderna (RTX 3060 o superior, A100, H100) ejecutará la inferencia con holgura. El cuello de botella real es el emulador de NES, no la red.
- Cabe en consumer GPU: sí, en cualquier modelo con >2 GB de VRAM, y muy probablemente solo en CPU.
- Opciones de despliegue: la única vía documentada es GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-4'`), que requiere una ROM de Super Mario Bros. NES obtenida legalmente.
- Latencia y throughput estimados: no disponible. Al ser un agente RL sobre emulador, la métrica relevante seria pasos por segundo del emulador, no documentada. Entrenamiento de 8.388.608 transiciones en el run reportado; tiempo total de entrenamiento no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Nivel | Contexto / observacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level4-4 (este) | Politica RL PPO+SIL | Super Mario Bros NES 4-4 | Frames agrupados + retardos 0-30 | 0/310 aciertos | no disponible | Hugging Face (repo) |
| Otras politicas de la coleccion tsilva | Politica RL | Otros niveles de Super Mario Bros NES | no disponible | no disponible | no disponible | Hugging Face (coleccion) |
| Referencias de RL en Super Mario Bros (p. ej. OpenAI Retro / baselines) | RL clasico | World 1-1 tipicamente | Frames RGB | no disponible en la informacion | dependiente del repo | Repos publicos de investigacion |

No hay modelos comparables directos publicados con datos de rendimiento en el mismo nivel 4-4 dentro de la informacion proporcionada; el resto de comparaciones se deja como no disponible.

## Limitaciones y advertencias

- Rendimiento nulo: la evaluación no registra un solo acierto en 310 episodios, por lo que el modelo no es utilizable para completar el nivel 4-4. Es un resultado de referencia, no un agente competente.
- Sesgo de evaluación: no existe holdout independiente; la selección de checkpoint se hizo sobre el mismo panel de evaluación, lo que invalida cualquier lectura optimista de las métricas.
- Requisito legal: para usar el modelo es necesario disponer de una ROM de Super Mario Bros. NES obtenida legalmente; el bundle no incluye la ROM y su uso sin copia legítima es ilegal.
- Licencia no disponible: no se especifica licencia, por lo que no puede asumirse ningún permiso de uso comercial, redistribución o modificación.
- Dependencia de la librería: la política está empaquetada en formato GradLab (`model.zip` + `model.json` + `recipe.yaml`), sin soporte documentado en vLLM, llama.cpp, Ollama o TGI, que no son aplicables.
- Alcance limitado: no es un modelo de lenguaje ni generalista; no tiene capacidades de texto, código, visión, audio ni tool calling.
- Robustez no demostrada: aunque se entrenó con retardos iniciales de 0 a 30 frames, no hay evidencia de que esa técnica haya producido robustez, dado que tampoco logra aciertos con retardo cero.
- Reproducibilidad dependiente de la ROM y del emulador: pequeñas diferencias en la ROM o en la versión del emulador pueden alterar el comportamiento de la política, sin que se haya caracterizado sensibilidad en la documentación.
- Las etiquetas de evaluación (por ejemplo "± valores") corresponden a desviaciones estándar muestrales entre diez semillas de acción; con 0 aciertos, las desviaciones son trivialmente cero y no informan sobre variabilidad real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-4
- Librería GradLab: https://github.com/tsilva/gradlab
- Runtime de entrenamiento (commit): https://github.com/tsilva/gradlab/tree/70266f9a1008a725df3170ef8901a44b6316397d
- Archivo privado verificado del run: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/460f74de47177fcc3b648e4be199a8c7cabe3dbe/gradlab-c2f8a37f8f30f725b3226e471999c0f4.tar.zst
- Coleccion de politicas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
