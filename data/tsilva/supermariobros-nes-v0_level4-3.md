# tsilva/SuperMarioBros-Nes-v0_Level4-3

## Resumen

SuperMarioBros-Nes-v0_Level4-3 es una política de aprendizaje por refuerzo entrenada para completar el nivel 4-3 de Super Mario Bros. (versión NES) en el entorno `SuperMarioBros-Nes-v0`. No es un modelo de lenguaje ni un sistema generativo: se trata de un agente que mapea observaciones del juego a acciones de control, entrenado desde cero con los algoritmos PPO (Proximal Policy Optimization) y SIL (Self-Imitation Learning) dentro del framework GradLab, desarrollado por el autor tsilva.

El modelo resuelve un problema acotado y verificable: superar un nivel concreto del juego con una tasa de éxito medida y reproducible. Según la model card, la política publicada completa el nivel en 95 de las últimas 100 episodios de entrenamiento y en 263 de 300 episodios de evaluación independiente (87,7 %), ejecutada de forma estocástica sobre CPU con el checkpoint congelado.

Su relevancia es la de un artefacto de referencia para investigación en RL aplicado a videojuegos: incluye procedencia completa (run ID, checkpoint ID, receta ejecutada), métricas de evaluación por semilla y un comando reproducible para ejecutarlo. No se dispone de información sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + SIL en GradLab) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente sobre Super Mario Bros. NES) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política) junto con `model.json` (metadatos del checkpoint) y `recipe.yaml` (receta ejecutada) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal de la política (capas, tamaño de la representación, tipo de encoder visual). Lo que sí se documenta es el procedimiento de entrenamiento: PPO combinado con Self-Imitation Learning, ejecutado en GradLab con la semilla `1801`, un total de 4.026.368 transiciones de entorno y 14.030 episodios acumulados, de los cuales 4.715 terminaron en nivel completado.

El checkpoint publicado corresponde al identificador `checkpoint-4026368-913fca5dc0058a80`, producido por el run `gradlab-4eceefbc750b437f6b4d26e5c6076d1d`. Cada episodio contabilizado parte del inicio canónico del nivel 4-3, lo que hace que las métricas de éxito sean comparables entre ejecuciones. La evaluación independiente se realizó con el checkpoint congelado, el entorno de evaluación registrado para el nivel 4-3 y acciones estocásticas sobre CPU, con tres semillas base de 100 episodios cada una.

## Capacidades

- Control de un agente sobre el entorno `SuperMarioBros-Nes-v0`, nivel 4-3, desde el inicio canónico.
- Completar el nivel con una tasa de éxito del 95 % en las últimas 100 episodios de entrenamiento y del 87,7 % en evaluación independiente (263/300).
- Ejecución estocástica reproducible mediante semillas base documentadas (`20000`, `30000`, `40000`).
- Reproducción del entrenamiento a partir de la receta incluida (`recipe.yaml`) y los metadatos del checkpoint.
- Reproducción de la política con el comando `gradlab play` sobre una ROM propia.
- No soporta tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües ni modos de pensamiento: es un agente de RL específico de tarea.

## Casos de uso

- Reproducción de resultados en RL: sirve como referencia verificable para comparar implementaciones de PPO + SIL en GradLab, gracias a la semilla, el run ID y las métricas por semilla publicadas.
- Evaluación de entornos de RL: permite validar que la integración de `SuperMarioBros-Nes-v0` funciona correctamente antes de lanzar entrenamientos propios, usando un checkpoint con tasa de éxito conocida.
- Estudio de Self-Imitation Learning: el par PPO + SIL con receta incluida permite aislar el efecto de SIL frente a PPO puro sobre el mismo nivel y semilla.
- Análisis de robustez estocástica: las tres semillas de evaluación (91/100, 86/100, 86/100) ofrecen una línea base para medir varianza entre ejecuciones.
- Docencia y demostraciones: el comando `gradlab play` permite mostrar un agente entrenado resolviendo un nivel concreto en una sesión práctica.
- Punto de partida para fine-tuning: el checkpoint puede usarse como inicialización para niveles o variantes cercanas, aunque la model card no documenta transferencia entre niveles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Nivel completado en los últimos 100 episodios de entrenamiento | 95 / 100 |
| Nivel completado acumulado en entrenamiento | 4.715 / 14.030 |
| Transiciones de entorno | 4.026.368 |
| Evaluación independiente | 263 / 300 (87,7 %) |
| Evaluación por semilla base `20000` | 91 / 100 |
| Evaluación por semilla base `30000` | 86 / 100 |
| Evaluación por semilla base `40000` | 86 / 100 |

No se han publicado resultados comparativos frente a otros agentes en la información disponible.

## Requisitos de hardware

- Inferencia sobre CPU: la evaluación independiente documentada se ejecutó con acciones estocásticas en CPU, por lo que no se requiere GPU para reproducirla.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se publica el tamaño de la política.
- GPU recomendadas: no disponible para inferencia; para reentrenar no se especifica hardware en la información proporcionada.
- Cabe en GPU de consumo: no disponible (no se documenta el tamaño del modelo).
- Despliegue: GradLab como única vía documentada, mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-3' --rom-path /path/to/SuperMarioBros.nes`.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario aportar una ROM de Super Mario Bros. NES compatible; no se distribuye con el modelo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de RL comparables ni métricas cruzadas con alternativas sobre el mismo entorno y nivel.

## Limitaciones y advertencias

- Alcance restringido a un único nivel (4-3) de un único juego y entorno; no generaliza a otros niveles ni tareas sin reentrenamiento.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- Requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; la legalidad de esa ROM es responsabilidad del usuario.
- El archivo de procedencia del run está alojado en un repositorio privado de Hugging Face, por lo que la verificación externa completa no es posible con los enlaces públicos.
- Las métricas de éxito provienen de una sola ejecución de entrenamiento (semilla `1801`); no se documenta variabilidad entre runs de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución, aunque al tratarse de un agente de RL la principal advertencia es la ausencia de garantías fuera de la distribución de estados del nivel 4-3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-3
- Informe de entrenamiento: https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level4-3--2026-11-18
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio de GradLab: https://github.com/tsilva/gradlab
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/be3c14d9f7015623eebd208165b77c6ba362c802/gradlab-4eceefbc750b437f6b4d26e5c6076d1d.tar.zst
- Colección de Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
