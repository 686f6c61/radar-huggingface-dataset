# weepiess2383/NEO-VLA

## Resumen

NEO-VLA es una familia de checkpoints de investigación para políticas visión-lenguaje-acción (VLA), publicada por el laboratorio EvolvingLMMs-Lab y descrita en el artículo "From Pixels to Actions – Towards Native Vision-Language-Action Policies" (arXiv:2611.06918). El modelo parte de un backbone visión-lenguaje (derivado de NEO-2B, no publicado) al que se añade un "action expert" que genera acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural, siguiendo el paradigma de políticas nativas que unifican percepción, razonamiento y control en un solo transformer.

El repositorio (87,5 GB) contiene seis directorios de checkpoints que cubren el ciclo completo de entrenamiento: preentrenamiento de acciones con backbone congelado (`stage1`, 113.400 pasos), entrenamiento conjunto visión-lenguaje-acción (`stage2`, 75.000 pasos), el backbone aislado (`stage2_backbone`), un checkpoint de entrenamiento conjunto interno (`stage_mid_train`) y dos políticas afinadas para benchmarks de simulación: LIBERO (`stage_libero`) y RoboTwin 2.0 (`stage_rtw`). Es relevante porque libera tanto pesos como estado nativo de entrenamiento (optimizador, scheduler, EMA) y registros de normalización por embodiment, lo que facilita la reproducción y la adaptación a nuevos robots.

La licencia del código es Apache-2.0, pero los pesos del backbone y los datasets de origen conservan sus términos upstream. Los checkpoints nativos no son exportaciones `AutoModel` de Transformers y requieren el código de VLAKit para su uso; solo `stage2_backbone` se distribuye en safetensors con tokenizer y modeling code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone visión-lenguaje transformer con action expert acoplado |
| Parametros totales | no disponible (el backbone deriva de NEO-2B, no publicado) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en `state.pt`; solo `stage2_backbone` en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código); pesos del backbone y datasets conservan términos upstream |
| Formato de pesos | `state.pt` nativo (stage1, stage2, stage_mid_train, stage_libero, stage_rtw); `model.safetensors` (stage2_backbone) |

## Arquitectura y entrenamiento

NEO-VLA es una política VLA nativa construida sobre un backbone visión-lenguaje transformer. El entrenamiento se organiza en dos etapas principales: una primera de preentrenamiento de acciones con el backbone congelado (113.400 pasos), en la que se aprende la representación de acciones y la normalización por embodiment; y una segunda de entrenamiento conjunto visión-lenguaje-acción (75.000 pasos) que inicializa desde el paso 113.400 de la etapa 1 y ajusta finamente todo el backbone. Durante esta segunda etapa el backbone se entrena por completo, de modo que prácticamente todos los tensores difieren del NEO-2B original; se usan pesos EMA cuando están disponibles.

Cada checkpoint incluye `meta.json` y su propio `embodiments.json` con registros de normalización, y la representación de acciones y las máscaras dependen de esos registros, por lo que deben usarse los del checkpoint correspondiente. El run original de entrenamiento conjunto empleó datos de co-entrenamiento de comprensión multimodal; el código liberado ofrece COCO ShareGPT como configuración de ejemplo, que por sí sola no reproduce esa mezcla original. Los checkpoints `stage_libero` y `stage_rtw` son políticas afinadas para los benchmarks de simulación LIBERO y RoboTwin 2.0, liberadas para inferencia.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural (política VLA).
- Comprensión multimodal: el backbone `stage2_backbone` obtiene 66,80 en RealWorldQA, 82,87 en AI2D (test), 80,76 en ChartQA (test), 76,59 en TextVQA (val), 82,65 en MMBench-EN (dev) y 74,48 en MMBench-EN (dev, circular).
- Control robótico en simulación: políticas afinadas para LIBERO y RoboTwin 2.0.
- Adaptación a nuevos embodiments mediante registros de normalización por tarea.
- Reutilización del backbone como modelo visión-lenguaje independiente (solo `stage2_backbone`, sin action expert).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.

## Casos de uso

- Investigación en aprendizaje robótico: usar `stage2` como inicialización para adaptar la política a un nuevo robot, ajustando con los registros de normalización del embodiment correspondiente.
- Manipulación en simulación con LIBERO: desplegar `stage_libero` para evaluar políticas de manipulación de largo horizonte en el benchmark, ya que está afinado específicamente para él.
- Manipulación bimanual en RoboTwin 2.0: usar `stage_rtw` para reproducir resultados del benchmark y como punto de partida para tareas bimanuales.
- Preentrenamiento de acciones: inicializar desde `stage1` cuando se quiera entrenar el action expert con backbone congelado antes del ajuste conjunto.
- Evaluación de comprensión multimodal: emplear `stage2_backbone` como modelo visión-lenguaje para tareas de VQA, gráficos y diagramas, con las puntuaciones publicadas como referencia.
- Estudio de recetas de entrenamiento conjunto: reutilizar el estado nativo (optimizador, scheduler, EMA) de `stage1` y `stage2` para reproducir o extender el pipeline de entrenamiento.
- Generación de datos de acción para investigación: usar los checkpoints como profesores para etiquetar trayectorias en entornos simulados antes de transferir a hardware real.

## Benchmarks y rendimiento

Resultados publicados para `stage2_backbone` (comprensión multimodal):

| Benchmark | Puntuación |
|---|---:|
| RealWorldQA | 66,80 |
| AI2D (test) | 82,87 |
| ChartQA (test) | 80,76 |
| TextVQA (val) | 76,59 |
| MMBench-EN (dev) | 82,65 |
| MMBench-EN (dev, circular) | 74,48 |

No se han publicado en la información disponible resultados de benchmarks de política (tasas de éxito en LIBERO o RoboTwin 2.0) ni comparativas con otros modelos VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 87,5 GB, pero ese tamaño incluye estado de entrenamiento (optimizador, scheduler, EMA) y varios checkpoints; el peso de un solo checkpoint de inferencia no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone (derivado de un modelo de 2B) se requeriría al menos una GPU con memoria suficiente para el checkpoint completo, pero no se confirma.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: los checkpoints nativos requieren el código de VLAKit (no son exportaciones `AutoModel`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Solo `stage2_backbone` es compatible con el ecosistema Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas VLA (por ejemplo, OpenVLA, π0 o RT-2) ni datos de rendimiento de política que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los checkpoints están pensados para investigación en aprendizaje robótico y requieren adaptación y evaluación específicas por tarea antes de usarse en un robot físico.
- Los checkpoints `stage*/` (excepto `stage2_backbone`) son nativos de NEO-VLA, no exportaciones `AutoModel` de Transformers; requieren el código de VLAKit.
- La representación de acciones y las máscaras dependen de los `embodiments.json` de cada checkpoint; usar registros de otro checkpoint puede invalidar el comportamiento.
- `stage2_backbone` no es el NEO-2B original (NEOpp-2B-SFT, no publicado) y no es un sustituto de propósito general; fue ajustado finamente durante el entrenamiento conjunto.
- El run original usó datos de co-entrenamiento multimodal que el código liberado no reproduce por defecto (solo COCO ShareGPT como ejemplo).
- La licencia Apache-2.0 cubre el código, no relicencia los pesos del backbone ni los datasets de origen, que conservan sus términos upstream.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Solo 4 likes y 0 descargas en el momento de la consulta: ecosistema de usuarios muy reducido y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/weepiess2383/NEO-VLA
- Paper: https://huggingface.co/papers/2611.06918
- Project page: https://weichenfan.github.io/NEO-VLA-Page/
- Código (VLAKit): https://github.com/EvolvingLMMs-Lab/NEO/tree/main/VLAKit
- Guía de entrenamiento: https://github.com/EvolvingLMMs-Lab/NEO/blob/main/VLAKit/docs/training.md
- Dataset: https://huggingface.co/datasets/weepiess2383/NEO-VLA-Action-Pretrain
