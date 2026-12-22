# ssaanndd/dexjoco-x-gr00t-n17-base-restart-47k5

## Resumen

`dexjoco-x-gr00t-n17-base-restart-47k5` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, un modelo fundacional visuomotor de 3.000 millones de parámetros orientado a manipulación robótica. El autor (ssaanndd) lo ha ajustado mediante fine-tuning completo sobre DexJoCo-X, un conjunto de tareas de manipulación diestra con la mano Inspire y acciones de 12 dimensiones, partiendo de un checkpoint intermedio (base-20k) de su propia colección.

El modelo es relevante porque documenta un protocolo de entrenamiento reproducible y comparable: fine-tuning completo de 27.500 pasos adicionales con reinicio de la tasa de aprendizaje coseno y SaND desactivado, acumulando 47.500 pasos desde el modelo base. La nomenclatura del repositorio permite compararlo directamente con variantes emparejadas de la misma colección, lo que lo convierte en una referencia útil para investigar el efecto del ajuste fino prolongado y de técnicas como SaND en políticas robóticas.

Al tratarse de un checkpoint de investigación con 15 descargas y sin métricas publicadas, debe considerarse material experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional visuomotor de NVIDIA; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 3B (según el modelo base nvidia/GR00T-N1.7-3B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no aplica la noción habitual de idiomas) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors (backbone + action head completos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robótica que combina un backbone de 3.000 millones de parámetros con una cabeza de acción (action head) que produce comandos motores. El checkpoint incluye tanto el backbone como la cabeza de acción, y el repositorio aporta los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización empleadas en el entrenamiento, con las rutas locales sustituidas por relativas.

El ajuste fino se realizó sobre DexJoCo-X (mano Inspire, 3 tareas, acciones de 12 dimensiones). La receta parte de un checkpoint base-20k (fine-tuning completo de 20.000 pasos) y aplica 27.500 pasos adicionales de fine-tuning completo con reinicio de la tasa de aprendizaje coseno y SaND desactivado, con un tamaño de lote global de 128. En total, 47.500 pasos acumulados desde GR00T-N1.7-3B; este checkpoint corresponde al paso 27.500 de su propia ejecución (`checkpoint-27500`). No se dispone de información sobre el volumen de datos, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas para manipulación diestra: el modelo produce comandos de 12 dimensiones para la mano Inspire en las tareas de DexJoCo-X.
- Control visuomotor: al derivar de GR00T-N1.7, se espera que procese observaciones visuales y de estado del robot, aunque la información proporcionada no detalla las modalidades de entrada.
- Fine-tuning sobre tareas específicas: el checkpoint está especializado en las 3 tareas de DexJoCo-X y no se ha validado su generalización a otras tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como punto de partida o referencia para estudiar el efecto del fine-tuning prolongado (47.500 pasos acumulados) frente a checkpoints intermedios como base-20k.
- Comparación controlada de técnicas de ajuste: al existir variantes emparejadas en la misma colección (`dexjoco-x-gr00t-n17-base-47k5`, `dexjoco-x-gr00t-n17-sand-47k5`), el modelo sirve como línea base "base" sin SaND para aislar el impacto de esa técnica.
- Reproducción de experimentos: los directorios `experiment_cfg/` y `processor/` permiten reproducir la normalización y la configuración de entrenamiento en un entorno GR00T local.
- Evaluación de políticas en simulación: cargar el checkpoint en el pipeline de GR00T para ejecutar las 3 tareas de DexJoCo-X con la mano Inspire y medir tasas de éxito.
- Desarrollo de pipelines de robótica con modelos fundacionales: integrar el backbone y la action head en un entorno de control robótico para experimentar con acciones de 12 dimensiones.
- Estudio de estabilidad del entrenamiento: el reinicio de la tasa de aprendizaje coseno a mitad del ajuste (tras base-20k) lo convierte en un caso de estudio sobre recuperación de convergencia en fine-tuning completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 6,9 GB, lo que sugiere pesos en precisión de 16 bits para un modelo de 3B más la cabeza de acción, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en safetensors con configuraciones de GR00T (`experiment_cfg/`, `processor/`), por lo que el despliegue esperado es mediante el stack de GR00T de NVIDIA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-base-restart-47k5 | 3B (no verificado) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face (15 descargas) |
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5 | 3B (no verificado) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face (misma colección) |
| ssaanndd/dexjoco-x-gr00t-n17-sand-47k5 | 3B (no verificado) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face (misma colección; requiere código SaND) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible | nvidia-open-model-license | Hugging Face (modelo base) |

La comparativa relevante es interna a la colección del autor: las variantes `base` y `sand` con los mismos 47.500 pasos acumulados permiten comparar directamente el efecto de SaND, mientras que el checkpoint `restart-47k5` documenta el reinicio de la tasa de aprendizaje.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de robótica entrenado en un conjunto concreto (DexJoCo-X, mano Inspire, 3 tareas), su comportamiento fuera de esa distribución es incierto.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras en entornos físicos; no hay evaluación de seguridad publicada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar sus términos antes de cualquier uso comercial.
- Caveats para producción: el modelo tiene 15 descargas y 0 likes, sin benchmarks ni validación externa; las variantes SaND requieren código de action head aún no publicado (pendiente de la publicación del paper); el recuento de parámetros no está verificado; el checkpoint corresponde al paso 27.500 de su propia ejecución, no al final de la receta completa.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-restart-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
