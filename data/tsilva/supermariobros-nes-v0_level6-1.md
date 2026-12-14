# tsilva/SuperMarioBros-Nes-v0_Level6-1

## Resumen

SuperMarioBros-Nes-v0_Level6-1 es una política de aprendizaje por refuerzo entrenada desde cero para superar el nivel 6-1 del entorno `SuperMarioBros-Nes-v0`, una tarea de control desde píxeles sobre el emulador de NES. No se trata de un modelo de lenguaje: es un agente que recibe observaciones visuales del juego y emite acciones de control del mando, entrenado con PPO (Proximal Policy Optimization) combinado con SIL (Self-Imitation Learning) dentro del framework GradLab, desarrollado por el autor tsilva.

El modelo resuelve un problema muy acotado: completar de forma fiable un único nivel de Super Mario Bros. partiendo siempre del inicio canónico del nivel 6-1. Según la model card, la política alcanza 90/100 episodios completados en los últimos 100 episodios de entrenamiento y 241/300 (80,3%) en evaluación independiente con acciones estocásticas sobre CPU, lo que la convierte en un artefacto útil para reproducir recetas de RL y para comparar algoritmos en entornos discretos con recompensa dispersa.

Es relevante ahora como ejemplo de política especializada y reproducible: el bundle incluye la política (`model.zip`), metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite auditar el entrenamiento. No hay datos públicos de arquitectura de red, número de parámetros ni longitud de contexto, por lo que las especificaciones de tipo transformer no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL; red neuronal no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones por frame del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control sobre píxeles) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (pesos de política), `model.json` (metadatos), `recipe.yaml` (receta) |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal (capas, canales, función de activación ni codificador visual). Lo que sí especifica es el procedimiento de entrenamiento: PPO combinado con SIL (Self-Imitation Learning), ejecutado en GradLab sobre el entorno `SuperMarioBros-Nes-v0`. El entrenamiento partió de cero, sin inicialización desde otro checkpoint, y cada episodio contabilizado comenzó en el inicio canónico del nivel 6-1.

Los datos de entrenamiento son las transiciones del propio entorno: 9.465.856 transiciones en total, con 7.995 episodios completados de 20.951 acumulados a lo largo del run. El run identificado es `gradlab-556c8169fd1e7652fb3c1e8b472a3453`, que produjo el checkpoint `checkpoint-9465856-e51ad7fb23313128` con semilla de entrenamiento `1801`. La evaluación independiente se realizó con el checkpoint congelado, el entorno de evaluación registrado para el nivel 6-1 y acciones estocásticas en CPU, con 100 episodios por semilla base (`20000`, `30000`, `40000`).

## Capacidades

- Control de juego en tiempo real: emite acciones del mando de NES a partir de observaciones de píxeles del entorno `SuperMarioBros-Nes-v0`.
- Superación fiable del nivel 6-1 desde el inicio canónico: 90/100 en los últimos 100 episodios de entrenamiento y 241/300 (80,3%) en evaluación independiente.
- Generalización limitada a variaciones de semilla de entorno: 80/100, 73/100 y 88/100 según la semilla base de evaluación.
- Reproducibilidad: el bundle incluye la receta ejecutada y los metadatos del checkpoint, lo que permite repetir el entrenamiento y la evaluación.
- Ejecución en CPU: la evaluación independiente se realizó en CPU con acciones estocásticas, sin requisito de GPU documentado.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento explícito; es una política especializada de un solo entorno y un solo nivel.
- No es un modelo de propósito general: no genera texto, código ni matemáticas.

## Casos de uso

- Reproducción de recetas de RL: ejecutar `gradlab play` con el checkpoint publicado y un ROM propio para verificar los resultados reportados y estudiar la receta PPO + SIL en un entorno con recompensa dispersa.
- Comparación de algoritmos: usar esta política como línea base cuantificada (80,3% de clears en evaluación) frente a otras variantes de PPO, SIL o métodos de exploración en el mismo nivel.
- Investigación en recompensa dispersa: analizar cómo PPO + SIL logra 7.995 clears acumulados en 9,4 millones de transiciones, un régimen útil para estudiar estabilidad y curvas de aprendizaje.
- Docencia y demostraciones: mostrar un agente entrenado desde cero que completa un nivel concreto de NES, con métricas de evaluación por semilla y trazabilidad del run.
- Auditoría de artefactos de RL: inspeccionar `model.json` y `recipe.yaml` para verificar hiperparámetros, semilla y configuración del entorno antes de reutilizar la receta.
- Pruebas de infraestructura de entrenamiento: validar pipelines de GradLab, emuladores de NES y entornos de evaluación con un checkpoint con resultados conocidos y reproducibles.
- Evaluación de robustez estocástica: repetir la evaluación con distintas semillas base para medir la varianza del rendimiento (73 a 88 clears por cada 100 episodios).

## Benchmarks y rendimiento

Los únicos datos publicados son métricas del propio entorno, no benchmarks estándar de modelos de lenguaje.

| Metrica | Valor |
|---|---|
| Clears en los últimos 100 episodios de entrenamiento | 90 / 100 |
| Clears acumulados en entrenamiento | 7.995 / 20.951 |
| Transiciones de entorno | 9.465.856 |
| Clears en evaluación independiente | 241 / 300 (80,3%) |
| Clears por semilla base `20000` | 80 / 100 |
| Clears por semilla base `30000` | 73 / 100 |
| Clears por semilla base `40000` | 88 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otras políticas en el mismo nivel.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la evaluación independiente se ejecutó en CPU.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU para inferencia.
- Compatibilidad con GPU de consumo: no confirmada; al ejecutarse en CPU, no depende de VRAM de GPU.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-1' --rom-path /path/to/SuperMarioBros.nes`, con un ROM de Super Mario Bros. NES propio y compatible.
- Latencia y throughput: no disponibles.
- Requisito adicional: el usuario debe aportar su propio ROM del juego; el modelo no incluye el ROM.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo autor, del mismo entorno ni de la misma colección con métricas publicadas. La colección `tsilva/gradlab-supermariobros-nes-v0` existe, pero no se detallan en la información disponible los resultados de sus otros niveles.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para el nivel 6-1 desde el inicio canónico; no se documenta comportamiento en otros niveles, en posiciones intermedias ni con modificaciones del entorno.
- Varianza entre semillas: el rendimiento en evaluación oscila entre 73/100 y 88/100 según la semilla base, lo que indica sensibilidad al entorno estocástico.
- Dependencia de un ROM externo: el modelo no incluye el ROM de Super Mario Bros. NES; sin un ROM compatible y legalmente obtenido, no se puede ejecutar.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contacto con el autor.
- Sin datos de arquitectura ni de parámetros: no es posible estimar coste computacional de inferencia ni de reentrenamiento a partir de la model card.
- Riesgo de sobreajuste al entorno de entrenamiento: las métricas de entrenamiento (90/100) superan a las de evaluación independiente (80,3%), una brecha coherente con sobreajuste o con diferencias de estocasticidad.
- Sin capacidades de lenguaje, visión general ni tool calling: no debe evaluarse con criterios de modelos generativos.
- Repositorio de 0,0 GB: el tamaño real del bundle no se refleja en el campo de tamaño del repo, lo que impide estimar los requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-1
- Informe de entrenamiento (nivel 6-1, 2026-11-19): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level6-1--2026-11-19
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo verificado del run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/65ddf0653c171d8cc3a7c7e086f0ccd741178e90/gradlab-556c8169fd1e7652fb3c1e8b472a3453.tar.zst
- Colección Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
