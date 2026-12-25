# ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-lowlr-47k5

## Resumen

`ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-lowlr-47k5` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, un modelo fundacional de vision-lenguaje-acción (VLA) orientado a manipulación robótica. El autor, `ssaanndd`, lo ha ajustado mediante fine-tuning completo sobre el conjunto de datos DexJoCo-X con la mano Inspire y tres tareas de manipulación diestra con acciones de 12 dimensiones.

La receta emplea dos etapas de SaND (una variante de ajuste con transformaciones de datos: warping seno suave e inversión de PCA con beta 0,02) sobre el backbone y la cabeza de acción, con un total acumulado de 47,5k pasos desde el modelo base. El checkpoint publicado corresponde al paso 37.500 de su propia ejecución, con batch global de 128 y learning rate de 1e-5 con decaimiento coseno.

Este tipo de checkpoint es relevante para la comunidad de robótica porque demuestra la aplicación de técnicas de aumento/transformación de acciones sobre modelos VLA de 3B parámetros, y permite comparar directamente contra las variantes `base` y `sand` de la misma colección. El repositorio ocupa 12,6 GB en safetensors e incluye las configuraciones de GR00T (`experiment_cfg/` y `processor/`) con las estadísticas de normalización usadas en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica (VLA) basado en NVIDIA GR00T-N1.7-3B; backbone + cabeza de acción |
| Parámetros totales | 3B (según el modelo base GR00T-N1.7-3B; recuento sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica que combina un backbone de visión-lenguaje con una cabeza de acción para generar comandos motores de manipulación. El checkpoint incluye tanto el backbone como la cabeza de acción, y añade la cabeza de acción específica de SaND, cuyo código se publicará junto con el paper.

El entrenamiento es un fine-tuning completo en dos etapas sobre DexJoCo-X (mano Inspire, 3 tareas, acciones de 12 dimensiones). La etapa 2 parte de `sand-fullst1-lowlr-10k` y aplica inversión de PCA con beta 0,02, warping `sine_soft`, learning rate de 1e-5 con schedule coseno durante 37,5k pasos adicionales. El batch global es de 128 y el total acumulado desde GR00T-N1.7-3B es de 47,5k pasos. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones y estadísticas de normalización, con rutas locales convertidas a relativas.

## Capacidades

- Generación de acciones de manipulación robótica diestra (12-D) para la mano Inspire en las tres tareas de DexJoCo-X.
- Control de política VLA: integra observaciones visuales y de lenguaje con la salida de acciones motoras.
- Fine-tuning de dos etapas con transformaciones SaND (inversión PCA y warping seno suave).
- Comparabilidad directa con las variantes `base` y `sand` de la misma colección para ablaciones.
- Carga de configuraciones y estadísticas de normalización incluidas en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no documentadas en la información disponible.

## Casos de uso

- Manipulación diestra con la mano Inspire: el checkpoint está ajustado específicamente para generar acciones de 12 dimensiones en las tres tareas de DexJoCo-X, por lo que puede desplegarse como política de control en entornos simulados o reales con esa configuración de mano.
- Ablación de técnicas de aumento de acciones: al existir variantes `base` y `sand` con el mismo presupuesto de pasos (47k5), este checkpoint sirve para medir el efecto de SaND frente al fine-tuning plano sobre GR00T-N1.7.
- Investigación en modelos fundacionales de robótica: permite reproducir la receta de dos etapas (PCA beta 0,02 + sine_soft, LR 1e-5 coseno) y estudiar su impacto en el rendimiento de la política.
- Evaluación comparativa de checkpoints intermedios: al publicarse el paso 37.500 de su propia ejecución, puede usarse para analizar la evolución del entrenamiento frente a checkpoints finales.
- Punto de partida para nuevos fine-tunings: el modelo completo (backbone + cabeza de acción) en safetensors permite continuar el ajuste sobre otras tareas o morfologías de mano.
- Integración en pipelines de simulación robótica: las configuraciones y estadísticas de normalización incluidas (`experiment_cfg/`, `processor/`) facilitan la carga en entornos de evaluación compatibles con GR00T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,6 GB en safetensors, pero no se documenta el desglose por componente ni requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI u otras); la carga requiere el código de la cabeza de acción SaND, que se publicará con el paper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-lowlr-47k5` | 3B (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | 3B (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | 3B (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado en la model card) |
| `nvidia/GR00T-N1.7-3B` | 3B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

Las variantes `base` y `sand` de la misma colección comparten presupuesto de pasos acumulados (47k5) y configuración de datos, lo que permite una comparación controlada del efecto de SaND. El modelo base NVIDIA GR00T-N1.7-3B es el punto de partida común.

## Limitaciones y advertencias

- El checkpoint está ajustado exclusivamente a DexJoCo-X con la mano Inspire y tres tareas; su generalización a otras morfologías, tareas o entornos no está documentada.
- La carga de las variantes SaND requiere el código de la cabeza de acción, que aún no se ha publicado (se anuncia con el paper); sin él, el modelo no es directamente utilizable.
- El recuento de parámetros (3B) proviene del modelo base y está marcado como no verificado; no debe inferirse VRAM a partir de él.
- El repositorio ocupa 12,6 GB, pero no se documentan requisitos de memoria ni latencias de inferencia.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial y obligaciones adicionales; debe revisarse antes de cualquier despliegue en producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; al tratarse de un modelo de robótica, el riesgo principal es de ejecución física incorrecta en entornos reales.
- El checkpoint corresponde al paso 37.500 de su propia ejecución, no al final del entrenamiento acumulado (47,5k); debe tenerse en cuenta al comparar con otros checkpoints de la colección.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-lowlr-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Variante base de la colección: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante sand de la colección: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
