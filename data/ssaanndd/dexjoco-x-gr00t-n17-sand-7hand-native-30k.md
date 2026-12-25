# ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-native-30k

## Resumen

`dexjoco-x-gr00t-n17-sand-7hand-native-30k` es un ajuste fino (fine-tune) del modelo fundacional de robótica **GR00T-N1.7-3B** de NVIDIA, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark **DexJoCo-X**, concretamente en 7 manos diestras y 3 tareas con un espacio de acción de 32 dimensiones, manteniendo el orden articular por mano del dataset original.

La receta de entrenamiento emplea una técnica denominada **SaND**, un ajuste completo (full fine-tune) sobre el backbone y la cabeza de acción, con 30 000 pasos acumulados desde el checkpoint base `nvidia/GR00T-N1.7-3B`, batch global de 128 y semilla 42. Los primeros 10 000 pasos usan una tau independiente de 0,5. El checkpoint publicado corresponde al paso 30 000 de su propia ejecución.

Es relevante porque documenta una variante experimental (SaND) frente a los ajustes finos convencionales de GR00T, y porque el autor distribuye configuraciones y estadísticas de normalización (`experiment_cfg/`, `processor/`) para reproducir el pipeline. Su uso está sujeto a la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica de NVIDIA; detalles de arquitectura interna no disponibles en la información proporcionada) |
| Parametros totales | 3B (según el modelo base `nvidia/GR00T-N1.7-3B`; el recuento de parámetros del repositorio está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no aplica en el sentido habitual de LLM) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 12,6 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pasos de entrenamiento acumulados | 30 000 |
| Batch global | 128 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo parte de **GR00T-N1.7-3B**, un modelo fundacional de robótica de NVIDIA orientado a control y manipulación. El fine-tune cubre el modelo completo: backbone más cabeza de acción (*action head*), y se entrena sobre el benchmark **DexJoCo-X** con 7 manos diestras y 3 tareas, con un espacio de acción de 32 dimensiones que respeta el orden articular por mano del dataset original.

La receta **SaND** aplica un ajuste completo durante 30 000 pasos con batch global de 128 y semilla 42. Los primeros 10 000 pasos emplean una tau independiente de 0,5. El checkpoint publicado es el paso 30 000 de su propia ejecución. El autor indica que cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que se publicará junto con el artículo. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales sustituidas por relativas.

## Capacidades

- Control robótico de manipulación diestra sobre 7 manos, con salidas de acción de 32 dimensiones.
- Ejecución de 3 tareas del benchmark DexJoCo-X bajo la configuración de entrenamiento publicada.
- Ajuste completo del backbone y de la cabeza de acción, no solo de adaptadores.
- Integración con el ecosistema GR00T de NVIDIA mediante las configuraciones y estadísticas de normalización incluidas.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes ni multilingüismo; el pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- **Evaluación reproducible de manipulación diestra en DexJoCo-X**: el checkpoint corresponde al paso 30 000 de una ejecución con semilla 42 y batch 128, lo que permite reproducir y comparar resultados frente a las líneas base emparejadas de la misma colección.
- **Comparación de recetas de ajuste fino (SaND frente a ajuste convencional)**: el autor publica variantes `base` y `sand` con la misma nomenclatura; este modelo sirve para medir el efecto de SaND sobre el rendimiento en las 3 tareas de DexJoCo-X.
- **Investigación en control con espacio de acción de 32 dimensiones**: útil para estudiar políticas que operan sobre 7 manos con orden articular nativo por mano, sin reordenar las articulaciones.
- **Punto de partida para nuevos fine-tunes**: al ser un ajuste completo sobre GR00T-N1.7-3B con configuraciones y normalización incluidas, puede reutilizarse como inicialización en experimentos con otras tareas o configuraciones de mano.
- **Validación de pipelines GR00T en entornos de laboratorio**: las carpetas `experiment_cfg/` y `processor/` con rutas relativas facilitan montar el pipeline de inferencia y comprobar la coherencia de las estadísticas de normalización.
- **Estudio de sensibilidad a la tau independiente**: los primeros 10 000 pasos con tau de 0,5 permiten analizar el efecto de ese hiperparámetro en la convergencia de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB, pero el recuento de parámetros está sin verificar y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card. La carga de las variantes SaND requiere el código de la cabeza de acción de SaND, pendiente de publicación con el artículo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-sand-7hand-native-30k` | 3B (base, sin verificar) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (`nvidia`) |
| Variantes `base` de la misma colección (ajuste convencional de GR00T-N1.7) | 3B (base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de código no publicado**: cargar las variantes SaND exige el código de la cabeza de acción de SaND, que se publicará con el artículo; hasta entonces el checkpoint no es directamente utilizable en inferencia estándar.
- **Alcance muy restringido**: entrenado solo para 7 manos y 3 tareas de DexJoCo-X; no hay evidencia de generalización fuera de esa configuración.
- **Licencia**: NVIDIA Open Model License, con condiciones adicionales respecto a licencias abiertas estándar; revisar antes de uso comercial o redistribución.
- **Recuento de parámetros sin verificar**: el tamaño de 3B procede del nombre del modelo base; no se debe derivar VRAM ni requisitos de memoria del tamaño del repositorio.
- **Sin datos de benchmarks**: no hay métricas publicadas que permitan evaluar la calidad del ajuste frente a las líneas base.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- **Idiomas y contexto**: no aplican en el sentido de un LLM, pero tampoco se documentan; no asumir capacidades de texto o multilingüismo.
- **Riesgo de sobreajuste al benchmark**: 30 000 pasos sobre 3 tareas concretas pueden limitar la transferencia a entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-native-30k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
