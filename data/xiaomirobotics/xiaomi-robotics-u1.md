# XiaomiRobotics/Xiaomi-Robotics-U1

## Resumen

Xiaomi-Robotics-U1 es un modelo generativo de 34.103.460.864 parámetros (34B) desarrollado por Xiaomi Robotics, presentado como el sucesor de Xiaomi-Robotics-U0. A diferencia de los modelos de imagen convencionales basados en difusión, U1 es un transformer autorregresivo puro que genera y edita las observaciones multi-vista de un robot: la cámara de cabeza y las dos cámaras de muñeca. Las imágenes objetivo se producen mediante predicción del siguiente token sobre tokens visuales, sin denoising de difusión específico de tarea.

El modelo resuelve dos problemas dentro del ámbito de la inteligencia corporizada (embodied intelligence): la generación de escenas condicionada por el estado del robot (estado del efector final más una descripción de escena de cuatro campos: espacio de trabajo, objetos, iluminación y fondo) y la edición multi-vista guiada por instrucciones, con cinco tipos de edición (transferir, reemplazar, añadir, eliminar y mover). Su relevancia práctica radica en que las demostraciones editadas mantienen válidas las etiquetas de acción originales, lo que permite aumentar datos de entrenamiento para políticas robóticas y mejorar la generalización fuera de distribución.

La innovación técnica central es ScanAR, un esquema de decodificación en el que los tokens visuales de una fila se generan en paralelo y las filas avanzan de forma autorregresiva, reduciendo la profundidad de decodificación de H×W a H+W y logrando una aceleración de 13,1× por imagen de 512×512. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado en Hugging Face con la familia qwen3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo puro (etiquetado qwen3), decodificación visual ScanAR |
| Parámetros totales | 34.103.460.864 (34B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

U1 es un transformer autorregresivo puro que unifica generación y edición corporales con datos generales de texto-a-imagen (T2I) y X2I bajo un único objetivo autorregresivo. La generación de imágenes se realiza por predicción del siguiente token sobre tokens visuales, sin un módulo de difusión específico. La decodificación emplea ScanAR: los tokens visuales de una misma fila se generan en paralelo y las filas avanzan de forma autorregresiva, lo que reduce la profundidad de decodificación de H×W a H+W y acelera 13,1× la generación de una imagen de 512×512.

El modelo está condicionado por el estado del efector final del robot y por una descripción de escena de cuatro campos (espacio de trabajo, objetos, iluminación y fondo), y produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una misma escena, con coherencia entre la pose de los brazos en la vista de cabeza y cada vista de muñeca. El informe técnico, los pesos y el código de inferencia, entrenamiento y servicio se publicaron el 2 de diciembre de 2026. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de escenas multi-vista condicionada por el estado del robot: produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una escena a partir del estado del efector final y una descripción de cuatro campos.
- Coherencia multi-vista: las poses de los brazos en la vista de cabeza se corresponden con las vistas de muñeca.
- Edición multi-vista guiada por instrucciones con cinco tipos: transferir, reemplazar (primer plano y fondo), añadir, eliminar y mover (incluidas rotaciones).
- Preservación de contenido no editado, incluido el propio robot, en las vistas afectadas.
- Co-entrenamiento unificado con datos generales T2I y X2I, lo que aporta capacidades de generación de imagen general además de las específicas de robótica.
- Decodificación acelerada mediante ScanAR (13,1× por imagen de 512×512).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Aumento de datos para políticas robóticas: U1 edita el mantel, la iluminación y el desorden de demostraciones reales manteniendo intactos el robot y los objetos de la tarea, de modo que las etiquetas de acción originales siguen siendo válidas. El post-entrenamiento de la política XR-1 con estas demostraciones elevó la tasa de éxito OOD media en cinco tareas bimanuales del 11,1% al 82,2%.
- Generación de escenas sintéticas para simulación: a partir del estado del efector final y una descripción de escena se obtienen las tres vistas coherentes, útiles para poblar entornos de entrenamiento sin captura física.
- Edición de fondo y espacio de trabajo: reemplazar fondos o superficies del espacio de trabajo en demostraciones existentes para diversificar la distribución visual sin alterar la tarea.
- Variación de iluminación: el tipo de edición "transferir" incluye iluminación, lo que permite generar demostraciones bajo condiciones de luz distintas para robustecer políticas frente a cambios de iluminación.
- Añadir o eliminar objetos de clutter: aumentar la variabilidad del entorno añadiendo o quitando objetos no relacionados con la tarea, preservando el robot y los objetos de la tarea.
- Reubicación y rotación de objetos: el tipo "mover" (incluidas rotaciones) permite generar demostraciones con objetos en posiciones y orientaciones alternativas para mejorar la generalización espacial.
- Evaluación de consistencia multi-vista: el modelo puede emplearse como generador de referencia para comprobar la coherencia geométrica entre vistas de cabeza y muñecas en pipelines de robótica.

## Benchmarks y rendimiento

Edición multi-vista sobre un benchmark de 336 casos con tres vistas (juez único Gemini 4 Argon, escala 1–10; IF: seguimiento de instrucciones, OP: preservación del original, MVC: consistencia multi-vista):

| Modelo | Acceso | IF | OP | MVC | Media |
|---|---|---|---|---|---|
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

Media por tipo de edición:

| Modelo | Transfer | Replace FG | Replace BG | Add | Remove | Move |
|---|---|---|---|---|---|---|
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

Generalización en robot real con demostraciones editadas (post-entrenamiento de XR-1, cinco tareas bimanuales):

| Tarea | ID, XR-1 | ID, XR-1 + U1 | OOD, XR-1 | OOD, XR-1 + U1 |
|---|---|---|---|---|
| Store Condiments | 100% | 100% | 0,0% | 88,9% |
| Pack Fruit | 66,7% | 100% | 0,0% | 88,9% |
| Pack Phone | 33,3% | 66,7% | 11,1% | 77,8% |
| Charge Earbuds | 33,3% | 66,7% | 22,2% | 66,7% |
| Shelve Book | 100% | 100% | 22,2% | 88,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 34B en safetensors ocupa aproximadamente 68 GB en precisión de 16 bits (tamaño del repo: 68,2 GB); la cuantización a 8 bits requeriría del orden de 34 GB y a 4 bits del orden de 17 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, el modelo en 16 bits no cabe en GPUs de consumo y requiere GPUs de centro de datos (A100, H100 o equivalentes) o multi-GPU.
- ¿Cabe en GPU de consumo? No en precisión completa; podría ser viable en GPUs de consumo de gama alta solo con cuantización agresiva, si el código de inferencia lo permite (no confirmado).
- Opciones de despliegue: transformers (librería indicada), text-generation-inference y endpoints compatibles (según los tags del repositorio). No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible, salvo la aceleración relativa de ScanAR (13,1× por imagen de 512×512 frente a la decodificación autorregresiva estándar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Rendimiento (media edición multi-vista) |
|---|---|---|---|---|---|
| Xiaomi-Robotics-U1 | 34B | no disponible | Apache 2.0 | abierto | 6,56 |
| Nano Banana 2.1 | no disponible | no disponible | no disponible | cerrado | 6,52 |
| GPT-Image-2.5-Sunburst | no disponible | no disponible | no disponible | cerrado | 6,35 |
| MiniMax-H3-Image | no disponible | no disponible | no disponible | abierto | 6,12 |

U1 lidera la media global y las métricas de seguimiento de instrucciones y consistencia multi-vista, mientras que Nano Banana 2.1 obtiene la mejor preservación del original. Los modelos comparables son generadores/editor de imagen de propósito general, no específicos de robótica; no se dispone de datos de parámetros ni contexto de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones del benchmark proceden de un único juez (Gemini 4 Argon), por lo que las diferencias pequeñas entre modelos deben interpretarse con cautela, según advierte el propio autor.
- U1 no lidera la preservación del original (OP 6,38 frente a 6,74 de Nano Banana 2.1), lo que puede afectar a ediciones donde el contenido no editado deba conservarse con máxima fidelidad.
- En el tipo de edición "transferir" U1 obtiene 6,61, por debajo de Nano Banana 2.1 (6,81) y GPT-Image-2.5-Sunburst (6,78).
- El modelo está diseñado y evaluado para escenas de robot con tres vistas (cabeza y dos muñecas); no se documenta su comportamiento fuera de ese dominio.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación visual ni límites de contexto.
- Los resultados en robot real se obtuvieron con la política XR-1 y cinco tareas bimanuales concretas; la transferencia a otras políticas o tareas no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento, no detalladas.
- El tamaño del repo (68,2 GB) y los 34B de parámetros implican requisitos de infraestructura elevados para producción.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1
- Colección en Hugging Face: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u1
- GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1
- Paper (arXiv 2612.01730): https://arxiv.org/pdf/2612.01730
- Página del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u1.html
- ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U1
- Modelo predecesor U0: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Política XR-1: https://github.com/XiaomiRobotics/Xiaomi-Robotics-1
- Licencia: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1/blob/main/LICENSE
