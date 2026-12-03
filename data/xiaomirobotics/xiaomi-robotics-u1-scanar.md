# XiaomiRobotics/Xiaomi-Robotics-U1-ScanAR

## Resumen

Xiaomi-Robotics-U1-ScanAR es un modelo de 34.103.460.864 parámetros (aproximadamente 34B) desarrollado por Xiaomi Robotics, publicado bajo licencia Apache 2.0. Se trata de un modelo puramente autorregresivo orientado a la generación y edición de observaciones multivista de un robot: cámara de cabeza y dos cámaras de muñeca. A diferencia de los enfoques basados en difusión, produce imágenes mediante predicción del siguiente token sobre tokens visuales, sin denoising específico de tarea.

El modelo es el sucesor de Xiaomi-Robotics-U0 y se presenta como una pieza de infraestructura para inteligencia encarnada: genera escenas condicionadas por el estado del efector final del robot y una descripción de escena en cuatro campos (espacio de trabajo, objetos, iluminación y fondo), y edita observaciones multivista con instrucciones en lenguaje natural. La variante ScanAR introduce una decodificación paralela por filas que reduce la profundidad de decodificación de H×W a H+W, con una aceleración declarada de 13,1× por imagen de 512×512.

Su relevancia actual radica en que unifica generación encarnada y edición con datos generales de texto-a-imagen y X-a-imagen bajo un único objetivo autorregresivo, y en que las demostraciones editadas sirven para post-entrenar políticas robóticas, mejorando la generalización fuera de distribución. El repositorio ocupa 68,2 GB y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo puro (pure autoregressive), con decodificación ScanAR por filas en paralelo |
| Parametros totales | 34.103.460.864 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Xiaomi-Robotics-U1 es un transformer autorregresivo unificado que genera tokens visuales mediante predicción del siguiente token, sin módulo de difusión. La innovación principal, ScanAR, organiza la decodificación de forma que los tokens visuales de una fila se generan en paralelo y las filas avanzan de forma autorregresiva; esto reduce la profundidad de decodificación de H×W a H+W y acelera la inferencia 13,1× por imagen de 512×512 según la model card.

El entrenamiento co-entrena generación encarnada y edición con datos generales de T2I y X2I bajo un mismo objetivo autorregresivo. La generación está condicionada por el estado del efector final y una descripción de escena en cuatro campos, y el editor cubre cinco tipos de edición (transfer, replace, add, remove, move) aplicados de forma coherente en todas las vistas que ven el cambio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de escenas multivista condicionada por estado: produce las vistas de cabeza, muñeca izquierda y muñeca derecha de una misma escena a partir del estado del efector final y una descripción de escena en cuatro campos.
- Coherencia entre vistas: las articulaciones siguen el estado de entrada y cada vista de muñeca coincide con la pose del brazo observada en la vista de cabeza.
- Edición multivista guiada por instrucciones: cubre transferencia, reemplazo, adición, eliminación y movimiento, aplicando el cambio en todas las vistas que lo ven y preservando el contenido no editado, incluido el robot.
- Generación de texto e imágenes generales: co-entrenado con datos T2I y X2I, por lo que mantiene capacidades de generación texto-a-imagen y X-a-imagen.
- Generación autorregresiva de tokens visuales sin difusión, con decodificación ScanAR acelerada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponible en la información proporcionada.

## Casos de uso

- Aumento de datos para políticas robóticas: editar el mantel, la iluminación y el desorden de demostraciones reales manteniendo intactos el robot y los objetos de la tarea, de modo que las etiquetas de acción originales siguen siendo válidas; según la model card, el post-entrenamiento de la política XR-1 con estas demostraciones eleva la tasa de éxito OOD media en cinco tareas bimanuales del 11,1% al 82,2%.
- Simulación de escenas para planificación: generar las tres vistas de una escena a partir del estado del efector final y una descripción de cuatro campos, útil para previsualizar configuraciones antes de ejecutar movimientos.
- Edición de entornos de entrenamiento: reemplazar fondos, añadir o eliminar objetos y mover elementos en todas las vistas de forma consistente para ampliar la variabilidad de los datos sin re-grabar.
- Validación de coherencia multivista: comprobar que las vistas de muñeca coinciden con la pose del brazo en la vista de cabeza, como verificación de calibración o de consistencia geométrica.
- Generación de imágenes generales texto-a-imagen: al estar co-entrenado con datos T2I, puede emplearse para producir imágenes descriptivas fuera del dominio robótico.
- Investigación en decodificación autorregresiva visual: ScanAR permite estudiar el compromiso entre paralelismo por filas y calidad, con una aceleración declarada de 13,1× por imagen de 512×512.
- Prototipado de pipelines de edición instruccional: integrar el editor de cinco tipos en herramientas de anotación o aumento de datos para robótica.

## Benchmarks y rendimiento

Resultados de edición multivista sobre un benchmark de 336 casos con tres vistas, evaluados por Gemini 4 Argon en escala 1–10 (IF: seguimiento de instrucciones; OP: preservación del original; MVC: consistencia multivista; Avg.: media de las tres):

| Modelo | Acceso | IF | OP | MVC | Avg. |
|---|---|:-:|:-:|:-:|:-:|
| Xiaomi-Robotics-U1 | open | 6,75 | 6,38 | 6,54 | 6,56 |
| Nano Banana 2.1 | closed | 6,68 | 6,74 | 6,15 | 6,52 |
| GPT-Image-2.5-Sunburst | closed | 6,61 | 6,49 | 5,95 | 6,35 |
| Qwen-Image-3.0-Pro | closed | 6,26 | 5,90 | 5,60 | 5,92 |
| Seedream 5.0 Pro | closed | 6,39 | 5,79 | 5,52 | 5,90 |
| MiniMax-H3-Image | open | 6,44 | 6,15 | 5,77 | 6,12 |
| FLUX 3 Image Klein | open | 5,93 | 5,66 | 5,11 | 5,57 |
| Qwen-Image-2.1 | open | 5,39 | 5,98 | 5,00 | 5,46 |
| FIBO 2.0 Dev | open | 5,84 | 5,41 | 4,89 | 5,38 |
| HunyuanImage-3.0-Instruct | open | 5,70 | 5,28 | 4,83 | 5,27 |

Puntuación media por tipo de edición:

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

Casos por tipo: transfer 84 (incluye iluminación), replace foreground 42, replace background 84 (incluye superficies del espacio de trabajo), add 42, remove 42, move 42 (incluye rotaciones).

Generalización en robot real con demostraciones editadas (tasa de éxito ID y OOD en cinco tareas bimanuales):

| Tarea | ID, XR-1 | ID, XR-1 + U1 | OOD, XR-1 | OOD, XR-1 + U1 |
|---|:-:|:-:|:-:|:-:|
| Store Condiments | 100% | 100% | 0,0% | 88,9% |
| Pack Fruit | 66,7% | 100% | 0,0% | 88,9% |
| Pack Phone | 33,3% | 66,7% | 11,1% | 77,8% |
| Charge Earbuds | 33,3% | 66,7% | 22,2% | 66,7% |
| Shelve Book | 100% | 100% | 22,2% | 88,9% |
| Media | 66,7% | 86,7% | 11,1% | 82,2% |

No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) ni de imagen (FID, CLIP score).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34,1B parámetros, en FP16 los pesos ocupan aproximadamente 68,2 GB, por lo que se requiere al menos esa cifra más memoria para activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un despliegue en FP16 encajaría en configuraciones multi-GPU de clase A100/H100 de 80 GB o en GPUs con suficiente memoria agregada.
- Cabe en GPU de consumo: no disponible; en FP16 no cabría en una RTX 4090 de 24 GB, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: la model card menciona el código de inferencia, entrenamiento y serving liberado en el repositorio GitHub; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible salvo la aceleración relativa de ScanAR (13,1× por imagen de 512×512 frente a la decodificación autorregresiva estándar).

## Comparativa con modelos similares

Comparación con editores de imagen de la misma categoría según los datos del benchmark de edición multivista:

| Modelo | Parámetros | Contexto | Avg. edición (1–10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-Robotics-U1 | 34,1B | no disponible | 6,56 | Apache 2.0 | Abierto (HF, ModelScope) |
| Nano Banana 2.1 | no disponible | no disponible | 6,52 | no disponible (cerrado) | Cerrado |
| GPT-Image-2.5-Sunburst | no disponible | no disponible | 6,35 | no disponible (cerrado) | Cerrado |
| MiniMax-H3-Image | no disponible | no disponible | 6,12 | no disponible | Abierto |
| FLUX 3 Image Klein | no disponible | no disponible | 5,57 | no disponible | Abierto |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados del benchmark de edición provienen de un único juez (Gemini 4 Argon), por lo que las diferencias pequeñas deben interpretarse con cautela, tal como advierte la propia model card.
- U1 no lidera en preservación del original (OP 6,38 frente a 6,74 de Nano Banana 2.1); su ventaja se concentra en seguimiento de instrucciones y consistencia multivista.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación visual: no cuantificado en la información disponible; al ser un modelo generativo autorregresivo, puede producir contenido no fiel a la escena de entrada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del repositorio y de los datos de entrenamiento, no detallados.
- Caveats para producción: no se documentan cuantizaciones ni despliegues probados; el tamaño de 68,2 GB en safetensors exige infraestructura de memoria considerable, y no hay datos publicados de latencia absoluta ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1-ScanAR
- Colección en Hugging Face: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u1
- GitHub: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1
- Paper (arXiv 2612.01730): https://arxiv.org/pdf/2612.01730
- Página del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u1.html
- ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U1
- Licencia: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1/blob/main/LICENSE
- Predecesor Xiaomi-Robotics-U0: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Política XR-1: https://github.com/XiaomiRobotics/Xiaomi-Robotics-1
