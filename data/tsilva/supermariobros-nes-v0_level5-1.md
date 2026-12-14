# tsilva/SuperMarioBros-Nes-v0_Level5-1

## Resumen

SuperMarioBros-Nes-v0_Level5-1 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) dentro de GradLab, el framework del propio autor (tsilva). No es un modelo de lenguaje ni un transformer generativo: es un agente que controla el mando de la NES para completar el nivel 5-1 de Super Mario Bros. en el entorno `SuperMarioBros-Nes-v0`, partiendo siempre del inicio canónico del nivel.

El interés de esta ficha es distinto al de un LLM: sirve como referencia reproducible de un agente RL con receta, checkpoint y métricas de evaluación publicadas. El autor reporta 178/300 episodios completados (59,3 %) en evaluación independiente estocástica sobre CPU, con 6.758.400 transiciones de entorno y 5.296 despejes acumulados en 23.859 episodios de entrenamiento.

El repositorio es de 0,0 GB, sin descargas ni likes en el momento de la consulta, y la licencia no está declarada. La relevancia es, por tanto, la de un artefacto de investigación reproducible dentro del ecosistema GradLab, no la de un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de aprendizaje por refuerzo (PPO); arquitectura de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab), junto con `model.json` y `recipe.yaml` |
| Entorno | `SuperMarioBros-Nes-v0`, nivel 5-1 |
| Algoritmo | PPO |
| Transiciones de entrenamiento | 6.758.400 |
| Checkpoint | `checkpoint-6758400-fd3e845f26dc2e0b` |
| Semilla de entrenamiento | 12 |
| Libreria | gradlab |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal de la política; solo indica que se entrenó desde cero con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`. El bundle de pesos incluye la política (`model.zip`), metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite reproducir el entrenamiento con el framework del autor.

El entrenamiento se realizó en una única ejecución con semilla 12, identificada como `gradlab-f52c27c6655dcb4ef033b4fafca3c44a`, que produjo el checkpoint `checkpoint-6758400-fd3e845f26dc2e0b`. Se acumularon 6.758.400 transiciones de entorno y 5.296 despejes sobre 23.859 episodios. En los últimos 100 episodios de entrenamiento el agente completó 80. No se documentan detalles sobre función de recompensa, hiperparámetros de PPO ni composición del currículo en la información disponible.

## Capacidades

- Control de un agente sobre el emulador NES en el nivel 5-1 de Super Mario Bros., partiendo del inicio canónico.
- Política estocástica: la evaluación independiente se realizó con acciones muestreadas, no deterministas.
- Ejecución en CPU para la evaluación, según la model card.
- Reproducibilidad: la receta (`recipe.yaml`) y los metadatos del checkpoint permiten repetir el entrenamiento en GradLab.
- Reproducción interactiva mediante el comando `gradlab play` con una ROM propia.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión ni audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos RL: sirve como referencia de una receta PPO completa (receta, checkpoint y métricas) para comparar contra nuevas ejecuciones en GradLab.
- Docencia de aprendizaje por refuerzo: el entorno de Super Mario Bros. y las métricas publicadas permiten ilustrar el bucle entrenamiento-evaluación con un caso concreto y verificable.
- Evaluación de estabilidad de políticas: los despejes por semilla base (58/100, 64/100 y 56/100) permiten estudiar la varianza entre semillas de evaluación.
- Benchmark de infraestructura: las 6.758.400 transiciones y el tiempo de evaluación en CPU sirven para calibrar pipelines de entrenamiento RL.
- Investigación en generalización dentro de un nivel: al partir siempre del inicio canónico, el agente es útil para estudiar consistencia de la política en un único escenario.
- Base para fine-tuning o currículos: el checkpoint puede servir como punto de partida para experimentos con niveles adicionales o variaciones del entorno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Despejes en los últimos 100 episodios de entrenamiento | 80 / 100 |
| Despejes acumulados en entrenamiento | 5.296 / 23.859 |
| Transiciones de entorno | 6.758.400 |
| Despejes en evaluación independiente | 178 / 300 (59,3 %) |
| Semilla base 20000 | 58 / 100 |
| Semilla base 30000 | 64 / 100 |
| Semilla base 40000 | 56 / 100 |

No se han publicado resultados de benchmarks comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: la evaluación independiente se ejecutó en CPU con acciones estocásticas.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que el checkpoint es de pequeño tamaño.
- GPU recomendadas: no aplica para inferencia; el cuello de botella es el emulador NES, no el cómputo de la red.
- Cabe en cualquier equipo de consumo; no requiere GPU dedicada.
- Despliegue: exclusivamente mediante GradLab (`gradlab play`), con una ROM de Super Mario Bros. NES propia y compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes RL comparables sobre `SuperMarioBros-Nes-v0` ni métricas de terceros.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; el repositorio no incluye la ROM.
- El agente está especializado en un único nivel (5-1) y parte siempre del inicio canónico; no se documenta generalización a otros niveles.
- La evaluación es estocástica y con una sola ejecución de entrenamiento (semilla 12), por lo que la varianza entre ejecuciones no está caracterizada.
- El rendimiento cae de 80/100 en entrenamiento a 59,3 % en evaluación independiente, lo que indica una brecha entre ambos regímenes.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá del propio entorno.
- Dependencia del framework GradLab y de su versión concreta para reproducir el comportamiento.
- Sin descargas ni validación externa en el momento de la consulta; el artefacto es de autor único.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-1
- Informe de entrenamiento: https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level5-1--2026-11-16
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/07229049cd2fea5a0e59b3e193130dcd4fb746b4/gradlab-f52c27c6655dcb4ef033b4fafca3c44a.tar.zst
- Colección Mario: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
