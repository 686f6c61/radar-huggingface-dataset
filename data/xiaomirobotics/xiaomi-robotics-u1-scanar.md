# XiaomiRobotics/Xiaomi-Robotics-U1-ScanAR

## Resumen

Xiaomi-Robotics-U1 es un modelo generativo de 34.103.460.864 parámetros (34B) desarrollado por Xiaomi Robotics, presentado como el sucesor de Xiaomi-Robotics-U0. A diferencia de los modelos de difusión habituales en el ámbito de la generación de imágenes, U1 es un transformer puramente autorregresivo que predice tokens visuales mediante next-token prediction, sin denoising específico de tarea. Su propósito es generar y editar las observaciones multi-vista de un robot: la cámara de cabeza y las dos cámaras de muñeca.

El modelo aborda un problema concreto de la inteligencia encarnada: la escasez y falta de diversidad de demostraciones reales para entrenar políticas robóticas. U1 puede generar escenas condicionadas por el estado del efector final del robot y editar demostraciones existentes (cambiar el mantel, la iluminación o el desorden) preservando el robot y los objetos de la tarea, de modo que las etiquetas de acción originales siguen siendo válidas.

La innovación técnica central es ScanAR, un esquema de decodificación que genera en paralelo los tokens visuales de una fila y avanza fila a fila de forma autorregresiva, reduciendo la profundidad de decodificación de H×W a H+W y logrando una aceleración de 13,1× por imagen de 512×512. El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors y es compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo puro (predicción de siguiente token sobre tokens visuales), decodificación ScanAR |
| Parametros totales | 34.103.460.864 (34B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-image |
| Tamano del repositorio | 68,2 GB |
| Libreria | transformers |
| Descargas | 377 |
| Likes | 2 |

## Arquitectura y entrenamiento

U1 es un transformer autorregresivo unificado que trata la generación y la edición de imágenes como predicción de tokens visuales. No emplea un proceso de difusión con denoising específico de tarea: las imágenes objetivo se producen mediante next-token prediction sobre tokens visuales. La arquitectura incorpora dos modos de decodificación: autorregresivo estándar y ScanAR. En ScanAR, los tokens visuales de una misma fila se generan en paralelo y las filas avanzan de forma autorregresiva, lo que reduce la profundidad de decodificación de H×W a H+W y acelera la inferencia 13,1× por imagen de 512×512.

El entrenamiento combina co-entrenamiento puro autorregresivo de generación y edición encarnadas con datos generales de texto-a-imagen (T2I) y de X-a-imagen (X2I) bajo un único objetivo autorregresivo. La generación de escenas está condicionada por el estado del efector final del robot y una descripción de escena en cuatro campos (espacio de trabajo, objetos, iluminación y fondo), produciendo las vistas de cabeza y de ambas muñecas de forma coherente: los brazos siguen el estado de entrada y cada vista de muñeca concuerda con la pose del brazo en la vista de cabeza. El editor guiado por instrucciones cubre cinco tipos de edición (transferir, reemplazar, añadir, eliminar y mover) y aplica el cambio en todas las vistas que lo ven, manteniendo inalterado el contenido no editado, incluido el robot. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de escenas multi-vista condicionada por estado: a partir del estado del efector final y una descripción de escena en cuatro campos, produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una misma escena.
- Coherencia multi-vista: los brazos siguen el estado de entrada y cada vista de muñeca concuerda con la pose del brazo en la vista de cabeza.
- Edición guiada por instrucciones con cinco tipos: transferir, reemplazar, añadir, eliminar y mover.
- Preservación del contenido no editado: mantiene sin cambios el robot y el resto de la escena.
- Generación de texto e imagen condicionada por texto (pipeline image-text-to-image).
- Co-entrenamiento con datos generales de T2I y X2I, lo que amplía su aplicabilidad más allá de la robótica.
- Decodificación ScanAR para acelerar la inferencia (13,1× por imagen de 512×512).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: generación y edición multi-vista para inteligencia encarnada; no se documentan modos de visión, audio ni thinking.

## Casos de uso

- Aumento de datos para entrenamiento de políticas robóticas: U1 edita el mantel, la iluminación y el desorden de demostraciones reales manteniendo el robot y los objetos de la tarea intactos, de modo que las etiquetas de acción originales siguen siendo válidas. En las pruebas del autor, el post-entrenamiento de la política XR-1 con estas demostraciones editadas elevó la tasa de éxito OOD media en cinco tareas bimanuales del 11,1% al 82,2%.
- Simulación de escenas condicionada por estado: dado el estado del efector final y una descripción de espacio de trabajo, objetos, iluminación y fondo, el modelo genera las tres vistas de la escena para previsualizar configuraciones antes de ejecutar una tarea.
- Edición de demostraciones para robustez ante cambios de dominio: transferir texturas, reemplazar fondos o añadir y eliminar objetos permite generar variantes de una misma demostración para cubrir condiciones de iluminación y clutter no vistas en el dataset original.
- Generación de datos sintéticos para visión robótica: las vistas de cabeza y muñeca generadas de forma coherente sirven para entrenar modelos de percepción que requieran correspondencia multi-cámara.
- Previsualización y depuración de configuraciones de cámara: generar las vistas de muñeca a partir de la vista de cabeza y el estado permite comprobar la coherencia geométrica de un montaje antes de desplegarlo en hardware real.
- Generación de imágenes condicionada por texto en pipelines generales: al estar co-entrenado con datos T2I y X2I, puede emplearse en tareas de generación imagen-texto a imagen fuera del ámbito estrictamente robótico.
- Edición de escenas para documentación técnica: modificar objetos o iluminación en capturas multi-vista preservando el robot para material de divulgación o auditoría.

## Benchmarks y rendimiento

### Edición multi-vista (benchmark de 336 casos a tres vistas; juez Gemini 4 Argon, escala 1-10)

| Modelo | Acceso | IF | OP | MVC | Media |
|---|---|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | abierto | 6,75 | 6,38 | 6,54 | 6,56 |
| Nano Banana 2.1 | cerrado | 6,68 | 6,74 | 6,15 | 6,52 |
| GPT-Image-2.5-Sunburst | cerrado | 6,61 | 6,49 | 5,95 | 6,35 |
| Qwen-Image-3.0-Pro | cerrado | 6,26 | 5,90 | 5,60 | 5,92 |
| Seedream 5.0 Pro | cerrado | 6,39 | 5,79 | 5,52 | 5,90 |
| MiniMax-H3-Image | abierto | 6,44 | 6,15 | 5,77 | 6,12 |
| FLUX 3 Image Klein | abierto | 5,93 | 5,66 | 5,11 | 5,57 |
| Qwen-Image-2.1 | abierto | 5,39 | 5,98 | 5,00 | 5,46 |
| FIBO 2.0 Dev | abierto | 5,84 | 5,41 | 4,89 | 5,38 |
| HunyuanImage-3.0-Instruct | abierto | 5,70 | 5,28 | 4,83 | 5,27 |

IF: instruction following; OP: original preservation; MVC: multi-view consistency; Media: media de las tres.

### Puntuación media por tipo de edición

| Modelo | Transfer | Replace FG | Replace BG | Add | Remove | Move |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | 6,61 | 6,45 | 6,49 | 6,45 | 6,68 | 6,65 |
| Nano Banana 2.1 | 6,81 | 6,56 | 6,67 | 6,45 | 6,68 | 5,96 |
| GPT-Image-2.5-Sunburst | 6,78 | 6,31 | 6,50 | 5,91 | 6,61 | 6,00 |
| Qwen-Image-3.0-Pro | 6,35 | 6,32 | 5,98 | 5,71 | 6,08 | 5,07 |
| Seedream 5.0 Pro | 6,42 | 6,03 | 6,00 | 5,44 | 6,29 | 5,21 |
| MiniMax-H3-Image | 6,60 | 6,44 | 6,26 | 5,87 | 6,15 | 5,40 |
| FLUX 3 Image Klein | 6,62 | 5,12 | 5,85 | 5,13 | 6,08 | 4,60 |
| Qwen-Image-2.1 | 6,35 | 5,29 | 5,87 | 5,29 | 5,44 | 4,52 |
| FIBO 2.0 Dev | 5,98 | 5,34 | 5,67 | 5,12 | 5,67 | 4,52 |
| HunyuanImage-3.0-Instruct | 5,91 | 4,77 | 5,56 | 5,12 | 5,72 | 4,54 |

Casos por tipo: transfer 84 (incluida iluminación), replace foreground 42, replace background 84 (incluidas superficies del espacio de trabajo), add 42, remove 42, move 42 (incluidas rotaciones).

### Generalización en robot real con demostraciones editadas

| Tarea | ID, XR-1 | ID, XR-1 + U1 | OOD, XR-1 | OOD, XR-1 + U1 |
|---|:-:|:-:|:-:|:-:|
| Store Condiments | 100% | 100% | 0,0% | 88,9% |
| Pack Fruit | 66,7% | 100% | 0,0% | 88,9% |
| Pack Phone | 33,3% | 66,7% | 11,1% | 77,8% |
| Charge Earbuds | 33,3% | 66,7% | 22,2% | 66,7% |
| Shelve Book | 100% | 100% | 22,2% | no disponible (dato truncado en la información) |

La tasa de éxito OOD media en cinco tareas bimanuales pasa del 11,1% al 82,2% al post-entrenar XR-1 con demostraciones editadas por U1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa de orden de magnitud, un modelo de 34B en precisión de 16 bits requiere del orden de 68 GB solo para pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits, del orden de 34 GB, y en 4 bits, del orden de 17-20 GB. Estas cifras son estimaciones genéricas y no proceden de la model card.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo no cabe en GPUs de consumo de gama alta individuales en FP16; requeriría GPUs de datacenter (A100 de 80 GB, H100) o configuraciones multi-GPU.
- ¿Cabe en consumer GPU? No en FP16 con una sola GPU de consumo. Posible en cuantizaciones de 4-8 bits en GPUs con 24 GB o más (por ejemplo, RTX 4090), sujeto a verificación empírica no documentada por el autor.
- Opciones de despliegue: la model card menciona código de inferencia, entrenamiento y serving, y compatibilidad con text-generation-inference (tag de Hugging Face). No se detalla soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: el autor reporta una aceleración de 13,1× por imagen de 512×512 con decodificación ScanAR frente a la decodificación autorregresiva estándar. No se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Rendimiento en edición multi-vista (media) |
|---|---|---|---|---|---|
| Xiaomi-Robotics-U1 | 34B | no disponible | Apache-2.0 | abierto | 6,56 |
| Nano Banana 2.1 | no disponible | no disponible | no disponible | cerrado | 6,52 |
| MiniMax-H3-Image | no disponible | no disponible | no disponible | abierto | 6,12 |
| FLUX 3 Image Klein | no disponible | no disponible | no disponible | abierto | 5,57 |

U1 es el único de los comparados con arquitectura autorregresiva pura y decodificación ScanAR documentada, y el que obtiene la mayor consistencia multi-vista (6,54) y el mayor instruction following (6,75) del conjunto evaluado. Nano Banana 2.1 supera a U1 en preservación del original (6,74 frente a 6,38). Los datos de parámetros, contexto y licencia de los modelos competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de los benchmarks proceden de un único juez (Gemini 4 Argon) sobre 336 casos; el propio autor advierte que las diferencias pequeñas deben interpretarse con cautela.
- El modelo está especializado en observaciones multi-vista de robot; su rendimiento fuera de ese dominio (generación general T2I/X2I) no se cuantifica en la información disponible.
- No se documentan sesgos conocidos, riesgos de alucinación visual ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- El tamaño de 34B y los 68,2 GB de pesos implican requisitos de hardware elevados para inferencia en producción.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento, no detalladas en la model card.
- No se especifican los datos de entrenamiento (número de tokens, composición, posible RLHF/DPO), lo que dificulta auditar el modelo.
- El dato de la tarea Shelve Book en OOD con XR-1 + U1 aparece truncado en la información disponible.
- La fecha de creación del repositorio (2026-12-01) y los identificadores de modelos comparados en los benchmarks deben contrastarse con las fuentes originales antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1-ScanAR
- Colección en Hugging Face: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u1
- Repositorio GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1
- Paper (arXiv 2612.01730): https://arxiv.org/pdf/2612.01730
- Página del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u1.html
- ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U1
- Licencia en GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1/blob/main/LICENSE
- Predecesor Xiaomi-Robotics-U0: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Política XR-1: https://github.com/XiaomiRobotics/Xiaomi-Robotics-1
