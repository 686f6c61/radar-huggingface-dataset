# Shuaijun/MimicX-Policies

## Resumen

MimicX-Policies es una colección de políticas de seguimiento de movimiento (motion-tracking) para el robot humanoide Unitree G1, entrenadas mediante aprendizaje por refuerzo (PPO) y publicadas por el autor Shuaijun (NEBULIS-Lab). No se trata de un modelo de lenguaje, sino de un conjunto de checkpoints de control motor que reproducen secuencias de movimiento capturadas de vídeo sobre un humanoide simulado. El repositorio acompaña al artículo "MimicX: Policy-in-the-Loop Supervision Refinement for Video-Driven Humanoid Motion Tracking" (arXiv:2610.09055).

El paquete incluye nueve demostraciones listas para ejecutar (tenis, malabares con balón, baile, kung fu, carrera en pista, subida y bajada de escaleras, traversal de bosque y salto de plataforma), cada una con su política `policy.pt` y sus activos de referencia emparejados. Además incorpora un controlador predictivo separado para parkour, comparativas de tres métodos de entrenamiento sobre 12 movimientos y pesos donantes compartidos para reproducibilidad.

La relevancia actual reside en que ofrece un pipeline reproducible de "policy-in-the-loop": las políticas se refinan con supervisión derivada de vídeo y se validan en MuJoCo e Isaac Lab. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache-2.0, aunque los datos de movimiento subyacentes tienen licencia propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de control PPO (red neuronal de política para seguimiento de movimiento); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventanas de observación por paso de control) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precisión nativa) |
| Idiomas soportados | no aplica (control motor); documentación en inglés |
| Licencia | Apache-2.0 (datos de movimiento sujetos a BONES Motion Capture Dataset License Agreement) |
| Formato de pesos | PyTorch (`.pt`); checkpoints nativos MuJoCo e Isaac Lab |

## Arquitectura y entrenamiento

Cada política es una red neuronal de control entrenada con PPO (Proximal Policy Optimization) para imitar trayectorias de referencia de movimiento sobre el humanoide G1. Las políticas operan como controladores de seguimiento: reciben observaciones del estado del robot y de la referencia temporal, y emiten comandos articulares. El repositorio distingue explícitamente entre checkpoints MuJoCo e Isaac, cuyos contratos de red y observación no son intercambiables, y exige conservar normalizadores de observación, mapeos de articulaciones y temporización de referencia junto a cada política.

El entrenamiento sigue el enfoque MimicX de refinamiento de supervisión con la política en el bucle, donde las políticas se refinan iterativamente a partir de supervisión derivada de vídeo. Los datos de movimiento provienen en parte de Bones Studio y están sujetos a su acuerdo de licencia. El repositorio documenta comparativas de tres métodos entrenados sobre 12 movimientos, pesos donantes compartidos para warmstart y un archivo histórico inmutable de ensayos. Los pesos SONIC se obtienen de su release original y no se republican.

## Capacidades

- Seguimiento de movimiento de referencia para el humanoide Unitree G1 en simulación.
- Nueve demostraciones específicas: tenis, malabares con balón, baile, kung fu, carrera en pista, subida de escaleras, traversal de bosque, salto de plataforma y bajada de escaleras.
- Controlador predictivo separado para parkour (actor-prefix + controlador predictivo).
- Ejecución en dos backends: MuJoCo e Isaac Lab.
- Reproducción de comparativas entre tres métodos de entrenamiento sobre 12 movimientos.
- Reutilización de pesos donantes compartidos para arranque en caliente.
- Verificación de integridad emparejando pesos, reloj de referencia, layout del robot y runtime.
- No incluye capacidades de lenguaje, visión, tool calling ni agentes.

## Casos de uso

- Investigación en aprendizaje por refuerzo para humanoides: usar las políticas como línea base reproducible para comparar nuevos algoritmos de motion-tracking sobre el G1 con los tres métodos documentados.
- Validación de pipelines de simulación: ejecutar las nueve demostraciones en MuJoCo e Isaac Lab para verificar que el entorno, los activos y la temporización de referencia están correctamente configurados antes de entrenar.
- Desarrollo de controladores de parkour: partir del controlador predictivo publicado para experimentar con navegación y saltos sobre obstáculos.
- Arranque en caliente de nuevos entrenamientos: reutilizar los pesos donantes compartidos en `reproduction/donors` para reducir el coste de entrenamiento de políticas derivadas.
- Reproducción de resultados de artículo: ejecutar las comparativas de 12 movimientos y contrastar con los registros publicados en el repositorio de activos.
- Docencia y divulgación en robótica: demostrar seguimiento de movimiento con secuencias cortas (desde 1,16 s hasta 21,22 s) en entornos simulados controlados.
- Integración en entornos nativos Isaac Lab: usar el ejemplo `isaac/walk-start` como plantilla para incorporar las políticas a un pipeline de simulación a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a comparativas de tres métodos sobre 12 movimientos en `comparisons/` y al protocolo y resultados en el repositorio de activos (`benchmarks/motion-tracking`), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1,5 GB, pero corresponde al conjunto completo de políticas y activos, no a una sola política cargada.
- GPU recomendadas: no disponible en la información proporcionada; las políticas se ejecutan en simulación (MuJoCo o Isaac Lab), por lo que el requisito dominante es el coste de simulación más que el de la red.
- ¿Cabe en GPU de consumo? No disponible; depende del backend de simulación y del número de entornos paralelos.
- Opciones de despliegue: runtime propio de MimicX (`python -m mimicx.runtime.demonstrations`), MuJoCo e Isaac Lab.
- Latencia y throughput estimados: no disponible; las duraciones publicadas (1,16 s a 21,22 s) son longitudes de las demostraciones, no métricas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Robot | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MimicX-Policies | Políticas PPO de motion-tracking | Unitree G1 | 9 demostraciones de 1,16 s a 21,22 s | Apache-2.0 | Hugging Face |
| SONIC | Políticas de movimiento (referenciadas, no republicadas) | no disponible | no disponible | no disponible | Release upstream |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otras colecciones de políticas de humanoides.

## Limitaciones y advertencias

- No es un controlador universal: son políticas específicas por tarea; no se pueden intercambiar entre tareas sin reentrenamiento.
- Los checkpoints MuJoCo e Isaac tienen contratos de red y observación distintos y no son intercambiables.
- Es imprescindible conservar los normalizadores de observación, los mapeos de articulaciones y cuerpos, y la temporización de referencia junto a cada política; omitirlos invalida la ejecución.
- Solo deben cargarse checkpoints de fuentes de confianza (riesgo de ejecución de código en `.pt`).
- La licencia Apache-2.0 del repositorio no cubre los datos de movimiento: el uso del dataset subyacente está sujeto al BONES Motion Capture Dataset License Agreement.
- Los vídeos RGB de origen, modelos de cuerpo y datasets de movimiento restringidos se obtienen de sus proveedores y pueden tener condiciones adicionales (ver `THIRD_PARTY.md`).
- No se han publicado métricas de rendimiento en la información disponible, lo que dificulta evaluar la calidad del seguimiento sin ejecutar las comparativas.
- La documentación está en inglés y el modelo no procesa lenguaje natural ni otros idiomas.

## Enlaces

- Hugging Face (políticas): https://huggingface.co/Shuaijun/MimicX-Policies
- Hugging Face (activos): https://huggingface.co/datasets/Shuaijun/MimicX-Assets
- Artículo: https://arxiv.org/abs/2610.09055
- Proyecto: https://nebulis-lab.com/MimicX/
- Código: https://github.com/NEBULIS-Lab/MimicX
- Guía de uso: https://github.com/NEBULIS-Lab/MimicX#quickstart
- Documentación Isaac Lab: https://github.com/NEBULIS-Lab/MimicX/blob/main/docs/ISAAC.md
- Bones Studio (datos de movimiento): https://bones.studio/
