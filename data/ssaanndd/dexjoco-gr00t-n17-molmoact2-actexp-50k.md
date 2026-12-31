# ssaanndd/dexjoco-gr00t-n17-molmoact2-actexp-50k

## Resumen

`dexjoco-gr00t-n17-molmoact2-actexp-50k` es un checkpoint de robótica publicado por el usuario `ssaanndd`, consistente en un ajuste fino de NVIDIA GR00T-N1.7-3B sobre el benchmark DexJoCo para manipulación diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. El modelo resultante tiene 3.150.152.386 parámetros y se distribuye en safetensors con un tamaño de repositorio de 12,6 GB.

El entrenamiento parte de un checkpoint intermedio (`base-ddp-20k`) en el que el backbone queda congelado y solo se entrena la cabeza de acción (action expert) durante 30.000 pasos adicionales, hasta acumular 50.000 pasos desde GR00T-N1.7-3B. La receta emplea un muestreo de flow-matching al estilo MolmoAct2 (reimplementación propia del autor) con 10 muestras temporales estratificadas por observación, sin las variantes SaND warp ni inverse loss.

Su relevancia es metodológica: forma parte de una colección de ablaciones comparativas (variantes `base`, `sand`, `faster` y `molmoact2`) que permiten medir el efecto de distintas estrategias de entrenamiento de la cabeza de acción sobre el mismo backbone robótico, con tamaño de lote global de 128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (vision-language-action, base NVIDIA GR00T-N1.7-3B) con action head de flow-matching |
| Parametros totales | 3.150.152.386 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B: un backbone de visión-lenguaje que procesa la observación (imágenes y contexto) y una cabeza de acción que genera trayectorias de 22 dimensiones para la mano Allegro en tareas de manipulación diestra de un brazo. En esta variante concreta, el backbone permanece congelado y únicamente se optimiza la cabeza de acción.

El ajuste fino se realiza sobre DexJoCo con muestreo de flow-matching al estilo MolmoAct2: por cada observación se generan 10 muestras temporales estratificadas, y las capas de visión-lenguaje se ejecutan una sola vez por observación, de modo que su dropout se comparte entre las 10 muestras. No se aplican SaND warp ni inverse loss. El checkpoint publicado corresponde al paso 30.000 de su propia ejecución (50.000 pasos acumulados desde el modelo base), con lote global de 128 y el modelo completo (backbone más cabeza de acción). El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en entrenamiento, con rutas locales sustituidas por relativas.

## Capacidades

- Generación de acciones robóticas de 22 dimensiones para manipulación diestra con mano Allegro sobre el benchmark DexJoCo.
- Procesamiento de observaciones multimodales (visión y contexto) mediante el backbone de visión-lenguaje de GR00T-N1.7.
- Ejecución de seis tareas de un solo brazo definidas en DexJoCo.
- Muestreo estocástico de trayectorias mediante flow-matching (10 muestras temporales por observación).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.
- No se documentan modos de pensamiento, audio ni otras modalidades adicionales.

## Casos de uso

- Evaluación comparativa de métodos de entrenamiento de cabezas de acción: el checkpoint sirve como referencia `molmoact2` dentro de la colección del autor, permitiendo comparar frente a las variantes `base`, `sand` y `faster` con el mismo backbone y presupuesto de pasos.
- Investigación en manipulación diestra: reproducción de las seis tareas de un solo brazo de DexJoCo con mano Allegro para estudiar la transferencia de GR00T-N1.7 a acciones de 22 dimensiones.
- Ablación de flow-matching con muestras estratificadas: el diseño de 10 muestras temporales por observación con dropout compartido permite analizar el compromiso entre coste de cómputo y diversidad de trayectorias generadas.
- Punto de partida para nuevos ajustes finos: al publicarse el modelo completo (backbone más cabeza) con configuraciones y estadísticas de normalización, puede reutilizarse como inicialización en tareas de manipulación relacionadas.
- Análisis de congelación de backbone: útil para estudiar cuánto rendimiento se obtiene entrenando solo la cabeza de acción sobre un backbone VLA preentrenado.
- Reproducibilidad en robótica open source: el repositorio incluye `experiment_cfg/` y `processor/` con rutas relativas, lo que facilita replicar la normalización y la configuración de entrenamiento en otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3,15 mil millones de parámetros en safetensors a precisión completa (fp32) ocuparía del orden de 12,6 GB solo en pesos, coherente con el tamaño del repositorio; en fp16/bf16 rondaría los 6,3 GB, y en cuantización de 8 bits unos 3,2 GB (estimaciones derivadas del número de parámetros, no datos publicados por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El autor indica que cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que se publicará con el paper; para esta variante `molmoact2` no se detalla el procedimiento de carga.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-molmoact2-actexp-50k | 3.150.152.386 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B (según nombre) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Variantes de la colección del autor (`base`, `sand`, `faster`) | ~3,15B (misma base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd), según nomenclatura de la model card |

No se dispone de datos de rendimiento ni de contexto para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de política robótica el riesgo se traduce en trayectorias de acción incorrectas, no verificadas en este checkpoint.
- Limitaciones de contexto o idioma: no disponible; el modelo está especializado en seis tareas concretas de DexJoCo y no se documenta generalización fuera de ellas.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, derivada de NVIDIA GR00T-N1.7-3B; deben revisarse los términos del acuerdo antes de cualquier uso comercial.
- El checkpoint corresponde al paso 30.000 de su propia ejecución (50.000 acumulados desde el modelo base); no se reportan métricas de éxito en tareas.
- Las variantes SaND de la misma colección requieren código de cabeza de acción aún no publicado; esta variante `molmoact2` es una reimplementación propia del autor, no el método original de MolmoAct2.
- Las rutas locales de `experiment_cfg/` y `processor/` se han sustituido por relativas, por lo que puede ser necesario ajustarlas al cargar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-molmoact2-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
