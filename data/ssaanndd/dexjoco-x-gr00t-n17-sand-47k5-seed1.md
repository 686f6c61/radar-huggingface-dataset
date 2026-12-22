# ssaanndd/dexjoco-x-gr00t-n17-sand-47k5-seed1

## Resumen

`dexjoco-x-gr00t-n17-sand-47k5-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robótica **NVIDIA GR00T-N1.7-3B** publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra (*dexterous manipulation*) sobre el conjunto de datos **DexJoCo-X** con la mano Inspire, cubriendo 3 tareas con un espacio de acciones de 12 dimensiones (12-D action). Se trata de un checkpoint final de un entrenamiento de 47 500 pasos acumulados desde GR00T-N1.7-3B, con tamaño de lote global de 128.

La variante `sand` incorpora la técnica **SaND** (según la propia model card, requiere el código de la cabeza de acción de SaND, que se publicará junto con el artículo). El objetivo es comparar esta variante frente a las líneas base emparejadas del mismo autor (`base-47k5` y `sand-47k5`), por lo que su relevancia es fundamentalmente experimental: sirve para evaluar reproducibilidad y el efecto de SaND en políticas robóticas de manipulación.

El repositorio ocupa 12,6 GB e incluye los pesos completos (backbone + cabeza de acción) en formato safetensors, junto con las configuraciones de GR00T (`experiment_cfg/`) y las estadísticas de normalización (`processor/`). Es un modelo de nicho, con 19 descargas y 0 likes en el momento de la consulta, orientado a investigación en robótica más que a despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica de NVIDIA; backbone + cabeza de acción) |
| Parametros totales | 3B (según el modelo base `nvidia/GR00T-N1.7-3B`; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |
| Pipeline | robotics |
| Tamaño del repositorio | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Dataset de ajuste | DexJoCo-X (mano Inspire, 3 tareas, acción 12-D) |
| Pasos de entrenamiento acumulados | 47 500 (checkpoint-47500) |
| Batch global | 128 |
| Semilla de datos | 1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de **NVIDIA GR00T-N1.7-3B**, un modelo fundacional de robótica de 3 000 millones de parámetros que combina un backbone (modelo base preentrenado) con una **cabeza de acción** específica para generar comandos motores. La model card no detalla la arquitectura interna del backbone ni la composición del dataset de preentrenamiento original, por lo que esos datos figuran como no disponibles.

El ajuste fino se realizó sobre **DexJoCo-X** con la mano Inspire, abarcando 3 tareas y un espacio de acciones de 12 dimensiones. El entrenamiento acumuló 47 500 pasos desde GR00T-N1.7-3B con un batch global de 128, y este checkpoint corresponde al paso 47 500 de su propia ejecución. La variante `sand` aplica la técnica SaND (cuyo código de cabeza de acción se liberará con el artículo); la receta es idéntica a la de `sand-47k5`, cambiando únicamente la semilla de datos (seed 1). El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización empleadas, con rutas locales convertidas a relativas para facilitar la reproducibilidad.

## Capacidades

- Generación de políticas robóticas de manipulación diestra: produce acciones de 12 dimensiones para la mano Inspire en las 3 tareas de DexJoCo-X.
- Control motor de precisión: la cabeza de acción traduce observaciones en comandos motores continuos.
- Ajuste fino reproducible: incluye configuraciones y estadísticas de normalización para replicar el entrenamiento.
- Comparabilidad experimental: pensado para contrastarse con las líneas base `base-47k5` y `sand-47k5`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- **Investigación en manipulación diestra**: usar el checkpoint como referencia para evaluar el efecto de SaND frente a las líneas base emparejadas en las 3 tareas de DexJoCo-X, comparando tasas de éxito y estabilidad de las políticas.
- **Reproducción de experimentos**: gracias a `experiment_cfg/` y `processor/` con rutas relativas, se puede reproducir el pipeline de entrenamiento y validación en un entorno local con la misma semilla (seed 1).
- **Punto de partida para nuevos ajustes finos**: el modelo completo (backbone + cabeza de acción) sirve como inicialización para adaptar políticas a nuevas tareas de manipulación con la mano Inspire.
- **Evaluación de generalización entre semillas**: al existir variantes con distintas semillas, permite medir la varianza del entrenamiento y la robustez de la receta.
- **Integración en simulación robótica**: desplegar la política en entornos simulados (tipo DexJoCo-X) para validar comandos de 12-D antes de transferir a hardware real.
- **Banco de pruebas para código de cabeza de acción**: al requerir el código de SaND, el checkpoint sirve para validar dicha implementación una vez publicada con el artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3B en safetensors sin cuantizar suele requerir del orden de 6-8 GB en fp16, pero el tamaño exacto de los pesos de este repositorio (12,6 GB, incluyendo configuraciones y estadísticas) no permite confirmarlo y el recuento de parámetros no está verificado.
- **GPU recomendadas**: no disponible en la información proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada; dependerá del tamaño real de los pesos y de la precisión de inferencia.
- **Opciones de despliegue**: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El despliegue requiere el stack de GR00T y, para la variante `sand`, el código de la cabeza de acción de SaND.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-sand-47k5-seed1` (este) | 3B (base, no verificado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (19 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | 3B (base, no verificado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (línea base emparejada) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | 3B (base, no verificado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (misma receta, otra semilla) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

La comparativa relevante es interna a la colección del autor: este checkpoint difiere de `sand-47k5` únicamente en la semilla de datos (seed 1) y de `base-47k5` en el uso de SaND. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- **Licencia**: NVIDIA Open Model License, que impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de cualquier despliegue productivo.
- **Dependencia de código externo**: las variantes `sand` requieren el código de la cabeza de acción de SaND, aún no publicado (se liberará con el artículo); sin él, el checkpoint no es directamente utilizable.
- **Alcance muy restringido**: entrenado para 3 tareas concretas de DexJoCo-X con la mano Inspire y acciones de 12-D; no generaliza a otras tareas, morfologías o robots sin nuevo ajuste fino.
- **Riesgo de alucinación**: no aplica en el sentido de lenguaje, pero sí existe riesgo de políticas inestables o acciones fuera de rango en estados no vistos durante el entrenamiento.
- **Sesgos**: no disponibles; el dataset DexJoCo-X puede introducir sesgos de distribución en las condiciones de manipulación.
- **Idiomas**: no aplica (modelo de robótica).
- **Madurez**: 19 descargas y 0 likes; es un artefacto de investigación sin validación comunitaria ni resultados de benchmarks publicados.
- **Recuento de parámetros**: el tamaño de 3B proviene del nombre del modelo base y no está verificado; no debe inferirse VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Línea base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante con otra semilla: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
