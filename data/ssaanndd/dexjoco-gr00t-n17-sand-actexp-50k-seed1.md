# ssaanndd/dexjoco-gr00t-n17-sand-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-sand-actexp-50k-seed1` es un fine-tuning del modelo fundacional de robótica GR00T-N1.7-3B de NVIDIA, publicado por el usuario ssaanndd. Está especializado en manipulación diestra de una sola mano robótica (Allegro hand) sobre el benchmark DexJoCo, con seis tareas de brazo único y un espacio de acción de 22 dimensiones. El checkpoint corresponde a la variante "SaND" del recipe de fine-tuning, ejecutada con semilla 1.

El modelo deriva del backbone de NVIDIA GR00T-N1.7-3B (arquitectura de visión-lenguaje-acción con cabeza de acción) y se entrega como modelo completo (backbone más cabeza de acción) en formato safetensors. El entrenamiento acumula 50k pasos desde el modelo base (30k en la etapa de "action expert" propia de esta variante, batch global de 128). El repo pesa 12,6 GB e incluye los directorios `experiment_cfg/` y `processor/` con las estadísticas de normalización y configuración usadas en entrenamiento.

Es relevante ahora porque forma parte de una colección de checkpoints experimentales que comparan el fine-tuning plano de GR00T-N1.7 frente a variantes con la técnica "sand", lo que permite evaluar el impacto de modificaciones en la cabeza de acción en tareas de manipulación diestra. No tiene descargas ni likes (0 en ambos indicadores), por lo que debe considerarse un artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción derivada de NVIDIA GR00T-N1.7-3B (base de 3B parámetros) con cabeza de acción adaptada por SaND |
| Parametros totales | No disponible (el repo pesa 12,6 GB; el modelo base tiene 3B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de robótica, sin metadatos de idioma) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de 3B parámetros que combina un backbone de visión-lenguaje con una cabeza de acción para generar trayectorias de control. El fine-tuning se realizó sobre DexJoCo con la mano Allegro, cubriendo seis tareas de brazo único y un espacio de acción de 22 dimensiones. El checkpoint entregado es el paso 30000 de esta ejecución (que suma 50k pasos acumulados desde el modelo base), con batch global de 128.

La variante "sand" introduce modificaciones en la cabeza de acción (SaND action-head), cuyo código no está incluido y se anuncia para publicación junto con el paper. La nomenclatura `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}` permite comparar este checkpoint con las líneas base `base` (fine-tuning plano de GR00T-N1.7) de la misma colección. No se detallan en la model card ni la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica diestra de una sola mano (Allegro hand).
- Control en 22 dimensiones de acción sobre seis tareas de brazo único del benchmark DexJoCo.
- Procesamiento multimodal visión-lenguaje heredado del backbone GR00T-N1.7-3B.
- Integración con el pipeline de robótica de GR00T mediante los directorios de configuración `experiment_cfg/` y `processor/` incluidos.
- Capacidad de comparación controlada dentro de la colección (variante SaND frente a variantes base con semillas emparejadas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo para este checkpoint especializado.

## Casos de uso

- Investigación en manipulación diestra: evaluar el efecto de la cabeza de acción SaND frente a la línea base de GR00T-N1.7 en las seis tareas de DexJoCo con semilla 1.
- Reproducción de experimentos: usar el checkpoint y las estadísticas de normalización de `processor/` para replicar resultados de la colección con el código SaND anunciado en el paper.
- Política de control offline: desplegar el modelo como política de acción en entornos de simulación DexJoCo para generar comparativas cuantitativas entre checkpoints.
- Estudio de semillas: comparar `seed1` con otras semillas de la misma colección para analizar varianza de entrenamiento.
- Benchmark de referencia para nuevas cabezas de acción: emplear este checkpoint como punto de partida para desarrollar variantes propias de la cabeza de acción.
- Análisis de normalización: extraer las estadísticas de `processor/` para validar preprocesados de entrada en tareas de 22-D de acción.
- Docencia e investigación: servir como ejemplo de fine-tuning de un VLA de 3B parámetros sobre un benchmark robótico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 12,6 GB en safetensors; el checkpoint es modelo completo (backbone y cabeza de acción), por lo que la inferencia requiere cargar todos los pesos.
- No se proporcionan requisitos específicos de VRAM. Como referencia general, un modelo completo de 3B parámetros en fp16 ocuparía en torno a 6-7 GB de pesos, pero la cabeza de acción adicional y el preprocesado pueden aumentarlo.
- No se especifican GPUs recomendadas por el autor.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) porque es un modelo de robótica, no de texto generativo; el despliegue previsto es el runtime de GR00T.
- Latencia y throughput no disponibles.
- No se indica si cabe en GPU de consumo; no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-actexp-50k-seed1 | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Variantes `base` de la colección dexjoco-gr00t-n17 | No disponible | No disponible | No disponible | NVIDIA Open Model License | Colección del autor |
| Variantes `sand` emparejadas (otras semillas) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Colección del autor |

No se han documentado métricas comparativas en la información proporcionada; la comparación queda limitada al emparejamiento de arquitectura, receta y licencia.

## Limitaciones y advertencias

- La variante SaND requiere el código de la cabeza de acción SaND, aún no publicado, para su carga; sin él el checkpoint no es utilizable de forma directa.
- No se proporcionan métricas de rendimiento ni de éxito en tareas, por lo que no hay evidencia publicada de su calidad.
- Licencia NVIDIA Open Model License con condiciones específicas; revisar el acuerdo antes de uso comercial o redistribución.
- Especialización estrecha: seis tareas de brazo único con mano Allegro y acción de 22-D; no es un modelo generalista.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de dominio.
- Ausencia total de descargas y likes; artefacto sin validación por la comunidad.
- No se detalla la composición del dataset ni datos de entrenamiento más allá de los pasos y el batch size.
- No hay información sobre cuantización, context window ni idiomas.

## Enlaces

- [Hugging Face - ssaanndd/dexjoco-gr00t-n17-sand-actexp-50k-seed1](https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-actexp-50k-seed1)
- [Modelo base - nvidia/GR00T-N1.7-3B](https://huggingface.co/nvidia/GR00T-N1.7-3B)
- [NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
