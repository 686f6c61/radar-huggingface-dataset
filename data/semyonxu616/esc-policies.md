# SemyonXu616/ESC-policies

## Resumen

ESC-policies es un repositorio de Hugging Face publicado por SemyonXu616 que contiene cuatro diccionarios de estado completos de PyTorch (no adaptadores) para políticas robóticas de visión-lenguaje-acción (VLA). Los pesos han sido obtenidos mediante posentrenamiento con PPO y recompensas basadas en hitos (*milestones*) a partir de políticas ya entrenadas por SFT. El repositorio acompaña al artículo arXiv 2612.09598, titulado *Credit Where Credit Is Due: Milestone-Guided Reinforcement Learning for Vision-Language-Action Models*, y al código del proyecto Every Step Counts.

La colección cubre dos familias de modelos base: la política `libero_long_pi05`, que parte de π0.5 para la tarea LIBERO-Long, y tres políticas de RoboTwin (`robotwin_handover`, `robotwin_pick`, `robotwin_stack`) que parten de OpenVLA-OFT. El repositorio ocupa 53,5 GB y se distribuye bajo licencia Apache-2.0 para las contribuciones propias de ESC, manteniendo las condiciones originales de los materiales ascendentes.

Su relevancia reside en que demuestra una metodología de ajuste por refuerzo guiada por hitos aplicada a modelos VLA, publicando los pesos resultantes para su reproducción en simuladores robóticos (LIBERO y RoboTwin con SAPIEN 3.0.1 y Open Image Denoise 2.3.3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas VLA basadas en π0.5 (LIBERO) y OpenVLA-OFT (RoboTwin); arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (contribuciones ESC; materiales ascendentes con sus términos originales) |
| Formato de pesos | PyTorch (`full_weights.pt`, diccionarios de estado completos) |

## Arquitectura y entrenamiento

El repositorio no describe en detalle la arquitectura interna de las políticas; se apoya en dos modelos VLA de referencia: π0.5 para LIBERO-Long y OpenVLA-OFT para las tareas de RoboTwin. Cada directorio contiene un archivo `full_weights.pt` con el diccionario de estado completo de la política, no un adaptador, por lo que la evaluación requiere proporcionar el modelo SFT público correspondiente para la configuración y las estadísticas de normalización.

El entrenamiento consiste en posentrenamiento por refuerzo: políticas iniciales obtenidas mediante SFT se ajustan con PPO utilizando recompensas basadas en hitos (*milestone rewards*), según recoge el artículo asociado. No se indica en la información disponible el volumen de datos, la composición del corpus, ni si se emplearon técnicas adicionales como DPO o RLHF en fases previas del entrenamiento base.

## Capacidades

- Ejecución de políticas robóticas de visión-lenguaje-acción en entornos simulados LIBERO y RoboTwin.
- Manipulación específica en cuatro tareas: LIBERO-Long (`libero_long_pi05`), Handover Block (`robotwin_handover`), Pick Dual Bottles (`robotwin_pick`) y Stack Bowls Two (`robotwin_stack`).
- Integración con los evaluadores oficiales del código Every Step Counts, sin requerir verificador ni entrenamiento adicional.
- Uso de listas de escenas y referencias RoboTwin del dataset SemyonXu616/ESC-verifier-data.
- No se documentan capacidades de generación de texto general, tool calling, agentes o razonamiento multi-paso fuera del entorno robótico.

## Casos de uso

- Evaluación de robótica en LIBERO-Long: cargando `libero_long_pi05/full_weights.pt` junto con π0.5 público y ajustando `CKPT_PATH` en el script de evaluación, se puede reproducir el rendimiento del método ESC en tareas de largo horizonte.
- Manipulación bimanual en RoboTwin: las políticas `robotwin_handover`, `robotwin_pick` y `robotwin_stack` permiten ejecutar tareas de transferencia, recogida de botellas dobles y apilado de cuencos en SAPIEN 3.0.1.
- Reproducción de resultados del artículo: investigadores que necesiten validar el método de RL guiada por hitos pueden descargar los pesos y aplicar las instrucciones del código oficial.
- Comparación de mejoras por posentrenamiento: el par política SFT pública y pesos ESC permite medir la contribución marginal del PPO con recompensas por hitos en cada tarea.
- Experimentación en simulación bajo baja demanda de recursos: aunque el repo ocupa 53,5 GB, la evaluación se ejecuta por tarea individual, por lo que no es necesario cargar las cuatro políticas simultáneamente.
- Integración en pipelines de investigación sobre VLA: los pesos permiten aplicar el método ESC como referencia en nuevos entornos robóticos simulados dentro de la línea de trabajo de RL con hitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte que las tasas de éxito pueden variar ligeramente según la GPU y los controladores, y que los resultados individuales por escena no tienen por qué coincidir con los del artículo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 53,5 GB, pero cada política individual debe cargarse por tarea junto con el modelo SFT ascendente (π0.5 u OpenVLA-OFT).
- GPUs recomendadas: no especificadas en la información disponible; la model card menciona variabilidad de resultados según GPU y controladores y remite a las opciones de recursos del README del código para GPUs compartidas.
- ¿Cabe en GPU consumer? No disponible.
- Opciones de despliegue: las políticas se ejecutan mediante los scripts de evaluación del repositorio Every Step Counts (PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESC-policies (este repositorio) | π0.5 / OpenVLA-OFT | LIBERO-Long y RoboTwin | PyTorch `full_weights.pt` | Apache-2.0 (ESC) | Hugging Face |
| Política SFT π0.5 pública | π0.5 | LIBERO-Long | Requerida para evaluación | Términos ascendentes | Pública (referenciada) |
| Política SFT OpenVLA-OFT pública | OpenVLA-OFT | RoboTwin | Requerida para evaluación | Términos ascendentes | Pública (referenciada) |

Los datos detallados de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son de evaluación directa: cada `full_weights.pt` es un diccionario de estado completo, no un adaptador, y exige el modelo SFT público correspondiente para configuración y normalización.
- Riesgo de inconsistencia numérica: las tasas de éxito pueden variar según GPU y controladores; no se garantiza que los resultados por escena coincidan con los publicados.
- Dependencias de simulación: RoboTwin requiere SAPIEN 3.0.1 y Open Image Denoise 2.3.3.
- Licencia: las contribuciones ESC son Apache-2.0, pero los materiales ascendentes (π0.5, OpenVLA-OFT y el código de Every Step Counts) conservan sus términos originales, lo que debe revisarse antes de un uso comercial.
- Vertiente ética y de seguridad robótica: el uso en entornos físicos reales no está documentado; los pesos están orientados a simulación.
- Sesgos, idiomas y alucinación: no hay información disponible sobre sesgos conocidos ni sobre comportamiento fuera de las tareas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SemyonXu616/ESC-policies
- Dataset de escenas y referencias: https://huggingface.co/datasets/SemyonXu616/ESC-verifier-data
- Artículo: https://arxiv.org/abs/2612.09598
- Código e instrucciones: https://github.com/Jyugo-15/Every-Step-Counts
