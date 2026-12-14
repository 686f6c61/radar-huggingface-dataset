# tsilva/SuperMarioBros-Nes-v0_Level8-3

## Resumen

SuperMarioBros-Nes-v0_Level8-3 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) mediante la librería GradLab, desarrollada por el autor tsilva. El modelo resuelve un problema muy concreto y acotado: completar el nivel 8-3 de Super Mario Bros. de NES partiendo siempre desde el inicio canónico del nivel. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política de control que mapea observaciones del entorno (píxeles del emulador) a acciones del mando de NES.

El checkpoint publicado se entrenó durante 4.612.096 transiciones de entorno en una única ejecución con semilla 12, y reporta una tasa de éxito del 73,3% en evaluación independiente (220 de 300 episodios) con acciones estocásticas. Es relevante como ejemplo reproducible de entrenamiento RL end-to-end sobre un entorno de Atari/NES dentro de un framework propio (GradLab), con artefactos de procedencia (pesos, metadatos de checkpoint y receta ejecutada) empaquetados junto al modelo.

El repositorio es de tamaño 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas. La política se distribuye en formato `model.zip` (bundle de GradLab), no en safetensors ni GGUF, y requiere que el usuario aporte su propia ROM de Super Mario Bros. NES para ejecutarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO); arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab), junto con `model.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

La política se entrenó con PPO (Proximal Policy Optimization) en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, que corresponde a un emulador de NES con observaciones visuales y acciones discretas del mando. El entrenamiento partió desde cero (sin inicialización preentrenada) y se ejecutó en una única corrida con semilla 12, acumulando 4.612.096 transiciones de entorno. El checkpoint publicado corresponde al identificador `checkpoint-4612096-9628934ee3823db9`, producido por la ejecución `gradlab-f789eeefefa8936d790da4590c4b2b37`.

No se detalla en la información disponible la topología exacta de la red (número de capas, canales, tamaño de la representación latente), ni hiperparámetros de PPO (learning rate, clipping, número de epochs por actualización, tamaño de rollout), ni si se aplicaron técnicas auxiliares como reward shaping, curriculum learning o normalización de recompensas. La model card indica que el entrenamiento apunta a un nivel concreto (8-3) desde el inicio canónico, lo que sugiere un régimen de entrenamiento por nivel en lugar de un agente generalista sobre todo el juego.

## Capacidades

- Control de un agente en el entorno `SuperMarioBros-Nes-v0`, nivel 8-3, desde el inicio canónico del nivel.
- Política estocástica: la evaluación independiente se realizó con acciones muestreadas, no deterministas.
- Generalización limitada al nivel entrenado; no se documenta comportamiento en otros niveles.
- Ejecución mediante el comando `gradlab play` con una ROM propia del usuario.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No es un modelo de lenguaje: no genera texto, código, matemáticas ni visión más allá de la observación del emulador.

## Casos de uso

- Reproducción de experimentos RL: sirve como referencia reproducible de una corrida PPO completa, con pesos, metadatos y receta incluidos, para comparar contra nuevas ejecuciones en GradLab.
- Benchmark de algoritmos RL: el nivel 8-3 y la tasa de éxito reportada (73,3%) permiten usarlo como línea base al evaluar variantes de PPO u otros algoritmos en el mismo entorno.
- Estudio de estabilidad de políticas: la diferencia entre clears en entrenamiento (81/100) y evaluación independiente (220/300) es un caso útil para analizar sobreajuste y varianza entre semillas.
- Docencia y divulgación de RL: ejemplo concreto y acotado para explicar PPO, evaluación estocástica y procedencia de artefactos en un entorno visual clásico.
- Pruebas de infraestructura de emulación: validar pipelines de emulación NES, gestión de ROMs y ejecución de políticas en CPU.
- Análisis de generalización entre semillas: los resultados por semilla base (69, 76 y 75 sobre 100) permiten estudiar la variabilidad del rendimiento de una política congelada.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card; no se han publicado comparaciones con otros modelos en la información disponible.

| Metrica | Valor |
|---|---:|
| Clears en los últimos 100 episodios de entrenamiento | 81 / 100 |
| Clears acumulados en entrenamiento | 1.965 / 16.717 |
| Transiciones de entorno | 4.612.096 |
| Clears en evaluación independiente | 220 / 300 (73,3%) |
| Clears por semilla base `20000` | 69 / 100 |
| Clears por semilla base `30000` | 76 / 100 |
| Clears por semilla base `40000` | 75 / 100 |

## Requisitos de hardware

- La evaluación independiente se realizó en CPU, según la model card, por lo que la inferencia no requiere GPU.
- VRAM estimada: no disponible; al ejecutarse en CPU no se documenta uso de memoria de vídeo.
- GPU recomendadas: no aplica para inferencia; para reentrenamiento no se especifican requisitos en la información disponible.
- Cabe en cualquier equipo consumer capaz de ejecutar el emulador de NES y GradLab.
- Opciones de despliegue: `gradlab play` (comando documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras políticas PPO, agentes de Atari/NES ni líneas base de referencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level8-3 | no disponible | no aplica | 73,3% clears en eval (220/300) | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La política está especializada en el nivel 8-3 desde el inicio canónico; no se documenta su comportamiento en otros niveles ni desde estados intermedios.
- El rendimiento reportado proviene de una única corrida de entrenamiento (semilla 12); la varianza entre ejecuciones no está caracterizada.
- La diferencia entre clears en entrenamiento (81/100) y en evaluación independiente (73,3%) sugiere cierta brecha de generalización, aunque el tamaño muestral de evaluación es limitado.
- No se declara licencia, lo que impide asumir permisos de uso comercial o redistribución.
- Requiere que el usuario aporte su propia ROM de Super Mario Bros. NES; la distribución de ROMs puede estar sujeta a restricciones legales según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente del rendimiento reportado.
- No es un modelo de lenguaje: no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K, ni usarse para tareas de texto, código o razonamiento simbólico.
- Los enlaces de procedencia incluyen un archivo de ejecución verificado alojado en un dataset privado, por lo que la verificación externa completa puede no ser posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-3
- Informe de entrenamiento (nivel 8-3): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level8-3--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/2ec88e5373f7a18a07817c47792d2307e8e7adb6/gradlab-f789eeefefa8936d790da4590c4b2b37.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
