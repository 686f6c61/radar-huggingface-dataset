# XiaomiRobotics/Xiaomi-Robotics-U1

## Resumen

Xiaomi-Robotics-U1 es un modelo generativo de 34.100 millones de parámetros desarrollado por Xiaomi Robotics, sucesor de Xiaomi-Robotics-U0. Se trata de un transformer autorregresivo puro orientado a la generación y edición controlable de observaciones multi-vista en robótica encarnada: a partir del estado del efector final de un robot y una descripción de escena en cuatro campos (espacio de trabajo, objetos, iluminación y fondo), produce las vistas de cámara de cabeza y de ambas muñecas de forma coherente.

El modelo unifica en un único objetivo autorregresivo la generación de escenas condicionada por estado, la edición guiada por instrucciones (transferir, reemplazar, añadir, eliminar y mover) y el co-entrenamiento con datos generales de texto-a-imagen y de imagen-a-imagen. Incorpora ScanAR, una técnica de decodificación que genera en paralelo los tokens visuales de cada fila y avanza fila a fila de forma autorregresiva, reduciendo la profundidad de decodificación de H×W a H+W y acelerando 13,1 veces la generación de una imagen de 512×512.

Su relevancia actual radica en su aplicación directa al entrenamiento de políticas robóticas: la edición de demostraciones reales (manteniendo intactos robot y objetos de la tarea) permite conservar las etiquetas de acción originales, y el post-entrenamiento de la política XR-1 con estas demos eleva la tasa de éxito fuera de distribución del 11,1% al 82,2% en cinco tareas bimanuales. Los pesos se publican bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo puro (basado en Qwen3) con decodificación ScanAR |
| Parámetros totales | 34.103.460.864 (34,1 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Xiaomi-Robotics-U1 es un transformer autorregresivo puro de 34,1 B de parámetros que genera imágenes mediante predicción del siguiente token sobre tokens visuales, sin difusión ni denoising específico de tarea. La generación de escenas encarnadas y la edición multi-vista se co-entrenan con datos generales de texto-a-imagen (T2I) y de imagen-a-imagen (X2I) bajo un único objetivo autorregresivo, lo que unifica ambas capacidades en un solo modelo.

La innovación técnica central es ScanAR: los tokens visuales de una misma fila se generan en paralelo y las filas avanzan de forma autorregresiva, de modo que la profundidad de decodificación baja de H×W a H+W. Según la model card, esto supone una aceleración de 13,1 veces por imagen de 512×512. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de escenas multi-vista condicionada por estado del robot: produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una misma escena, con los brazos siguiendo el estado de entrada y cada vista de muñeca coherente con la pose del brazo en la vista de cabeza.
- Edición multi-vista guiada por instrucciones con cinco tipos de operación: transferencia, reemplazo (primer plano y fondo), adición, eliminación y movimiento (incluidas rotaciones).
- Preservación de contenido no editado, incluido el propio robot, en todas las vistas que ven el cambio.
- Generación general de texto-a-imagen (T2I) e imagen-a-imagen (X2I) por co-entrenamiento.
- Coherencia multi-vista (MVC) entre las tres cámaras.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Aumento de datos para entrenamiento de políticas robóticas: editar el mantel, la iluminación y el desorden de demostraciones reales manteniendo robot y objetos de la tarea intactos, de modo que las etiquetas de acción originales siguen siendo válidas y se amplía la distribución de entrenamiento.
- Mejora de generalización fuera de distribución: post-entrenar una política como XR-1 con demostraciones editadas por U1, lo que en la model card eleva la tasa de éxito OOD del 11,1% al 82,2% en cinco tareas bimanuales.
- Simulación de variaciones de escena para evaluación de robustez: generar vistas de cabeza y muñecas bajo cambios de iluminación, fondo o disposición de objetos para probar políticas antes de desplegarlas en el robot real.
- Generación de observaciones sintéticas para planificación: dado un estado del efector final y una descripción de escena, obtener las tres vistas esperadas para validar la coherencia entre cámaras antes de ejecutar una trayectoria.
- Edición de demostraciones para cubrir nuevas condiciones de entorno: sustituir fondos o añadir objetos con una instrucción, aplicando el cambio en todas las vistas que lo ven.
- Previsualización de escenas de manipulación: construir una descripción de cuatro campos (espacio de trabajo, objetos, iluminación, fondo) y generar las vistas multi-cámara para documentación o revisión de montajes.

## Benchmarks y rendimiento

Evaluación de edición multi-vista sobre un benchmark de 336 casos con tres vistas, puntuado por Gemini 4 Argon en escala 1–10 (IF: seguimiento de instrucciones; OP: preservación del original; MVC: consistencia multi-vista; Avg.: media de las tres):

| Modelo | Acceso | IF | OP | MVC | Avg. |
|---|---|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | abierto | 6,75 | 6,38 | 6,54 | 6,56 |
| Nano Banana 2.1 | cerrado | 6,68 | 6,74 | 6,15 | 6,52 |
| GPT-Image-2.5-Sunburst | cerrado | 6,61 | 6,49 | 5,95 | 6,35 |
| MiniMax-H3-Image | abierto | 6,44 | 6,15 | 5,77 | 6,12 |
| Qwen-Image-3.0-Pro | cerrado | 6,26 | 5,90 | 5,60 | 5,92 |
| Seedream 5.0 Pro | cerrado | 6,39 | 5,79 | 5,52 | 5,90 |
| FLUX 3 Image Klein | abierto | 5,93 | 5,66 | 5,11 | 5,57 |
| Qwen-Image-2.1 | abierto | 5,39 | 5,98 | 5,00 | 5,46 |
| FIBO 2.0 Dev | abierto | 5,84 | 5,41 | 4,89 | 5,38 |
| HunyuanImage-3.0-Instruct | abierto | 5,70 | 5,28 | 4,83 | 5,27 |

Puntuación media por tipo de edición (selección):

| Modelo | Transfer | Replace FG | Replace BG | Add | Remove | Move |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | 6,61 | 6,45 | 6,49 | 6,45 | 6,68 | 6,65 |
| Nano Banana 2.1 | 6,81 | 6,56 | 6,67 | 6,45 | 6,68 | 5,96 |
| GPT-Image-2.5-Sunburst | 6,78 | 6,31 | 6,50 | 5,91 | 6,61 | 6,00 |
| Qwen-Image-3.0-Pro | 6,35 | 6,32 | 5,98 | 5,71 | 6,08 | 5,07 |

Casos por tipo: transferencia 84 (incluye iluminación), reemplazo de primer plano 42, reemplazo de fondo 84 (incluye superficies del espacio de trabajo), añadir 42, eliminar 42, mover 42 (incluye rotaciones). Todas las puntuaciones provienen de un único juez, por lo que las diferencias pequeñas deben interpretarse con cautela.

Generalización en robot real con demostraciones editadas (tasa de éxito ID/OOD de la política XR-1, con y sin datos de U1):

| Tarea | ID, XR-1 | ID, XR-1 + U1 | OOD, XR-1 | OOD, XR-1 + U1 |
|---|:-:|:-:|:-:|:-:|
| Store Condiments | 100% | 100% | 0,0% | 88,9% |
| Pack Fruit | 66,7% | 100% | 0,0% | 88,9% |
| Pack Phone | 33,3% | 66,7% | 11,1% | 77,8% |
| Charge Earbuds | 33,3% | 66,7% | 22,2% | 66,7% |
| Shelve Book | 100% | 100% | 22,2% | no disponible (dato truncado en la información) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 34,1 B en safetensors ocupa aproximadamente 68 GB en precisión de 16 bits, lo que exige al menos ese espacio más overhead; en cuantizaciones de 8 o 4 bits el requisito se reduciría, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamaño, el despliegue en FP16 requiere GPUs de centro de datos con 80 GB o más (A100 80 GB, H100), o reparto multi-GPU.
- ¿Cabe en GPU de consumo? No disponible. Con 34,1 B de parámetros, no cabe en FP16 en GPUs de consumo de 24 GB; requeriría cuantización agresiva, no documentada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag de TGI en el repo) y endpoints compatibles; el repo incluye código de inferencia, entrenamiento y serving en GitHub. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: la model card indica una aceleración de 13,1 veces por imagen de 512×512 gracias a ScanAR frente a la decodificación autorregresiva estándar, pero no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Edición multi-vista (Avg.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-Robotics-U1 | 34,1 B | no disponible | 6,56 | Apache 2.0 | pesos abiertos |
| Nano Banana 2.1 | no disponible | no disponible | 6,52 | propietaria | cerrado |
| GPT-Image-2.5-Sunburst | no disponible | no disponible | 6,35 | propietaria | cerrado |
| MiniMax-H3-Image | no disponible | no disponible | 6,12 | no disponible | abierto |
| FLUX 3 Image Klein | no disponible | no disponible | 5,57 | no disponible | abierto |

Las alternativas cerradas no publican tamaño ni contexto en la información disponible. La comparación se limita a la tarea de edición multi-vista evaluada en el benchmark del autor.

## Limitaciones y advertencias

- Los benchmarks proceden de un único juez (Gemini 4 Argon) sobre 336 casos; las diferencias pequeñas frente a competidores no son estadísticamente concluyentes.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni filtros de seguridad; el riesgo de sesgo y de contenido inapropiado no puede evaluarse con la información disponible.
- Riesgo de alucinación visual: al ser un modelo autorregresivo puro sobre tokens visuales, puede generar contenido incoherente con el estado del robot o con la instrucción de edición; no se publican métricas de fidelidad física más allá del benchmark citado.
- La coherencia multi-vista está evaluada solo en el benchmark propio del autor; su robustez fuera de las condiciones de entrenamiento (iluminación, oclusiones, configuraciones de cámara distintas) no está documentada.
- Idiomas soportados no disponibles; la model card está en inglés y no se especifica cobertura multilingüe de las instrucciones de edición.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre los pesos derivados.
- Para producción robótica, la validez de las etiquetas de acción tras la edición depende de que robot y objetos permanezcan inalterados; ediciones que los modifiquen invalidan las demostraciones.
- Longitud de contexto no disponible, lo que impide planificar el despliegue en escenarios con muchas vistas o instrucciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1
- Colección en Hugging Face: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u1
- GitHub (código, inferencia, entrenamiento y serving): https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1
- Licencia: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1/blob/main/LICENSE
- Paper (arXiv 2612.01730): https://arxiv.org/pdf/2612.01730
- Página del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u1.html
- ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U1
- Modelo predecesor Xiaomi-Robotics-U0: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Política XR-1: https://github.com/XiaomiRobotics/Xiaomi-Robotics-1
