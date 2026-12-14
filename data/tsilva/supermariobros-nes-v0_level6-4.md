# tsilva/SuperMarioBros-Nes-v0_Level6-4

## Resumen

SuperMarioBros-Nes-v0_Level6-4 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) para completar el nivel 6-4 de Super Mario Bros. en el entorno `SuperMarioBros-Nes-v0`. Lo desarrolla el autor tsilva dentro del marco de trabajo GradLab, una librería propia de experimentación en RL. No es un modelo de lenguaje: es un agente que recibe observaciones visuales del emulador NES y emite acciones de control del mando.

El modelo resuelve un problema acotado y verificable: superar un nivel concreto del juego desde el punto de inicio canónico. Según la model card, la política alcanza un 100 % de clears en las últimas 100 episodias de entrenamiento y un 96,3 % (289/300) en evaluación independiente con acciones estocásticas, tras 4.562.944 transiciones de entorno. El checkpoint publicado corresponde al run `gradlab-46310e7b3fc6c69484249b5bf5e8c9bb`.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de un pipeline PPO completo (entrenamiento, evaluación congelada y bundle de artefactos) para un nivel difícil de Super Mario Bros. No aporta capacidades de propósito general ni compite con modelos fundacionales; su interés está en la comunidad de RL y en quienes estudian recetas de entrenamiento estables en entornos discretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal entrenada con PPO; la model card no detalla la topología de la red) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab con política, `model.json` y `recipe.yaml`) |

## Arquitectura y entrenamiento

La política se entrena con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, partiendo de cero y con el nivel 6-4 como objetivo. La model card no especifica la arquitectura de la red (capas, tipo de extractor visual ni tamaño), por lo que ese dato debe considerarse no disponible. El entrenamiento se realizó en un único run con semilla `12`, acumulando 4.562.944 transiciones de entorno y un total de 3.565 clears sobre 16.908 episodios contabilizados.

La evaluación se realizó con el checkpoint congelado, el entorno de evaluación de nivel 6-4 registrado y acciones estocásticas en CPU, con tres semillas base (`20000`, `30000`, `40000`) de 100 episodios cada una. El bundle publicado incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que facilita la reproducibilidad. No se documentan innovaciones técnicas adicionales como decodificación especulativa ni mecanismos de atención especiales.

## Capacidades

- Control de agente en el entorno `SuperMarioBros-Nes-v0`: emite acciones del mando a partir de observaciones del emulador.
- Resolución del nivel 6-4 desde el inicio canónico con alta tasa de éxito (96,3 % en evaluación independiente).
- Política estocástica: la evaluación se realizó con muestreo de acciones, no con política determinista.
- Reproducibilidad: el bundle incluye receta y metadatos del checkpoint.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.
- No es un agente general: está especializado en un único nivel y un único entorno.

## Casos de uso

- Reproducción de experimentos de RL: sirve como referencia para validar un pipeline PPO en GradLab con una receta y un checkpoint publicados, comparando curvas de entrenamiento y tasas de clear.
- Estudio de estabilidad de PPO: el historial de 3.565 clears sobre 16.908 episodios permite analizar la varianza del aprendizaje en un entorno discreto con recompensas dispersas.
- Benchmark de recetas de RL: puede usarse como línea base para comparar nuevas recetas de entrenamiento sobre el mismo nivel 6-4 y el mismo entorno.
- Docencia y divulgación: ejemplo concreto y verificable de agente que resuelve una tarea de control secuencial compleja, útil en cursos de aprendizaje por refuerzo.
- Evaluación de robustez: las tres semillas base de evaluación permiten medir la sensibilidad del agente a condiciones iniciales estocásticas.
- Integración en herramientas de análisis: el bundle (`model.zip`, `model.json`, `recipe.yaml`) se puede cargar con GradLab para inspeccionar la política y reproducir la evaluación en CPU.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Clears en las últimas 100 episodios de entrenamiento | 100 / 100 |
| Clears acumulados en entrenamiento | 3.565 / 16.908 |
| Transiciones de entorno | 4.562.944 |
| Clears en evaluación independiente | 289 / 300 (96,3 %) |
| Clears por semilla base `20000` | 93 / 100 |
| Clears por semilla base `30000` | 99 / 100 |
| Clears por semilla base `40000` | 97 / 100 |

No se han publicado resultados de benchmarks comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no documenta el tamaño de la red ni el consumo de memoria.
- GPU recomendadas: no disponible; la evaluación se realizó en CPU con acciones estocásticas.
- Compatibilidad con GPU de consumo: no confirmada; al no conocerse el tamaño de la política, no se puede garantizar que quepa en una GPU consumer concreta.
- Despliegue: GradLab, mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-4' --rom-path /path/to/SuperMarioBros.nes`. Requiere una ROM de Super Mario Bros. NES válida aportada por el usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de RL comparables en el mismo entorno ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para el nivel 6-4 de `SuperMarioBros-Nes-v0` y no se espera que generalice a otros niveles ni a otros entornos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del checkpoint.
- Dependencia de la ROM: el uso requiere aportar una ROM de Super Mario Bros. NES compatible, cuya posesión y uso pueden estar sujetos a restricciones legales según la jurisdicción.
- Arquitectura no documentada: al no conocerse la topología de la red ni el número de parámetros, es difícil estimar requisitos de cómputo o memoria en producción.
- Tasa de fallo no nula: el 3,7 % de episodios de evaluación no se completaron, por lo que no es un agente determinista ni infalible.
- Sin datos de sesgos ni de alucinación: no aplica en el sentido de los LLM, pero tampoco se documentan análisis de robustez frente a variaciones del entorno.
- Artefacto de archivo privado: el archivo verificado del run se enlaza como repositorio privado en Hugging Face, lo que puede limitar la verificación externa completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-4
- Informe de entrenamiento: https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level6-4--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo verificado del run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/81d8ff2fdda550f3a300769213bb84146f6a628c/gradlab-46310e7b3fc6c69484249b5bf5e8c9bb.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
