# wwqcleverghost/v6-progcheck_mix20

## Resumen

`v6-progcheck_mix20` es una política de control visuomotor entrenada con el framework LeRobot de Hugging Face y publicada por el usuario `wwqcleverghost`. No es un modelo de lenguaje: es un modelo de robótica que implementa Diffusion Policy, un enfoque que trata el control motor como un proceso generativo de difusión y produce trayectorias de acción suaves y multimodales, especialmente adecuadas para tareas de manipulación con contacto rico. El repositorio se etiqueta como `pipeline_tag: robotics` y se distribuye en formato `safetensors` con 271.332.028 parámetros.

El modelo se entrenó durante 40.000 pasos (fecha indicada en la model card: 2026-11-08) sobre un dataset local no publicado en el Hub, identificado como `wwqcleverghost/v6-handover-curated-cumprog`. El nombre del checkpoint sugiere un ajuste orientado a la comprobación de progreso de tareas de entrega de objetos (handover). Su relevancia es acotada: se trata de un artefacto experimental con 9 descargas y sin métricas publicadas, útil como referencia para quienes trabajan con Diffusion Policy en LeRobot, pero sin evidencia de rendimiento que permita recomendarlo en producción.

La licencia Apache 2.0 permite uso comercial y modificación, aunque la ausencia de documentación sobre el dataset de entrenamiento limita seriamente la trazabilidad y la evaluación de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión) sobre LeRobot |
| Parametros totales | 271.332.028 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

Diffusion Policy (paper arXiv:2303.04137) formula el control visuomotor como un problema de generación condicionada: en lugar de predecir una única acción de forma determinista, el modelo aprende a denoizar una secuencia de acciones futuras condicionada en observaciones visuales y el estado del robot. Esto permite representar distribuciones multimodales de comportamiento y genera trayectorias más suaves que las políticas de regresión directa, lo que resulta ventajoso en manipulación con contacto. La implementación concreta corresponde a la integración de LeRobot, que envuelve el modelo en una política entrenable y ejecutable con las herramientas `lerobot-train` y `lerobot-record`.

El entrenamiento se realizó durante 40.000 pasos con el commit `5c82a505` (etiquetado como "stage progress feedback" en la model card). El dataset de entrenamiento es local y no está publicado en el Hub, por lo que no se puede verificar su composición, número de episodios ni diversidad de escenarios. No se documenta uso de RLHF, DPO ni técnicas de refinamiento posteriores; tampoco se detallan innovaciones adicionales más allá del propio esquema de difusión. La model card incluye un comando de entrenamiento con `--policy.type=act`, lo que sugiere que la plantilla no se adaptó al tipo `diffusion` y debe tratarse con cautela.

## Capacidades

- Generación de trayectorias de acción multimodales para control visuomotor de robots manipuladores.
- Ejecución de tareas de manipulación con contacto rico (agarre, entrega de objetos, ensamblaje), según la motivación del paper de Diffusion Policy.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y grabación de episodios mediante CLI.
- Compatibilidad con robots tipo `so100_follower` según el ejemplo de evaluación de la model card.
- Control condicionado por observaciones visuales y estado proprioceptivo del robot.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general, audio ni razonamiento simbólico.

## Casos de uso

- Entrega de objetos entre humano y robot (handover): el nombre del checkpoint y del dataset sugieren entrenamiento específico para pasar objetos; la naturaleza generativa de la política ayuda a manejar la variabilidad de posiciones de la mano humana.
- Manipulación con contacto en entornos controlados: tareas de inserción o ensamblaje donde las políticas deterministas fallan por rigidez; Diffusion Policy modela la multimodalidad de las acciones.
- Investigación en aprendizaje por imitación: reproducción de experimentos de Diffusion Policy dentro de LeRobot con un checkpoint preentrenado como punto de partida.
- Evaluación comparativa de políticas: uso como línea base en estudios que comparen ACT, TDMPC u otras políticas de LeRobot frente a difusión.
- Prototipado en robots de bajo coste tipo SO-100: el ejemplo de inferencia apunta a este hardware, adecuado para laboratorios con presupuesto limitado.
- Generación de datos sintéticos de trayectorias: las muestras de difusión pueden emplearse para analizar la distribución de acciones aprendida antes de desplegar en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 271 millones de parámetros en FP32 el peso ronda 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo (8 GB o menos), aunque el consumo real depende del número de pasos de denoización y del tamaño de las observaciones visuales.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento se recomienda al menos una RTX 3090/4090 o superior (A100/H100 para lotes grandes).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB) o superiores; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-progcheck_mix20 | 271 M | no aplica | no publicado | Apache 2.0 | Hugging Face (9 descargas) |
| Políticas ACT en LeRobot | variable | no aplica | depende del entrenamiento | Apache 2.0 | Hub de LeRobot |
| Diffusion Policy original (reference) | variable | no aplica | publicado en paper | MIT (repo original) | GitHub / paper |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay métricas de éxito, tasas de error ni evaluaciones publicadas; el rendimiento real es desconocido.
- El dataset de entrenamiento es local y no está en el Hub, lo que impide auditar la composición, los sesgos y la cobertura de escenarios.
- El nombre del checkpoint sugiere un entrenamiento específico (handover con comprobación de progreso); generalizar a otras tareas requerirá reentrenamiento.
- La model card contiene inconsistencias: el comando de entrenamiento usa `--policy.type=act` pese a tratarse de un modelo de difusión, y no se documentan hiperparámetros de difusión (pasos, scheduler, horizonte de predicción).
- Sin información sobre idiomas ni sesgos sociales: al no procesar lenguaje, los sesgos relevantes serían de comportamiento físico (por ejemplo, preferencias de agarre aprendidas del demostrador).
- Riesgo de sobreajuste al entorno y al robot concretos del dataset; no se documenta variabilidad de iluminación, posiciones ni objetos.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación dificulta asumir responsabilidades en producción.
- Uso experimental: 9 descargas y 0 likes indican ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-progcheck_mix20
- Dataset referenciado: https://huggingface.co/datasets/wwqcleverghost/v6-handover-curated-cumprog
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
