# yrpark/pi05-vision-insert_USB-dagger_touchmoe-ft5k

## Resumen

pi05_vision_insert_USB_dagger_touchmoe (ft5k) es un modelo de política robótica (vision-language-action) desarrollado por el usuario yrpark, construido sobre el modelo pi0.5 de Physical Intelligence y la librería openpi. Resuelve una tarea muy concreta: la inserción de un conector USB, combinando visión de cámara superior y de pinza con señal táctil procedente de un sensor AnyTouch2. Su particularidad es que la modalidad táctil solo llega a la acción a través de un experto de una mezcla de expertos (MoE), mientras que el backbone visual nunca ve el tacto.

El modelo parte del checkpoint DAgger vision-only `yrpark/pi05-vision-insert_USB-dagger-r1` (paso 4999) y se entrena durante 5000 pasos adicionales con datos DAgger, learning rate coseno de 2,5e-5 a 2,5e-6, warmup de 200 pasos, batch 64 y semilla 42. El tokenizador táctil y el enrutador MoE se inicializan desde cero.

Es relevante como pieza de investigación en manipulación fina con realimentación táctil: el peso del enrutador asignado al experto táctil mide directamente cuánto usa la política la información de contacto. El repositorio ocupa 9,7 GB y no registra descargas ni likes en el momento de la consulta. La evaluación en simulador está pendiente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con mezcla de expertos (MoE) v2 sobre tokens de accion; backbone vision-only |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con enrutamiento denso top_k=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (checkpoint openpi con params, norm stats y train_state) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi, un modelo vision-language-action que genera acciones a partir de observaciones visuales. Sobre esta base se añade una MoE v2 (documentada en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`, commits 1914d09 y 8f209b7) con tres expertos: cámara superior, cámara de pinza y tacto. El backbone es estrictamente visual (`tactile_prefix=False`), de modo que el modelo base nunca recibe tokens táctiles; estos entran únicamente a través del experto táctil, que se mezcla con los otros dos mediante enrutamiento denso top_k=3.

El enrutamiento usa utilidad 0.01, término solo de 0.1 y balance 0 (commit 8f209b7), sin sense dropout. El entrenamiento parte del paso 4999 del modelo DAgger vision-only, con 5000 pasos, learning rate coseno de 2,5e-5 a 2,5e-6, warmup de 200, batch 64 y semilla 42. El tokenizador táctil y la MoE se entrenan desde cero. El checkpoint incluye el directorio `4999/` con parámetros, estadísticas de normalización y estado del entrenador, además de `train_log.txt` y un directorio `contribution/` con el resultado de `scripts/sense_contribution.py` sobre fotogramas de entrenamiento.

## Capacidades

- Generación de acciones robóticas para una tarea de inserción de conector USB a partir de observaciones de cámara superior y de pinza.
- Fusión de información táctil (AnyTouch2) con visión mediante un experto dedicado en la MoE.
- Enrutamiento denso top_k=3 que permite cuantificar el uso del tacto a través del peso del enrutador.
- Entrenamiento con datos DAgger para corregir desviaciones respecto a la política base.
- Capacidad de reanudar el entrenamiento gracias al estado del optimizador incluido en el checkpoint.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni generación de texto general.

## Casos de uso

- Inserción de precisión en línea de montaje: la política usa la cámara de pinza para alinear el conector y el experto táctil para detectar el contacto y corregir la trayectoria final, tarea donde la visión sola suele fallar por oclusión.
- Investigación en fusión multimodal visión-tacto: el diseño permite analizar el peso del enrutador del experto táctil como métrica directa de la dependencia del contacto durante la ejecución.
- Aprendizaje por imitación con correcciones humanas: los datos DAgger permiten refinar la política sobre estados de error, útil para estudiar la robustez ante desviaciones en tareas de ensamblaje.
- Evaluación de arquitecturas MoE en robótica: sirve como banco de pruebas para comparar enrutamiento denso frente a otras estrategias de mezcla de sensores.
- Reentrenamiento y ajuste fino: al incluir el estado del optimizador, es posible continuar el entrenamiento con nuevos datos de inserción USB o adaptarlo a conectores similares.
- Estudio de la contribución de cada modalidad: el directorio `contribution/` permite analizar qué parte de la acción depende de cada cámara y del tacto en los fotogramas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9,7 GB, pero el tamaño exacto de los pesos en inferencia no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo está empaquetado para openpi (params, norm stats y train_state); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_insert_USB_dagger_touchmoe (ft5k) | no disponible | no disponible | Inserción USB con visión y tacto | other | Hugging Face (0 descargas) |
| pi05-vision-insert_USB-dagger-r1 (yrpark) | no disponible | no disponible | Inserción USB solo visión | other | Hugging Face |
| pi0.5 (base, Physical Intelligence) | no disponible | no disponible | Política VLA general | no disponible | openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en una única tarea (inserción de conector USB); no es un modelo de propósito general.
- La evaluación en simulador está pendiente, por lo que no hay evidencia publicada de éxito en la tarea.
- El backbone nunca recibe información táctil directamente; cualquier fallo del experto táctil o del enrutador deja la política sin realimentación de contacto.
- El tokenizador táctil y la MoE se entrenaron desde cero, lo que puede implicar menor madurez que el backbone visual.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso comercial.
- No se documentan sesgos, idiomas ni riesgos de alucinación en el sentido de modelos de lenguaje, al tratarse de una política de acción.
- El checkpoint incluye estado del optimizador, lo que incrementa el tamaño del repositorio y no es necesario para inferencia pura.
- Sin descargas ni likes registrados: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger_touchmoe-ft5k
- Modelo base DAgger vision-only: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger-r1
- Repositorio con la documentación de la MoE: https://github.com/YuriPark0123/tactile_base (commits 1914d09 y 8f209b7, archivo `docs/moe.md`)
- openpi (librería de Physical Intelligence): no disponible en la información proporcionada.
