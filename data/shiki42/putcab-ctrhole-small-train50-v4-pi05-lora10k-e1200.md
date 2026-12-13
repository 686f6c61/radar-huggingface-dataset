# Shiki42/PutCab-CTRHole-Small-Train50-V4-PI05-LoRA10K-E1200

## Resumen

PutCab-CTRHole-Small-Train50-V4-PI05-LoRA10K-E1200 es un checkpoint de inferencia para robótica, publicado por el usuario Shiki42 en Hugging Face. No es un modelo de lenguaje: es un ajuste fino mediante LoRA sobre PI0.5 (pi05), una política de visión-lenguaje-acción (VLA) orientada al control de robots, implementada en JAX y cargable únicamente con el código fuente de OpenPI. El checkpoint corresponde al experimento E1200, paso 10 000, y se distribuye en bf16 con parámetros en formato Orbax.

El modelo se ha entrenado sobre el conjunto de datos PutCab-CTRHole-Small-Train50-V4, compuesto por episodios de una tarea de manipulación bimanual denominada PutCab CTR Train50 V4, con un desplazamiento de inicio por episodio que evita que ningún fotograma entre en las regiones de progreso reservadas para evaluación (S-L y S-R). El autor lo describe explícitamente como un artefacto de investigación para un estudio de estados reservados (E1202), con una sola semilla de entrenamiento.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para investigaciones sobre ajuste fino con LoRA de políticas VLA en robótica bimanual, no como modelo de propósito general. El repositorio ocupa 6,3 GB, no tiene descargas ni interacciones, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PI0.5 (política visión-lenguaje-acción) con adaptadores LoRA; implementación JAX/OpenPI |
| Parametros totales | no disponible (repo de 6,3 GB en bf16, incluye pesos y assets de normalización) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único formato indicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (params), más assets de normalización por cuantiles globales y configuración resuelta |

## Arquitectura y entrenamiento

El modelo parte de PI0.5, una política VLA que combina un backbone de visión-lenguaje con una cabeza de acciones para control robótico, y sobre ella se aplica un ajuste fino LoRA. El entrenamiento se ejecutó en JAX con el código de OpenPI (commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead), en bf16, con batch de 16, semilla 87431 y la receta E609 con IdleMask desactivado. El checkpoint corresponde al paso 10 000 del experimento E1200; se omiten los estados del optimizador y del dataloader, por lo que solo sirve para inferencia.

Los datos de entrenamiento son los episodios de PutCab CTR Train50 V4 (dataset Shiki42/PutCab-CTRHole-Small-Train50-V4, revisión e37a28fed56c7e4feef0785b8f52bc34d9e7e4aa), con el desplazamiento de inicio por episodio modificado para que ningún fotograma caiga en las regiones de progreso bimanual reservadas S-L (qL 0,60-0,70; qR 0,30-0,40) y S-R (intercambiadas). El checkpoint incorpora assets de normalización por cuantiles globales específicos del dataset, resueltos en la configuración, lo que lo ata al conjunto de datos con el que fue entrenado. No se documentan número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Control robótico bimanual: genera acciones para la tarea PutCab CTR (manipulación de un armario o cajón) a partir de observaciones visuales e instrucciones.
- Ajuste fino LoRA sobre PI0.5: hereda las capacidades de la política base, aunque el alcance práctico está limitado a la tarea y al dataset de entrenamiento.
- Inferencia en bf16 con JAX/OpenPI: requiere el código fuente y la configuración correspondientes; no es un checkpoint de Transformers.
- Normalización específica del dataset: incluye los assets de cuantiles globales necesarios para reproducir la inferencia en el mismo dominio.
- Tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con OpenPI (commit e9ba7b77) y la configuración resuelta para replicar el paso 10 000 del experimento E1200 en el estudio de estados reservados E1202.
- Estudio de generalización a estados no vistos: evaluar el comportamiento de la política en las regiones de progreso S-L y S-R, que quedaron excluidas del entrenamiento por el desplazamiento de inicio por episodio.
- Línea base para comparativas de ajuste fino: usar este checkpoint LoRA como referencia frente a otras recetas (por ejemplo, con IdleMask activado) sobre el mismo dataset PutCab CTR Train50 V4.
- Análisis de recetas de entrenamiento: comparar el efecto de la semilla 87431, el batch 16 y la receta E609 en el rendimiento de la política bimanual.
- Validación de pipelines de inferencia JAX/Orbax: servir de prueba para verificar la carga de parámetros Orbax y los assets de normalización en un entorno OpenPI.
- Docencia y divulgación sobre VLA: ilustrar cómo se compone y se distribuye un checkpoint de política robótica con LoRA, incluida la provenance y la configuración resuelta.
- Depuración de despliegues robóticos simulados: ejecutar la política en entornos simulados de manipulación bimanual para comprobar la integración antes de pasar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 6,3 GB en bf16, por lo que la inferencia requiere al menos ese orden de magnitud más el overhead de activaciones y del runtime JAX.
- GPU recomendadas: no disponible. Al ser JAX/OpenPI, se espera compatibilidad con GPUs NVIDIA de datacenter (A100, H100) y posiblemente con GPUs consumer de gama alta, pero el autor no lo documenta.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: únicamente con el código fuente de OpenPI (commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead) y la configuración correspondiente; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PutCab-CTRHole-Small-Train50-V4-PI05-LoRA10K-E1200 | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| PI0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como base |
| Otras políticas VLA open source (p. ej. OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo define como checkpoint para un estudio de estados reservados (E1202) con una sola semilla de entrenamiento; no está pensado para producción.
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución, lo que impide evaluar su viabilidad legal en entornos productivos.
- Dependencia estricta del código: solo carga con la versión concreta de OpenPI (commit e9ba7b77) y la configuración resuelta; no es un checkpoint de Transformers y no funciona con runtimes estándar.
- Atado al dataset: incluye assets de normalización por cuantiles globales específicos de PutCab-CTRHole-Small-Train50-V4, por lo que su uso fuera de ese dominio puede degradarse.
- Sin estados de optimizador ni dataloader: no permite reanudar el entrenamiento, solo inferencia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en robótica el riesgo equivalente es la ejecución de acciones incorrectas fuera de la distribución de entrenamiento.
- Idiomas y contexto: no disponibles.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su comportamiento en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Shiki42/PutCab-CTRHole-Small-Train50-V4-PI05-LoRA10K-E1200
- Dataset: https://huggingface.co/datasets/Shiki42/PutCab-CTRHole-Small-Train50-V4
- OpenPI (código fuente, commit e9ba7b7732a3e66e4bd87d6d3429f7cef6352ead): no disponible como enlace directo en la información proporcionada
- Paper de PI0.5: no disponible en la información proporcionada
