# watch-2026/watch-2026-posttrain-sim

## Resumen

`watch-2026/watch-2026-posttrain-sim` es un repositorio de checkpoints de investigación publicado por el usuario `watch-2026` en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de una colección de pesos consolidados resultantes de los experimentos de réplica (rebuttal) del artículo WATCH, "Learning Transferable World-Action Models from Task-Paired Human Videos" (arXiv 2610.14351). Los checkpoints se entrenaron con el código del repositorio `jeongeun980906/watch` y corresponden a variantes de post-entrenamiento sobre el robot GR1 v6 con demostraciones en contexto (ICL).

Cada ejecución parte de un pre-entrenamiento intermedio sobre vídeos humanos y se post-entrena sobre GR1 v6. El repositorio incluye tres variantes experimentales (HaWoR v1, HaWoR+MD y v2r_align) junto con sus configuraciones, logs de lanzamiento y resúmenes de evaluación. El tamaño del repositorio es de 19,6 GB y los pesos se distribuyen en formato `.pt` (PyTorch), no en safetensors ni GGUF.

La relevancia de este repositorio es acotada: se orienta a la reproducibilidad de resultados de investigación en modelos mundo-acción (world-action models) para robótica, no al despliegue en producción de aplicaciones de lenguaje. La model card no proporciona información sobre arquitectura interna, número de parámetros, contexto ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo mundo-acción para robótica; backbone WATCH) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints consolidados de PyTorch) |

## Arquitectura y entrenamiento

La model card describe un pipeline de dos fases. En la primera, cada ejecución parte de un pre-entrenamiento intermedio sobre vídeos humanos (checkpoint `model_000008000.pt`, 8K pasos). En la segunda, el modelo se post-entrena sobre el robot GR1 v6 con demostraciones en contexto, generando checkpoints `model_000004000.pt` (4K pasos). Las tres variantes difieren en la fuente de las trayectorias de manos y en el objetivo de entrenamiento: HaWoR v1 usa trayectorias estimadas desde RGB con HaWoR (primera conversión) y descarta los episodios de juego de MimicDroid; HaWoR+MD usa la segunda conversión de HaWoR más 20 episodios de juego de MimicDroid; y v2r_align aplica un objetivo de demostración cruzada al estilo Vid2Robot sobre el backbone, los datos y el presupuesto de WATCH.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se detalla la arquitectura interna del backbone WATCH (transformer, MoE u otra). El repositorio incluye un parche `align_fsdp2_fix.patch` para la variante v2r_align, lo que sugiere el uso de entrenamiento distribuido con FSDP2.

## Capacidades

- Modelo mundo-acción para control robótico: predice acciones a partir de observaciones y demostraciones en contexto sobre el robot GR1 v6.
- Aprendizaje por demostración en contexto (ICL): las ejecuciones se post-entrenan con demostraciones incluidas en el contexto.
- Transferencia desde vídeos humanos: el pre-entrenamiento intermedio se realiza sobre vídeos de actividad humana.
- Evaluación por niveles de dificultad: los resultados se reportan como tasas de éxito en los niveles L1, L2 y L3 sobre 37 átomos de 10 episodios.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de investigación: descargar una ejecución concreta con `hf download` e integrarla en el pipeline de evaluación del repositorio `jeongeun980906/watch` para verificar los resultados publicados en el artículo.
- Estudio de la estimación de trayectorias de manos: comparar HaWoR v1 frente a HaWoR+MD para analizar el impacto de la fuente de trayectorias y de los episodios de MimicDroid en las tasas de éxito por nivel.
- Análisis de objetivos de alineación cruzada: usar la variante v2r_align como referencia para estudiar cómo un objetivo tipo Vid2Robot afecta al rendimiento en L1, L2 y L3 frente al backbone WATCH.
- Investigación en transferencia desde vídeo humano a robot: emplear los checkpoints intermedios de 8K pasos para estudiar la fase de pre-entrenamiento sobre vídeos humanos antes del post-entrenamiento en GR1 v6.
- Auditoría de reproducibilidad: verificar los hashes SHA-256 listados en `sha256.txt` y contrastar los logs por átomo incluidos en las carpetas de evaluación.
- Base para nuevos experimentos de post-entrenamiento: partir de los checkpoints consolidados de 4K pasos como inicialización en lugar de entrenar desde cero.

## Benchmarks y rendimiento

Tasas de éxito en porcentaje sobre 37 átomos de 10 episodios (media por nivel sobre las 4 tareas del nivel), una sola semilla:

| Ejecucion | GR1 L1 | L2 | L3 | Avg |
|---|---|---|---|---|
| HaWoR v1 | 93,3 | 42,3 | 23,3 | 53,0 |
| HaWoR+MD | 90,0 | 46,0 | 20,0 | 52,0 |
| v2r_align | 74,2 | 28,5 | 56,7 | 53,1 |
| WATCH (referencia, arXiv v1) | 91,7 | 72,5 | 40,8 | 68,3 |

La evaluación de HaWoR v1 se ejecutó en GPU A100; las otras dos, en GPU H200. En el pipeline A100, el checkpoint público `Jeongeun/watch-gr1-v6-icl-4k` obtuvo L2 74,4 y L3 43,3, próximo al artículo. No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio, 19,6 GB, incluye varios checkpoints, configuraciones y logs, no un único modelo).
- GPU empleadas en la evaluación: A100 para HaWoR v1 y H200 para HaWoR+MD y v2r_align.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es cargar los `.pt` con el código de `jeongeun980906/watch`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GR1 (L2 / L3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watch-2026-posttrain-sim (HaWoR v1) | no disponible | no disponible | 42,3 / 23,3 | no disponible | Hugging Face |
| watch-2026-posttrain-sim (v2r_align) | no disponible | no disponible | 28,5 / 56,7 | no disponible | Hugging Face |
| WATCH (referencia del artículo) | no disponible | no disponible | 72,5 / 40,8 | no disponible | arXiv / proyecto |
| Jeongeun/watch-gr1-v6-icl-4k | no disponible | no disponible | 74,4 / 43,3 (pipeline A100) | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni emplearse para generación de lenguaje, código o matemáticas.
- Resultados de una sola semilla: las tasas de éxito reportadas no incluyen intervalos de confianza ni variabilidad entre semillas.
- Repositorio de investigación: los checkpoints provienen de experimentos de réplica y no están pensados para producción.
- Licencia no especificada: no hay información sobre condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- Idiomas y contexto no documentados: la model card no describe capacidades multilingües ni ventana de contexto.
- Dependencia del código externo: la carga y evaluación requieren el repositorio `jeongeun980906/watch` y sus configuraciones.
- Posible sobreajuste a la tarea: las métricas se limitan a 37 átomos del robot GR1 v6, por lo que la generalización a otros robots o entornos no está documentada.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan sesgos de los datos de vídeo humano empleados en el pre-entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/watch-2026/watch-2026-posttrain-sim
- Artículo WATCH (arXiv 2610.14351): https://arxiv.org/abs/2610.14351
- Página del proyecto WATCH: https://watch-wam.github.io
- Repositorio de código: https://github.com/jeongeun980906/watch
- Checkpoint público de referencia: https://huggingface.co/Jeongeun/watch-gr1-v6-icl-4k
