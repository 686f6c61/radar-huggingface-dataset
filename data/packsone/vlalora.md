# packsone/vlalora

## Resumen

`packsone/vlalora` es un adaptador LoRA de bajo rango para el modelo base Octo-Small 1.5, un modelo de visión-lenguaje-acción (VLA) orientado a control robótico. Lo publica el usuario `packsone` como artefacto final de un proyecto de curso sobre fine-tuning ligero de VLAs, y no redistribuye los pesos base: el adaptador debe cargarse junto al checkpoint de Octo-Small 1.5 en el paso 300000.

El adaptador se ha entrenado sobre el entorno SimplerEnv con tareas de manipulación del robot WidowX (por ejemplo, `widowx_spoon_on_towel` y `widowx_put_eggplant_in_basket`). Se trata de un LoRA de rango 8 y alpha 16 aplicado únicamente a las proyecciones query y value del transformer de Octo, con 147.456 parámetros entrenables y 5.000 pasos de entrenamiento con semilla fija 42.

El repositorio (0,6 GB) incluye el checkpoint completo en formato Orbax, el adaptador independiente en `lora_adapter.npz`, estadísticas de normalización y dataset, configuración de entrenamiento, metadatos LoRA, métricas y vídeos de evaluación comparativos base/final. Es relevante como ejemplo reproducible de fine-tuning eficiente de un VLA pequeño, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Octo-Small 1.5 (VLA) |
| Parametros totales | 147.456 parametros entrenables (adaptador LoRA); pesos base no incluidos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a las condiciones de Octo, datos y dependencias) |
| Formato de pesos | Orbax checkpoint y `lora_adapter.npz` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Octo-Small 1.5, un transformer de política visomotora que consume observaciones de imagen y produce acciones discretizadas para control robótico. El fine-tuning emplea LoRA con rango 8, alpha 16 y módulos objetivo limitados a las proyecciones query y value, lo que reduce los parámetros entrenables a 147.456. El checkpoint base de partida es el paso 300000 de Octo-Small 1.5.

El entrenamiento se ejecutó durante 5.000 pasos con semilla 42 y selección de checkpoint en el paso fijo 5000. No se documentan en la model card el número de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO; el autor remite al repositorio de código público para configuración, versiones de entorno, listas de estados iniciales y resultados por episodio. No se describe ninguna innovación técnica adicional más allá del propio esquema LoRA.

## Capacidades

- Control robótico visomotor: genera acciones a partir de observaciones de imagen en tareas de manipulación del entorno SimplerEnv con robot WidowX.
- Fine-tuning específico de tarea: el adaptador está entrenado para tareas concretas (`widowx_spoon_on_towel`, `widowx_put_eggplant_in_basket`).
- Evaluación comparativa base/final: el repositorio incluye vídeos emparejados por episodio para comparar el modelo base y el ajustado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, thinking mode, visión general ni audio.

## Casos de uso

- Reproducción de experimentos de fine-tuning VLA: cargar el adaptador junto al checkpoint base de Octo-Small 1.5 en el paso 300000 para repetir la evaluación del proyecto con semilla 42 y 5.000 pasos.
- Investigación en eficiencia de adaptación: usar el LoRA de rango 8 sobre query/value como referencia de cuántos parámetros (147.456) bastan para modificar el comportamiento de una política visomotora.
- Docencia y proyectos de curso: servir como ejemplo completo de pipeline (checkpoint Orbax, adaptador NPZ, estadísticas, métricas y vídeos) para enseñar fine-tuning de VLAs.
- Análisis de éxito/fallo por tarea: comparar los vídeos emparejados (`t1` y `t2`) para estudiar por qué el adaptador mejora en `widowx_put_eggplant_in_basket` (episodio 8) y no en `widowx_spoon_on_towel` (episodio 0).
- Punto de partida para nuevos adaptadores: reutilizar la configuración de entrenamiento y los metadatos LoRA como base para experimentar con otras tareas de SimplerEnv.
- Integración en pipelines de evaluación robótica: cargar el checkpoint Orbax en el entorno de simulación correspondiente para medir tasas de éxito por episodio con estados iniciales fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card solo aporta resultados cualitativos por episodio:

| Tarea | Episodio | Modelo base | Modelo final |
|---|---:|---|---|
| `widowx_spoon_on_towel` | 0 | Fallo | Fallo |
| `widowx_put_eggplant_in_basket` | 8 | Fallo | Éxito |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del checkpoint base Octo-Small 1.5, que no se redistribuye aquí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga del checkpoint Orbax y del adaptador `lora_adapter.npz` con el stack de Octo; el autor remite al repositorio de código para comandos exactos y versiones de entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `packsone/vlalora` | LoRA sobre Octo-Small 1.5 | 147.456 entrenables | no disponible | no disponible | Hugging Face (adaptador) |
| Octo-Small 1.5 | VLA base | no disponible | no disponible | no disponible | Checkpoint base referenciado, no redistribuido aquí |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse junto al checkpoint base Octo-Small 1.5 (paso 300000), que no se incluye en el repositorio.
- Específico de tarea y entorno: entrenado para tareas concretas de SimplerEnv con WidowX; no se documenta generalización a otras tareas, robots o escenarios reales.
- Resultados mixtos: de los dos pares de vídeos publicados, solo uno muestra mejora (éxito frente a fallo); el otro sigue fallando tanto en base como en final.
- Licencia no declarada: el uso comercial queda sujeto a las condiciones de Octo, los datos de entrenamiento y las dependencias, sin una licencia explícita en el repositorio.
- Sin datos de sesgos, alucinación o cobertura idiomática: la model card no aporta información sobre estos aspectos.
- Reproducibilidad dependiente del código externo: configuración, versiones de entorno y resultados por episodio están en un repositorio de código público no enlazado en la información disponible.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/packsone/vlalora
- Repositorio de código acompañante: no disponible (mencionado en la model card sin URL)
- Paper o blog de Octo-Small 1.5: no disponible en la información proporcionada
- Demos adicionales: no disponibles
