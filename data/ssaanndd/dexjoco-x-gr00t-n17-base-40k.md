# ssaanndd/dexjoco-x-gr00t-n17-base-40k

## Resumen

`dexjoco-x-gr00t-n17-base-40k` es un ajuste fino completo (full fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas con acciones de 12 dimensiones. Se trata de un checkpoint intermedio de una serie experimental orientada a comparar el ajuste estándar de GR00T-N1.7 (`base`) frente a variantes con SaND (`sand`).

El interés de este checkpoint reside en que forma parte de una colección reproducible de experimentos con receta explícita: 40.000 pasos de entrenamiento, batch global de 128 y programación de learning rate cosenoidal. Incluye los directorios `experiment_cfg/` y `processor/` con las estadísticas de normalización y configuración de GR00T utilizadas durante el entrenamiento, lo que facilita su reproducción y comparación con otros checkpoints de la misma colección.

El repositorio ocupa 6,9 GB y contiene pesos en formato safetensors del modelo completo (backbone más cabeza de acción). La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica de NVIDIA; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, dato no verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de NVIDIA orientado a control y manipulación. La información disponible no detalla la arquitectura interna del backbone ni el diseño de la cabeza de acción, más allá de que el checkpoint contiene el modelo completo (backbone más action head) y que las acciones tienen 12 dimensiones en el entorno DexJoCo-X con la mano Inspire.

El entrenamiento consistió en un ajuste fino completo durante 40.000 pasos con batch global de 128 y learning rate cosenoidal. El checkpoint publicado corresponde al paso 40.000 de su propia ejecución. No se documentan en la información disponible el número de tokens, la composición del dataset, ni el uso de RLHF o DPO (poco habitual en modelos de robótica). La nomenclatura del autor indica que esta variante `base` debe compararse con las variantes `sand` de la misma colección, que requieren el código de la cabeza de acción SaND, pendiente de publicación junto con el paper.

## Capacidades

- Manipulación diestra robótica en el benchmark DexJoCo-X con la mano Inspire.
- Ejecución de tres tareas específicas con acciones de 12 dimensiones.
- Control de política (policy) entrenada mediante ajuste fino supervisado sobre el modelo base GR00T-N1.7-3B.
- Integración con el ecosistema GR00T: incluye `experiment_cfg/` y `processor/` con estadísticas de normalización y configuración de entrenamiento.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes o multilingüismo; el pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- Evaluación comparativa de recetas de ajuste fino: este checkpoint sirve como referencia `base` para medir el efecto de SaND frente al ajuste estándar de GR00T-N1.7 en las mismas tres tareas de DexJoCo-X.
- Reproducción de experimentos de robótica: al incluir `experiment_cfg/` y `processor/` con rutas relativas, permite reproducir la normalización y configuración exactas usadas en el entrenamiento.
- Investigación en manipulación diestra: útil para estudiar el rendimiento de políticas con acciones de 12 dimensiones sobre la mano Inspire en entornos simulados DexJoCo-X.
- Punto de partida para nuevos ajustes finos: al ser un full fine-tune del modelo completo, puede servir como inicialización para transferir a otras tareas de manipulación dentro del mismo dominio.
- Análisis de convergencia: el checkpoint del paso 40.000 permite estudiar el comportamiento de la política tras 40k pasos con batch 128 y LR cosenoidal.
- Validación de pipelines de despliegue GR00T: útil para probar la carga de pesos safetensors y la integración con el stack de inferencia de GR00T antes de pasar a producción o a variantes SaND.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 6,9 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco necesario, pero no se especifica la VRAM requerida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la información proporcionada (el pipeline es `robotics` y el modelo deriva de GR00T-N1.7-3B; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-base-40k` | No disponible (base 3B según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección; requiere código SaND) |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para tres tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no es un modelo de propósito general.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el comportamiento fuera de distribución de la política.
- Limitaciones de contexto o idioma: no aplica / no disponible (modelo de robótica, sin capacidades lingüísticas documentadas).
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar los términos del enlace oficial antes de cualquier uso comercial.
- Las variantes `sand` de la misma colección requieren el código de la cabeza de acción SaND, que aún no se ha publicado; este checkpoint `base` no lo necesita.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo.
- El modelo tiene muy poca tracción en Hugging Face (17 descargas, 0 likes) y no se han publicado métricas de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-40k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint comparable (base, 47k5): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Checkpoint comparable (sand, 47k5): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
