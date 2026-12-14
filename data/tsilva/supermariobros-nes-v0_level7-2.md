# tsilva/SuperMarioBros-Nes-v0_Level7-2

## Resumen

SuperMarioBros-Nes-v0_Level7-2 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) y SIL (Self-Imitation Learning) en el framework GradLab, desarrollado por el usuario tsilva. No se trata de un modelo de lenguaje: es un agente que juega al nivel 7-2 de Super Mario Bros. de NES desde el inicio canónico del nivel, con el objetivo de completarlo de forma consistente.

El modelo resuelve una tarea concreta de control secuencial en un entorno de videojuego con recompensas escasas y horizonte largo. Según la model card, la política alcanza 95/100 niveles completados en las últimas 100 episodios de entrenamiento y 274/300 (91,3%) en evaluación independiente con acciones estocásticas sobre CPU, partiendo de un checkpoint congelado.

Es relevante como ejemplo reproducible de receta de RL para un nivel específico: el paquete incluye la política (`model.zip`), metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), con trazabilidad de la ejecución (7.434.240 transiciones de entorno, semilla 1801). No hay información sobre arquitectura de red, parámetros ni idiomas, ya que no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + SIL; la model card no detalla la red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones del entorno, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política), `model.json` (metadatos del checkpoint), `recipe.yaml` (receta ejecutada) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura de la red neuronal (capas, tipo de encoder visual, tamaño). Lo que sí documenta es el procedimiento de entrenamiento: PPO combinado con SIL, entrenado desde cero en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, con cada episodio contado comenzando en el inicio canónico del nivel 7-2. La ejecución de referencia es `gradlab-b5eea8d6531ee188a5e8a5785f7872a5`, con semilla `1801`, que produjo el checkpoint `checkpoint-7434240-c10f70e9d693fa3c` tras 7.434.240 transiciones de entorno.

El resultado de entrenamiento reportado es de 5.458 niveles completados sobre 13.484 episodios acumulados, y 95/100 en los últimos 100 episodios de entrenamiento. La innovación destacable no es algorítmica en sentido amplio, sino de receta y reproducibilidad: el bundle incluye la receta ejecutada y los metadatos, y la evaluación independiente se realizó con el checkpoint congelado, el entorno de evaluación registrado para el nivel 7-2 y acciones estocásticas en CPU, con 100 episodios por semilla base.

## Capacidades

- Control de un agente en Super Mario Bros. NES, nivel 7-2, desde el inicio canónico del nivel.
- Completar el nivel con alta consistencia: 91,3% en evaluación independiente (274/300) y 95/100 en los últimos 100 episodios de entrenamiento.
- Política estocástica: la evaluación independiente se realizó con acciones muestreadas, no deterministas.
- Ejecución en CPU para la evaluación, según la model card.
- Reproducibilidad: incluye política, metadatos del checkpoint y receta ejecutada.
- No soporta tool calling, function calling, agentes multi-paso genéricos, multilingüismo, visión general, audio ni modo de razonamiento textual; es un agente específico de un entorno.

## Casos de uso

- Reproducción de resultados de RL: cargar el checkpoint con `gradlab play` y verificar la tasa de completado del nivel 7-2 sobre el ROM propio, comparando con el 91,3% reportado en evaluación independiente.
- Línea base para recetas por nivel: usar esta política como referencia al entrenar otros niveles de Super Mario Bros. NES con la misma receta PPO + SIL de GradLab.
- Estudio de estabilidad de políticas: analizar la diferencia entre el 95/100 en entrenamiento y el 91,3% en evaluación con acciones estocásticas para medir sobreajuste al entorno de entrenamiento.
- Docencia en aprendizaje por refuerzo: ejemplo concreto de recompensa escasa y horizonte largo, con métricas de clears acumulados (5.458/13.484) y transiciones (7.434.240) para discutir eficiencia de muestras.
- Evaluación de infraestructura de RL: al ejecutarse en CPU con acciones estocásticas, sirve para validar pipelines de evaluación sin GPU.
- Auditoría de reproducibilidad: el bundle con `model.zip`, `model.json` y `recipe.yaml` permite reconstruir la ejecución y contrastar el checkpoint contra el archivo de la ejecución verificada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de la propia tarea, no benchmarks estándar de modelos de lenguaje:

| Metrica | Valor |
|---|---|
| Niveles completados en los últimos 100 episodios de entrenamiento | 95 / 100 |
| Niveles completados acumulados en entrenamiento | 5.458 / 13.484 |
| Transiciones de entorno | 7.434.240 |
| Evaluación independiente (acciones estocásticas, CPU) | 274 / 300 (91,3%) |
| Evaluación por semilla base `20000` | 93 / 100 |
| Evaluación por semilla base `30000` | 90 / 100 |
| Evaluación por semilla base `40000` | 91 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no procede aplicarlos a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card indica evaluación en CPU, lo que sugiere que la inferencia no requiere GPU.
- GPU recomendadas: no disponible; no se documenta ningún requisito de GPU.
- Cabe en GPU de consumo: previsiblemente sí, al ejecutarse en CPU, pero no hay datos de tamaño del modelo que lo confirmen.
- Despliegue: GradLab, mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-2' --rom-path /path/to/SuperMarioBros.nes`. Requiere instalar GradLab y aportar un ROM de Super Mario Bros. NES compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo autor o de terceros con métricas equivalentes para el nivel 7-2 de Super Mario Bros. NES.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada para un único nivel (7-2) y un único juego; no generaliza a otros niveles ni entornos sin reentrenamiento.
- Dependencia de un ROM externo: el usuario debe aportar su propio ROM de Super Mario Bros. NES; el modelo no incluye el juego.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin garantías legales explícitas.
- Idiomas no aplicables: no es un modelo de lenguaje, por lo que no tiene capacidades multilingües.
- Brecha entrenamiento/evaluación: 95/100 en los últimos episodios de entrenamiento frente a 91,3% en evaluación independiente; conviene usar la cifra de evaluación como referencia realista.
- Variabilidad por semilla: los resultados de evaluación oscilan entre 90/100 y 93/100 según la semilla base, lo que indica cierta varianza en el rendimiento.
- Sin datos de arquitectura ni parámetros: no es posible estimar coste de cómputo, tamaño del modelo ni requisitos de memoria a partir de la información disponible.
- Repositorio de 0,0 GB y sin descargas ni likes: el artefacto parece recién publicado y sin validación comunitaria independiente.
- Riesgo de alucinación no aplicable; el riesgo relevante es el fallo de la política en episodios concretos (aproximadamente 1 de cada 11 en evaluación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-2
- Informe de entrenamiento (nivel 7-2, 2026-11-18): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level7-2--2026-11-18
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/81d8ff2fdda550f3a300769213bb84146f6a628c/gradlab-b5eea8d6531ee188a5e8a5785f7872a5.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
