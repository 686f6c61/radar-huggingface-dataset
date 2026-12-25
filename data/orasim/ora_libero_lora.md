# OraSim/ora_libero_lora

## Resumen

OraSim/ora_libero_lora es un adaptador LoRA de rango 32 sobre el modelo base lerobot/ora, un modelo vision-language-action (VLA) orientado a robótica. Lo desarrolla el equipo OraSim y está especializado en el benchmark LIBERO, un conjunto de tareas de manipulación robótica que evalúa la capacidad de un agente para ejecutar instrucciones en entornos simulados. El adaptador se ha entrenado con la misma receta que el ajuste completo OraSim/ora_libero: un códec de acciones específico de LIBERO (OraSim/ora_libero_codec), un paso por conversación, aumento de imágenes de openpi y 6.000 pasos de entrenamiento.

La relevancia de este adaptador radica en que reduce drásticamente los requisitos de memoria GPU para entrenar respecto al ajuste completo, manteniendo un rendimiento casi idéntico en el benchmark LIBERO estándar (95,8 frente a 96,5 de media). Sin embargo, en escenarios no familiares del benchmark LIBERO-MAX la brecha se amplía hasta 18 puntos, por lo que el ajuste completo sigue siendo preferible cuando la memoria no es una restricción.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, ocupa 0,4 GB en el repositorio y se integra en el ecosistema LeRobot. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA); arquitectura interna no disponible |
| Parametros totales | no disponible (adaptador LoRA de rango 32 sobre lerobot/ora) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 aplicado sobre el modelo base lerobot/ora, un modelo vision-language-action para robótica. El adaptador se entrena con la misma receta que el ajuste completo OraSim/ora_libero: se emplea un códec de acciones específico para LIBERO (OraSim/ora_libero_codec, cargado desde el Hub junto con el adaptador), un paso por conversación, aumento de imágenes de openpi y un total de 6.000 pasos de entrenamiento. El objetivo del adaptador es reducir el consumo de memoria GPU durante el entrenamiento frente al ajuste completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de lerobot/libero, ni sobre el uso de RLHF o DPO. La inferencia reportada por el autor utiliza 8 chunks muestreados con temperatura 1,0 y promediados, con replanificación en cada paso.

## Capacidades

- Control robótico guiado por instrucciones en entornos simulados del benchmark LIBERO (tareas Spatial, Object, Goal y LIBERO-10).
- Modelo vision-language-action: procesa observaciones visuales y produce acciones motoras.
- Ejecución de tareas de manipulación en simulación con replanificación por paso.
- Evaluación en escenarios no familiares mediante LIBERO-MAX (construido sobre LIBERO-PRO).
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos especiales como thinking o visión general fuera del contexto robótico.

## Casos de uso

- Evaluación de políticas robóticas en simulación: el adaptador permite reproducir los resultados del benchmark LIBERO con la receta de inferencia del autor (8 chunks a temperatura 1,0, replanificación por paso) para comparar políticas VLA.
- Entrenamiento con recursos GPU limitados: al ser un LoRA de rango 32, reduce la memoria necesaria para ajustar el modelo base lerobot/ora en tareas de manipulación, lo que facilita experimentar en GPUs de menor capacidad.
- Investigación en transferencia a escenarios no familiares: LIBERO-MAX permite medir la degradación del adaptador (42,2 en Base, 30,6 en Dynamic) frente al ajuste completo, útil para estudiar generalización de políticas VLA.
- Prototipado rápido de políticas de manipulación: el adaptador se carga junto con el códec OraSim/ora_libero_codec desde el Hub, lo que simplifica la puesta en marcha de experimentos en el ecosistema LeRobot.
- Reproducción de experimentos: las curvas de entrenamiento publicadas en wandb y el código en GitHub permiten replicar el pipeline de ajuste y evaluación.
- Línea base para comparativas de eficiencia: sirve como referencia de compromiso entre coste de entrenamiento y rendimiento en LIBERO frente al ajuste completo.

## Benchmarks y rendimiento

| Benchmark | LoRA (este adaptador) | Ajuste completo (OraSim/ora_libero) |
|---|---|---|
| LIBERO, 2.000 episodios (media) | 95,8 | 96,5 |
| LIBERO Spatial | 98,0 | 97,6 |
| LIBERO Object | 98,6 | 99,6 |
| LIBERO Goal | 96,4 | 96,4 |
| LIBERO-10 | 90,2 | 92,4 |
| LIBERO-MAX Base (800 casos) | 42,2 | 60,4 |
| LIBERO-MAX Dynamic (800 casos) | 30,6 | 46,9 |

Condiciones de inferencia reportadas: 8 chunks muestreados a temperatura 1,0 y promediados, con replanificación en cada paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ecosistema LeRobot (librería lerobot); el autor proporciona el comando de evaluación `python -m ora_ft.eval_libero` desde el repositorio github.com/yunbeiz/OraSim.
- Latencia y throughput: no disponibles.
- El adaptador ocupa 0,4 GB en el repositorio, aunque el modelo base lerobot/ora debe cargarse adicionalmente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento LIBERO (media) | LIBERO-MAX Base / Dynamic | Licencia |
|---|---|---|---|---|---|---|
| OraSim/ora_libero_lora | LoRA rango 32 sobre lerobot/ora | no disponible | no disponible | 95,8 | 42,2 / 30,6 | apache-2.0 |
| OraSim/ora_libero | Ajuste completo sobre lerobot/ora | no disponible | no disponible | 96,5 | 60,4 / 46,9 | no disponible en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- En escenarios no familiares de LIBERO-MAX el adaptador pierde hasta 18 puntos frente al ajuste completo (42,2 frente a 60,4 en Base; 30,6 frente a 46,9 en Dynamic); el autor recomienda el ajuste completo salvo que la memoria sea la restricción.
- El adaptador requiere cargar el códec OraSim/ora_libero_codec desde el Hub junto con el adaptador; no es autónomo.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos habituales de dicha licencia.
- Los resultados reportados corresponden a simulación (LIBERO); no se dispone de evidencia de transferencia a robots físicos.
- No se dispone de datos sobre cuantización ni sobre requisitos de hardware para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OraSim/ora_libero_lora
- Modelo base: https://huggingface.co/lerobot/ora
- Ajuste completo: https://huggingface.co/OraSim/ora_libero
- Códec de acciones: https://huggingface.co/OraSim/ora_libero_codec
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Código: https://github.com/yunbeiz/OraSim
- Curvas de entrenamiento: https://wandb.ai/yunbei-zhang/OraSim
