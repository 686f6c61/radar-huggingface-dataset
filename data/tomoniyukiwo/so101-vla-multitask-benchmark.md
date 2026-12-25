# tomoniyukiwo/so101-vla-multitask-benchmark

## Resumen

`tomoniyukiwo/so101-vla-multitask-benchmark` es un repositorio de Hugging Face publicado el 25 de diciembre de 2026 que funciona como banco de pruebas comparativo de modelos visión-lenguaje-acción (VLA) aplicados al brazo robótico de bajo coste SO-101. El autor, `tomoniyukiwo`, ha ajustado (fine-tuning) seis modelos distintos —Isaac GR00T N1.5, Isaac GR00T N1.6, π₀ y π₀.5 de OpenPI, OpenVLA con LoRA y SmolVLA-450M— sobre tareas de manipulación multitarea, y documenta la metodología de entrenamiento y evaluación en la propia model card.

El problema que aborda es la brecha sim2real en robótica de bajo coste: cómo generalizar políticas entrenadas en simulación cuando el entorno físico cambia (iluminación, fricción, posición de cámara). Para ello combina domain randomization (DR) visual y física con co-training sobre datasets públicos, y añade aumentos de prompts lingüísticos para evaluar el cambio de tarea por instrucción de texto. El repositorio no contiene un modelo único entrenado, sino los artefactos y resultados de esa comparativa, por lo que su relevancia es metodológica más que de modelo desplegable.

La model card está fechada el mismo día de creación del repositorio y todos los resultados numéricos de las tablas de rendimiento aparecen como `TBD` (pendiente), con 0 descargas y 0 likes en el momento de la consulta. No se indican arquitectura concreta ni tamaño de parámetros del repositorio en sí, ya que agrupa varios modelos base de terceros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio comparativo; agrupa seis modelos VLA de terceros: Isaac GR00T N1.5/N1.6, π₀, π₀.5, OpenVLA con LoRA y SmolVLA-450M) |
| Parametros totales | No disponible (varía por modelo; SmolVLA-450M indica 450 M en el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la card incluye prompts lingüísticos multiforme pero no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería declarada: `lerobot`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que agrega checkpoints ajustados de seis modelos VLA. Según la model card, el ajuste se realizó para el robot SO-101 con dos regímenes de entrenamiento comparados: simulación con domain randomization únicamente, y co-training que mezcla simulación con datasets públicos. El DR visual aplicado incluye intensidad lumínica en rango 0,7–1,3x, brillo ±25, desplazamiento de temperatura de color/balance de blancos en rango 0,85–1,15x y ruido gaussiano; el DR físico incluye fricción aleatoria entre 0,4 y 1,2 y desplazamiento de cámara de ±5 píxeles. Además, se añadieron múltiples formulaciones de texto por tarea para forzar el cambio de tarea mediante instrucción lingüística (multitask por prompt).

El entorno de ejecución declarado es Ubuntu con 48 GB de VRAM, Python 3.12 y `uv`. No se especifican el número de tokens, la composición exacta de los datasets, ni si hubo RLHF o DPO; OpenVLA aparece explícitamente ajustado con LoRA. La búsqueda web asociada menciona un benchmark con cuatro tareas representativas de manipulación y protocolos de evaluación unificados, así como un entrenamiento de SmolVLA sobre combinación de tres datasets en el benchmark SO-101, aunque esas fuentes no detallan hiperparámetros concretos.

## Capacidades

- Manipulación robótica multitarea sobre el brazo SO-101 en simulación y transferencia sim2real.
- Cambio de tarea mediante instrucción en lenguaje natural, gracias a los aumentos de prompts por tarea.
- Generalización a cambios visuales (iluminación, color, ruido gaussiano) y físicos (fricción, desplazamiento de cámara) mediante DR.
- Evaluación comparativa de seis políticas VLA bajo protocolos comunes, con vídeos de rollout por modelo.
- Ajuste eficiente de modelos grandes con LoRA (caso de OpenVLA).
- Inferencia integrada con la librería LeRobot.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modos de razonamiento extendido; no aplican a este tipo de repositorio.

## Casos de uso

- Investigación en sim2real para robótica de bajo coste: usar el repositorio como línea base reproducible para medir cuánto mejora la transferencia al combinar DR con co-training sobre datos públicos.
- Selección de modelo VLA para un brazo SO-101: comparar directamente GR00T N1.5/N1.6, π₀/π₀.5, OpenVLA y SmolVLA bajo las mismas tareas y condiciones antes de comprometerse con uno.
- Evaluación de robustez frente a cambios de entorno: reproducir las condiciones de DR (iluminación 0,7–1,3x, fricción 0,4–1,2, desplazamiento de cámara ±5 px) para comprobar qué política aguanta mejor las variaciones reales.
- Control por lenguaje natural en manipulación: emplear los prompts aumentados para entrenar políticas que cambien de tarea según instrucción textual, útil en estaciones de trabajo con múltiples operaciones.
- Docencia y formación en VLA: los vídeos de rollout y las tablas comparativas sirven como material didáctico para explicar diferencias entre familias de modelos VLA.
- Punto de partida para ajuste propio: reutilizar los scripts y configuraciones de LeRobot con OpenVLA+LoRA o SmolVLA-450M para adaptar una política a un nuevo conjunto de tareas del SO-101.
- Auditoría de metodología: revisar las decisiones de DR y co-training documentadas para replicar el protocolo en otros robots de bajo coste.

## Benchmarks y rendimiento

La model card publica dos tablas con las métricas In-Dist, OOD/DR y Multi-Task, así como la comparación Sim-Only frente a Co-training, pero todos los valores figuran como `TBD`. Los únicos artefactos de rendimiento disponibles son los vídeos de rollout por modelo.

| Modelo | In-Dist | OOD / DR | Multi-Task | Rollout |
|---|---|---|---|---|
| Isaac GR00T N1.5 | TBD | TBD | TBD | Disponible |
| Isaac GR00T N1.6 | TBD | TBD | TBD | Disponible |
| π₀ (OpenPI) | TBD | TBD | TBD | Disponible |
| π₀.5 (OpenPI) | TBD | TBD | TBD | Disponible |
| OpenVLA (LoRA) | TBD | TBD | TBD | Disponible |
| SmolVLA-450M | TBD | TBD | TBD | Disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El autor declara haber realizado el ajuste y las evaluaciones en un entorno con 48 GB de VRAM, Ubuntu y Python 3.12.
- No se especifica VRAM por modelo ni por cuantización; SmolVLA-450M es el más pequeño (450 M de parámetros en el nombre) y previsiblemente el más ligero, pero no hay cifras publicadas.
- No se indican GPU concretas (A100, H100, RTX 4090, etc.) ni si los modelos caben en GPUs de consumo.
- Opciones de despliegue: la librería declarada es `lerobot`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Repositorio SO-101 VLA benchmark | No disponible | No disponible | TBD | Apache 2.0 | Hugging Face (0 descargas) |
| SmolVLA-450M | 450 M (según nombre) | No disponible | Incluido en este benchmark (TBD) | No disponible en la info | Modelo base de terceros |
| OpenVLA (LoRA) | No disponible | No disponible | Incluido en este benchmark (TBD) | No disponible en la info | Modelo base de terceros |
| Isaac GR00T N1.5/N1.6 | No disponible | No disponible | Incluido en este benchmark (TBD) | No disponible en la info | Modelo base de terceros |

Los modelos comparables son las propias políticas VLA ajustadas dentro del benchmark; la información disponible no permite comparar parámetros, contexto ni rendimiento entre ellos.

## Limitaciones y advertencias

- Todos los resultados de rendimiento de la model card están como `TBD`: el repositorio no aporta cifras verificables en el momento de la consulta.
- No es un modelo único desplegable, sino un espacio comparativo; para usar una política concreta hay que acudir a los modelos base de terceros y a sus respectivas licencias.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma por ser un repositorio de robótica, pero tampoco se detalla la composición de los datasets de co-training, lo que impide auditar sesgos de datos.
- La licencia Apache 2.0 del repositorio cubre los artefactos propios; las licencias de los modelos base (GR00T, π₀/π₀.5, OpenVLA, SmolVLA) no están declaradas en la información disponible y deben comprobarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta: es un artefacto recién publicado sin validación comunitaria.
- La card está redactada mayoritariamente en japonés y no declara formato de pesos ni requisitos de hardware por modelo.
- Las referencias a vídeos de rollout apuntan a rutas relativas (`videos/*.gif`) que pueden no estar disponibles según el cliente de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/tomoniyukiwo/so101-vla-multitask-benchmark
- Búsqueda web asociada (benchmarking de VLA en SO-101, fallos y protocolos de evaluación): http://go/v1/AcVrj_l8U0J3ay21DAHgWLjIzzBNFmSVxZk4ZcPqgF_fTqeOGEA6JV_HKeqPVXPAYstbOVWEFSGaSnKwWS2-Qi_PBBB7Cz242IM7Itdnwm6e0CMUXqaQdA1tRh274lbZ-lmieghyA7nPTaNzPiSYNiIq_XpfKhlB7LXsjchmwgcKpFvmBIZfZIDvDWyEbdPIbXJh8TMA
- Búsqueda web asociada (SmolVLA, modelo VLA asequible y eficiente): http://go/v1/AcVrj_l8U0J3ay21DAHgWLjIzzBNFmSVxZk4ZcPqgfagLPm1mbLdKuEmiOOBLhHNIL37mDxHDWtQe1JZc8oaP4T5BLN-Gstq0_nOk8YqWPd8GmuD9jd7nUnDpH9fHCnsac8OuIW_bM8wjJF-rExMml4E8SqWBnuhftvnYh4HLIpV2oWXQu--ajrWiyXwegOjOKUQX24D
