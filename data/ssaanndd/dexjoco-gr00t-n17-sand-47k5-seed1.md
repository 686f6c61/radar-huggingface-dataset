# ssaanndd/dexjoco-gr00t-n17-sand-47k5-seed1

## Resumen

`dexjoco-gr00t-n17-sand-47k5-seed1` es un ajuste fino (fine-tuning) de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robótica con arquitectura de vision-language-action (VLA) orientado a manipulación diestra. Lo publica el usuario `ssaanndd` como parte de una colección experimental de checkpoints sobre el benchmark DexJoCo, centrada en tareas de manipulación con mano Allegro y acciones de 22 dimensiones.

El modelo parte de los pesos de `nvidia/GR00T-N1.7-3B` (aproximadamente 3.000 millones de parámetros según el nombre del modelo base) y se ha entrenado de forma acumulada durante 47.500 pasos con un batch global de 128, sobre 6 tareas de un solo brazo del benchmark DexJoCo. La variante `sand` incorpora una cabeza de acción modificada (SaND) cuyo código se publicará junto al paper; la variante `base` es el ajuste fino estándar.

Su relevancia radica en que permite comparar, con la misma receta y distintos seeds, el efecto de la modificación SaND frente al ajuste fino convencional de GR00T-N1.7 sobre tareas de manipulación diestra, lo que resulta útil para investigación en políticas robóticas y reproducibilidad de experimentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T-N1.7 (detalles internos no disponibles en la model card) |
| Parámetros totales | No disponible (el modelo base se denomina GR00T-N1.7-3B, ~3B según su nombre; no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |
| Pipeline | robotics |
| Tamaño del repo | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Batch global de entrenamiento | 128 |
| Pasos acumulados | 47.500 (checkpoint-47500) |
| Tareas de entrenamiento | DexJoCo, mano Allegro, 6 tareas de un solo brazo (acción de 22 dimensiones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica del tipo vision-language-action que combina un backbone de visión-lenguaje con una cabeza de acción que produce comandos motores. La model card no detalla la arquitectura interna (número de capas, tipo de atención, tokenizador de acciones, etc.), por lo que esos datos deben consultarse en la documentación del modelo base.

El ajuste fino se realizó sobre el benchmark DexJoCo con mano Allegro y 6 tareas de manipulación de un solo brazo, con un espacio de acción de 22 dimensiones. Se entrenaron 47.500 pasos acumulados con batch global de 128, partiendo de los pesos de GR00T-N1.7-3B. Esta variante (`sand`) aplica la modificación SaND en la cabeza de acción; la receta es idéntica a la de `sand-47k5` pero con seed de datos 1, lo que permite medir varianza entre seeds. El checkpoint publicado es el modelo final completo (`checkpoint-47500`), incluyendo backbone y cabeza de acción en safetensors.

El repositorio incluye los directorios `experiment_cfg/` (configuraciones de GR00T) y `processor/` (estadísticas de normalización usadas en entrenamiento), con las rutas locales reemplazadas por rutas relativas. Cargar las variantes SaND requiere el código de la cabeza de acción SaND, que se publicará junto al paper.

## Capacidades

- Generación de acciones motoras para manipulación robótica diestra (22-D) a partir de observaciones visuales y contexto de tarea.
- Control de políticas para 6 tareas de un solo brazo del benchmark DexJoCo con mano Allegro.
- Integración en pipelines de robótica basados en GR00T (configuraciones y normalización incluidas en el repo).
- Ajuste fino adicional sobre el checkpoint publicado (es un modelo base para experimentos, no un modelo de propósito general).
- Capacidades de visión-lenguaje heredadas de GR00T-N1.7-3B (no detalladas en la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; no disponibles.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como política de referencia para evaluar tareas de DexJoCo con mano Allegro y comparar frente a las variantes `base` y otros seeds.
- Reproducción de experimentos SaND: cargar el modelo con el código de la cabeza SaND (cuando se publique) para replicar los resultados del paper y medir el efecto de la modificación frente al ajuste fino estándar.
- Ajuste fino adicional en tareas propias: partir de este checkpoint (backbone + action head) para especializar la política en nuevas tareas de manipulación con espacio de acción de 22-D.
- Evaluación de robustez entre seeds: comparar `seed1` con otros seeds de la misma receta para estimar la varianza del entrenamiento y la estabilidad de la política.
- Benchmarking de políticas VLA: emplear el modelo como baseline en comparativas de políticas robóticas sobre DexJoCo, junto a `dexjoco-gr00t-n17-base-47k5` y `dexjoco-gr00t-n17-sand-47k5`.
- Simulación y planificación en entornos robóticos: integrar la política en simuladores compatibles con GR00T para generar trayectorias de manipulación antes de transferir a hardware real.
- Docencia y formación en robótica: usar el repo (con `experiment_cfg/` y `processor/`) como ejemplo completo de un pipeline de fine-tuning de un modelo VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de DexJoCo ni comparativas numéricas frente a las variantes `base` o `sand-47k5`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de ~3B parámetros en fp16 requiere del orden de 6-8 GB solo para pesos, más memoria para observaciones visuales y buffers de acción; no se ha verificado con datos del autor.
- GPU recomendadas: no disponibles. Para un modelo de esta categoría suelen emplearse A100, H100 o L40S en entrenamiento; para inferencia, GPUs consumer de gama alta (RTX 4090, RTX 3090) podrían ser suficientes en fp16, pero no hay confirmación del autor.
- Cabe en consumer GPU: probable en GPUs de 24 GB o más en fp16, no confirmado.
- Opciones de despliegue: no documentadas. El repo usa el stack de GR00T (configuraciones en `experiment_cfg/` y `processor/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el formato habitual para modelos VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5-seed1` (este) | ~3B (según nombre del base, no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (15 descargas) |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | ~3B (mismo base) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección) |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | ~3B (mismo base) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |

La comparativa se limita a los checkpoints de la misma colección y al modelo base, ya que no hay datos de rendimiento publicados para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de GR00T-N1.7-3B hereda los sesgos del modelo base, no detallados aquí.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero una política VLA puede producir acciones erróneas o inseguras fuera de la distribución de entrenamiento (6 tareas de DexJoCo con mano Allegro).
- Limitaciones de contexto o idioma: el modelo está especializado en un espacio de acción de 22-D y en tareas de manipulación de un solo brazo; no se documenta soporte multilingüe ni de contexto largo.
- Restricciones de licencia: NVIDIA Open Model License; el uso comercial y la redistribución están sujetos a los términos de dicha licencia, que deben revisarse antes de producción.
- Dependencia de código externo: cargar las variantes SaND requiere el código de la cabeza de acción SaND, que aún no se ha publicado (se liberará con el paper).
- Checkpoint experimental: 47.500 pasos acumulados, batch global 128, seed 1; no hay métricas de éxito publicadas que respalden su rendimiento en tareas reales.
- Tamaño del repo de 12,6 GB: requiere espacio en disco y ancho de banda considerables para descarga y carga.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante SaND de referencia: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Variante base de referencia: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
