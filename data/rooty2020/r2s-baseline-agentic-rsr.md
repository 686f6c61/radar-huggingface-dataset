# rooty2020/r2s-baseline-agentic-rsr

## Resumen

r2s-baseline-agentic-rsr es un repositorio de pesos de políticas VLA (vision-language-action) publicado por el usuario rooty2020 en Hugging Face. No se trata de un modelo fundacional nuevo, sino de un conjunto de "estudiantes" (students) entrenados para una comparación real-to-sim-to-real: un profesor generado al estilo del método Agentic RSR (arXiv 2610.10479) produce demostraciones en simulador, y sobre ellas se entrenan dos políticas robóticas, GR00T N1.5 (3B) y pi0.5 (openpi).

El objetivo es servir de línea base reproducible frente al método propuesto por los autores. Cada tarea incluye el programa Python del profesor, el registro de las tres pasadas LLM, las demostraciones generadas, el coste en dólares de LLM y los resultados de evaluación en un conjunto D de 96 escenas del "mundo pseudo" (el sustituto de la realidad). El repositorio ocupa 53,1 GB y se distribuye con licencia Apache 2.0.

Es relevante porque documenta de forma transparente el pipeline completo de destilación sim-to-real para manipulación robótica, incluyendo los fallos (varias tareas con 0 demos generadas o 0/96 en evaluación), lo que lo convierte en material útil para investigar la fiabilidad de los profesores LLM y la transferencia de políticas VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas VLA: GR00T N1.5 (transformer visión-lenguaje-acción) y pi0.5 (openpi) |
| Parametros totales | GR00T N1.5: 3B; pi0.5: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `params/` y `model/`) |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de estudiantes VLA. GR00T N1.5, de NVIDIA, es un modelo de 3B parámetros que combina percepción visual, instrucciones en lenguaje natural y salida de acciones motoras. pi0.5, del proyecto openpi, es una política VLA de manipulación. Ambos se entrenaron durante 30.000 pasos con batch 64 (presupuesto idéntico al del método de referencia: 15k + 3×5k), con learning rate 1e-4 para GR00T y 1e-5 para pi0.5.

El pipeline de generación de datos consta de cinco fases por tarea: (1) una demostración teleoperada y la calibración de cámara/escena; (2) un simulador Sim R0 con semilla `sim_init` 0 y perturbación uniforme; (3) un profesor LLM que desarrolla un programa `solve(view) -> Plan` en tres pasadas (vista privilegiada nominal, vista visual nominal y vista visual sobre 8 escenas aleatorizadas con ±5 mm y ±3°); (4) generación de demostraciones sobre escenas nuevas, filtrando por checker y demo filter, hasta 320 demos de un máximo de 1280 escenas; (5) entrenamiento de los estudiantes con una sola ronda. La evaluación usa un protocolo sim2sim con 96 escenas frescas del mundo pseudo.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones de tarea.
- Ejecución de tareas de pick-and-place (pnp_straw, pnp_banana), manipulación de toallas (towel), cocina (air_fryer) y chilgyo.
- Aprendizaje por imitación a partir de demostraciones sintéticas generadas por un profesor LLM.
- Dos implementaciones alternativas (GR00T N1.5 y pi0.5) para comparación controlada.
- Registro completo del pipeline: programas del profesor, coste LLM, demos y resultados de evaluación.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües; es un modelo de robótica.

## Casos de uso

- Investigación en destilación sim-to-real: usar los estudiantes como línea base para comparar un método nuevo frente a GR00T N1.5 y pi0.5 entrenados con el mismo presupuesto de 30k pasos.
- Reproducción de experimentos de real-to-sim-to-real: el repositorio incluye `baseline.json` con las tres pasadas del profesor y el código fuente del programa final, lo que permite auditar el pipeline.
- Estudio de la fiabilidad de profesores LLM en robótica: los registros muestran tareas con 0 demos generadas (straw) o 0/96 en evaluación (chilgyo), útiles para analizar modos de fallo.
- Evaluación de políticas VLA en manipulación de objetos deformables (towel) y rígidos (banana_basket, air_fryer).
- Benchmarking de transferencia entre mundos: el conjunto D de 96 escenas y los val starts permiten medir la brecha entre el mundo pseudo y el mundo del método.
- Formación y docencia: material de referencia para cursos sobre VLA y simulación robótica con datos y resultados reales.

## Benchmarks y rendimiento

Resultados de evaluación sim2sim publicados en la model card (conjunto D de 96 escenas del mundo pseudo):

| Tarea | Estudiante | Demos | Coste LLM ($) | Set D (pseudo) | Val starts (pseudo) | Val starts (mundo método) |
|---|---|---|---|---|---|---|
| straw | pi05 | 0 / 2560 escenas | 40,75 | - | - | - |
| straw | groot | 0 / 2560 escenas | 40,75 | - | - | - |
| banana_basket | pi05 | 288 / 1280 escenas | 6,37 | - | - | - |
| banana_basket | groot | 288 / 1280 escenas | 6,37 | 65/96 (67,7%) | 5/16 (31,2%) | 10/16 (62,5%) |
| chilgyo | pi05 | 320 / 1499 escenas | 32,60 | - | - | - |
| chilgyo | groot | 320 / 1499 escenas | 32,60 | 0/96 (0,0%) | - | - |
| towel | pi05 | 320 / 491 escenas | 4,06 | - | - | - |
| towel | groot | 320 / 491 escenas | 4,06 | 21/96 (21,9%) | - | - |
| air_fryer | pi05 | 101 / 1280 escenas | 7,46 | - | - | - |
| air_fryer | groot | 101 / 1280 escenas | 7,46 | 44/96 (45,8%) | - | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: GR00T N1.5 (3B) requiere aproximadamente 6-8 GB en fp16 para inferencia, más memoria para el procesamiento visual; pi0.5 no disponible.
- GPU recomendadas: A100 o H100 para entrenamiento (30k pasos, batch 64); RTX 4090 o superior para inferencia.
- Cabe en GPU de consumo: GR00T N1.5 sí, en RTX 3090/4090 con cuantización o fp16.
- Opciones de despliegue: el repositorio no documenta un servidor de inferencia; los pesos están en safetensors y requieren el framework de GR00T N1.5 o openpi para cargarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r2s-baseline-agentic-rsr (GR00T N1.5) | 3B | no disponible | VLA manipulación | Apache 2.0 | Hugging Face |
| r2s-baseline-agentic-rsr (pi0.5) | no disponible | no disponible | VLA manipulación | Apache 2.0 | Hugging Face |
| nvidia/GR00T-N1.5-3B | 3B | no disponible | VLA manipulación | no disponible | Hugging Face |
| openpi (pi0.5) | no disponible | no disponible | VLA manipulación | no disponible | openpi |

## Limitaciones y advertencias

- Es una reimplementación del pipeline, no el código original del método Agentic RSR.
- Varias tareas fallan completamente: straw genera 0 demos y chilgyo obtiene 0/96 en el conjunto D con GR00T.
- Los resultados de pi0.5 no se reportan en el conjunto D para la mayoría de tareas.
- El mundo pseudo (Sim R0) no es la realidad; los resultados sim2sim no garantizan transferencia real.
- El profesor LLM tiene coste variable (de 4,06 a 40,75 USD por tarea) y puede no converger.
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje conversacional.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivados de GR00T N1.5 y pi0.5 pueden estar sujetos a las licencias de sus modelos base.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rooty2020/r2s-baseline-agentic-rsr
- Paper Agentic RSR: https://arxiv.org/abs/2610.10479
- Modelo base GR00T N1.5: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Proyecto openpi (pi0.5): no disponible en la información proporcionada
