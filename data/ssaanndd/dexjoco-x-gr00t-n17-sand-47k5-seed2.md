# ssaanndd/dexjoco-x-gr00t-n17-sand-47k5-seed2

## Resumen

`dexjoco-x-gr00t-n17-sand-47k5-seed2` es un checkpoint de robótica derivado por fine-tuning de NVIDIA GR00T-N1.7-3B, un modelo de política visuomotora de 3.000 millones de parámetros orientado a manipulación robótica generalista. El autor (`ssaanndd`) lo entrena sobre DexJoCo-X con la mano Inspire y tres tareas con acciones de 12 dimensiones, aplicando la receta denominada SaND (variante `sand`) con semilla de datos 2 y un único GPU.

El checkpoint corresponde al paso 47.500 de su propia ejecución (47k5 acumulados desde el modelo base) y se publica como modelo completo: backbone más cabeza de acción, en formato safetensors, con los ficheros de configuración `experiment_cfg/` y `processor/` incluidos. Su relevancia es acotada pero concreta: sirve como referencia reproducible para comparar la receta SaND frente al fine-tuning plano (`base`) del mismo modelo base y presupuesto de pasos.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados en la información disponible y sujeto a la NVIDIA Open Model License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de NVIDIA GR00T-N1.7-3B; política visuomotora con backbone y cabeza de acción) |
| Parámetros totales | 3B (según el modelo base `nvidia/GR00T-N1.7-3B`; el recuento del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, no de diálogo) |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo de 3B parámetros para robótica con pipeline `robotics`, y se ajusta mediante fine-tuning supervisado sobre el conjunto DexJoCo-X, configurado con la mano Inspire, tres tareas y un espacio de acción de 12 dimensiones. El checkpoint publicado es el modelo final de la ejecución (`checkpoint-47500`), con un tamaño de lote global de 128 y entrenamiento en una sola GPU.

La receta `sand` (SaND) se aplica sobre el fine-tuning estándar y afecta a la cabeza de acción: la model card indica explícitamente que cargar las variantes SaND requiere el código de cabeza de acción de SaND, que se publicará junto con el artículo. La variante `base` es el fine-tuning plano de GR00T-N1.7 sin SaND. El autor documenta la convención de nombres `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}` y recomienda comparar contra las líneas base emparejadas de la misma colección. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones para manipulación diestra con la mano Inspire.
- Ejecución de tres tareas definidas en el entorno DexJoCo-X.
- Política visuomotora derivada de GR00T-N1.7-3B (integración de observaciones visuales y estado del robot).
- Carga como modelo completo: backbone y cabeza de acción en un único checkpoint safetensors.
- Reproducibilidad de la receta: se incluyen `experiment_cfg/` y `processor/` con configuraciones GR00T y estadísticas de normalización usadas en el entrenamiento (rutas locales convertidas a relativas).
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión generalista, audio ni modo de pensamiento.

## Casos de uso

- Evaluación comparativa de recetas de fine-tuning: el checkpoint sirve para medir el efecto de SaND frente al fine-tuning plano (`ssaanndd/dexjoco-x-gr00t-n17-base-47k5`) con idéntico presupuesto de pasos (47k5) y lote global 128, aislando la contribución de la cabeza de acción.
- Reproducción de experimentos de manipulación diestra: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, permite reconstruir el pipeline de inferencia sobre DexJoCo-X con la mano Inspire y acciones de 12 dimensiones.
- Estudio de sensibilidad a la semilla de datos: la variante `seed2` se compara con `sand-47k5` (semilla 1) para estimar la varianza del entrenamiento en una sola GPU.
- Punto de partida para fine-tuning posterior: al ser un modelo completo en safetensors, puede reajustarse a nuevas tareas de manipulación con la misma interfaz de acción de 12-D.
- Validación de integración de código de cabeza de acción: sirve como caso de prueba para el código SaND cuando se publique con el artículo, verificando la carga de pesos y la coherencia de las normalizaciones.
- Referencia interna de laboratorio: con 0 descargas y publicación reciente, su uso realista es como artefacto de trazabilidad experimental dentro de un grupo de investigación, no como modelo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 3B parámetros en fp16 requiere aproximadamente 6 GB solo para pesos, más el estado del entorno y el búfer de observaciones; el repo ocupa 12,6 GB en disco.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU, sin especificar el modelo.
- Cabe en GPU de consumo: no confirmado; no hay datos de cuantización ni de requisitos mínimos publicados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La carga requiere el código de cabeza de acción de SaND (pendiente de publicación) y las configuraciones de `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5-seed2` (este) | 3B (base) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face, 0 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | 3B (base) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face (línea base emparejada, fine-tuning plano) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | 3B (base) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face (misma receta SaND, semilla de datos 1) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face (modelo base) |

La comparación relevante es interna a la colección del autor: mismo modelo base, mismo número de pasos acumulados (47k5), mismo lote global (128) y misma GPU única; las diferencias son la receta (`sand` frente a `base`) y la semilla de datos (2 frente a 1).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo para este checkpoint.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización fuera de distribución en las tres tareas y la morfología de mano (Inspire) vistas en entrenamiento.
- Limitaciones de alcance: el modelo está especializado en DexJoCo-X con acciones de 12 dimensiones; no se documenta su comportamiento en otras morfologías, tareas o espacios de acción.
- Dependencia de código no publicado: cargar las variantes SaND exige el código de cabeza de acción de SaND, que se publicará con el artículo; hasta entonces el checkpoint no es directamente utilizable.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, que no es una licencia permisiva estándar; debe revisarse antes de cualquier uso comercial o redistribución.
- Caveat de producción: 0 descargas, 0 likes, publicación reciente y ausencia total de benchmarks; no hay evidencia pública de rendimiento que respalde su uso fuera de experimentación.
- Recuento de parámetros no verificado: el tamaño de 3B procede del nombre del modelo base, no de una verificación de los pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5-seed2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Línea base emparejada (fine-tuning plano): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND con semilla 1: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
