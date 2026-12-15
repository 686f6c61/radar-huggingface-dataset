# styal/Armstral-3B

## Resumen

Armstral-3B es un modelo vision-language-action (VLA) desarrollado por el usuario styal, construido como fine-tuning de Ministral-3-3B-Reasoning-2512 de Mistral AI. Su proposito es controlar un brazo robotico SO-101 de 6 ejes a partir de una unica camara fija: el modelo observa la imagen y responde con coordenadas de pixel que el controlador traduce en movimientos de las articulaciones. No almacena calibracion en los pesos; el controlador estima la camara a partir del propio movimiento del brazo y proyecta un rayo a traves del pixel elegido.

El modelo se entrena con Halo (SFT) sobre datos sinteticos de MuJoCo en tres etapas: pointing, contrato y planificacion, y multi-turno. Con 3.849.090.048 parametros y licencia Apache 2.0, es relevante porque demuestra que un modelo de 3B puede resolver tareas de manipulacion robotica con precision de pixel (12,5 px de error medio frente a 126,4 px del modelo base) sin necesidad de multiples vistas ni calibracion explicita. Su uso esta restringido a simulacion: no se ha validado transferencia a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language derivada de Ministral-3-3B-Reasoning-2512 (transformer multimodal, image-text-to-text) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16, float16 (mencionados en la model card); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Armstral-3B parte de Ministral-3-3B-Reasoning-2512, un modelo multimodal de 3B parametros de Mistral AI, y se ajusta mediante tres etapas de Halo SFT sobre datos sinteticos generados en MuJoCo. La primera etapa entrena pointing sobre el dataset `styal/pointing-merged` (17.404 filas), produciendo el adaptador `styal/pointing-halo-sft-v3exact`. La segunda entrena contrato y planificacion sobre `styal/pointing-contract-thinking` (3.300 filas), generando `styal/pointing-halo-contract-thinking-merged`. La tercera etapa entrena multi-turno sobre `styal/Armstral-3B-pointing-multiturn` (1.400 filas) y da lugar al modelo final.

El modelo responde con un objeto JSON por turno en coordenadas de pixel de la imagen recibida, con acciones como `pick`, `push`, `place` y `done`. En la primera decision de una tarea emite un bloque `[THINK]` breve con una frase sobre la escena y una linea de plan; los turnos posteriores responden solo con el JSON. El controlador asociado estima la camara a partir del movimiento del brazo, lanza un rayo a traves del pixel seleccionado, encuentra el punto del banco de trabajo y resuelve las articulaciones. No hay calibracion almacenada en los pesos. El entrenamiento se realizo para la White Circle Halo Competition, pista `ft-mistral`.

## Capacidades

- Generacion de acciones roboticas en formato JSON con coordenadas de pixel: `pick`, `push`, `place` y `done`.
- Pointing preciso sobre objetos en una imagen de camara fija (error medio de 12,5 px en tarea held-out).
- Planificacion multi-turno con retroalimentacion: cada turno puede incorporar el mensaje de fallo y un frame recien renderizado.
- Bloque `[THINK]` inicial con descripcion de escena y plan en la primera decision de cada tarea.
- Razonamiento visual heredado del modelo base Ministral-3-3B-Reasoning.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: si, mediante el bucle multi-turno con retroalimentacion del controlador.
- Capacidades multilingues: no disponible.
- Capacidades de vision: si, procesa una unica imagen de camara fija por turno.
- Capacidades de audio: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion con MuJoCo: el modelo elige el pixel objetivo y el controlador resuelve las articulaciones del brazo SO-101; adecuado porque el modelo fue entrenado especificamente sobre datos sinteticos de MuJoCo y responde en el formato JSON que espera el controlador.
- Tareas de pick-and-place en entornos simulados: el modelo emite `pick` con coordenadas del objeto y `place` con coordenadas de destino; util para prototipar politicas de manipulacion sin calibracion de camara.
- Tareas de push: el modelo emite `push` con coordenadas del objeto y direccion `toward`; en la model card se reporta exito en 34 de 44 intentos.
- Investigacion en vision-language-action: sirve como referencia de fine-tuning de un modelo multimodal de 3B para control robotico con una sola vista, reproducible con los datasets publicados.
- Evaluacion de pointing visual: el modelo puede usarse para medir precision de localizacion de objetos en imagenes con coordenadas de pixel, con un error medio de 12,5 px en la tarea held-out.
- Planificacion multi-turno con retroalimentacion: el modelo mantiene coherencia de secuencia en el 98,3% de las secuencias completas en evaluacion teacher-forced, lo que permite integrarlo en bucles de control que reintentan tras fallos.
- Demostraciones interactivas y educativas: existe un Space de Hugging Face y un cuaderno de Colab para probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

| Metrica | Base Ministral-3-3B-Reasoning-2512 | Armstral-3B |
|---|---|---|
| Accion nombrada correctamente | 0,0% | 100,0% |
| Error de pixel, media | 126,4 px | 12,5 px |
| Error de pixel por slice | 32,6 / 180,8 / 165,9 | 12,0 / 11,9 / 13,5 |
| Respuestas usables | 100% | 100% |
| Coincidencia de secuencia completa (multi-turno, teacher-forced) | 77,5% | 98,3% |
| Pick en bucle cerrado, 16 filas, primer turno | no disponible | 2/16 |
| Pick en bucle cerrado, 16 filas, hasta tres turnos | no disponible | 6/16 (37,5%) |
| Push | no disponible | 34/44 |

Las mediciones de pointing se realizaron sobre tres slices independientes de 20 filas en una RTX 6000 PRO. El checkpoint reproduce su media dentro de 0,1 px entre ejecuciones; el modelo base varia (134,5 px en una A10G) porque no nombra una accion valida. El pick en bucle cerrado usa 16 filas con mensaje de fallo y frame recien renderizado en cada turno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,7 GB en bfloat16 o float16 (el tamano del repo es de 7,7 GB para 3.849.090.048 parametros).
- GPU recomendadas: RTX 6000 PRO (usada en las mediciones), A10G (usada para el modelo base); cualquier GPU con al menos 8 GB de VRAM en float16.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como indica la model card (`dtype="float16", low_cpu_mem_usage=True, device_map="cuda"`).
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (`fix_mistral_regex=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Armstral-3B | 3.849.090.048 | no disponible | 100% accion correcta, 12,5 px error medio, 98,3% secuencia completa | Apache 2.0 | Hugging Face |
| Ministral-3-3B-Reasoning-2512 (base) | ~3B | no disponible | 0,0% accion correcta, 126,4 px error medio, 77,5% secuencia completa | no disponible | Hugging Face |
| Otros VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada; la unica comparativa documentada es frente al modelo base.

## Limitaciones y advertencias

- El agarre (pick) no es fiable: solo 2/16 en el primer turno y 6/16 con hasta tres turnos en 16 filas de pick. El modelo apunta a la caja en algunos reintentos y las pinzas no cierran sobre una cara en las posiciones azul y amarilla incluso con punteria de 1 px.
- El modelo no puede ver lo que sostiene: dos frames con la misma pose y el mismo texto, uno con un cubo entre las pinzas, reciben la misma respuesta en el 100% de los pares (50% de acierto, azar). El estado de agarre proviene del controlador, no de la imagen.
- Solo simulacion: todo se ha probado en MuJoCo; no se ha realizado transferencia a hardware real.
- Los numeros y clips de pick anteriores al 2026-12-12 estan retirados porque un controlador anterior fijaba el cubo a las puntas de los dedos cuando un cierre parecia proximo, haciendo que un fallo se renderizase como agarre.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo base no nombraba acciones validas y escribia puntos arbitrarios.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia; el modelo base Ministral-3-3B-Reasoning-2512 tiene su propia licencia no detallada en la informacion disponible.
- Caveat para produccion: el modelo depende de un controlador externo que estima la camara y resuelve las articulaciones; no es autonomo y no debe usarse en robotica fisica sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/styal/Armstral-3B
- Demo interactiva (Space): https://huggingface.co/spaces/styal/armstral
- Cuaderno de Colab: https://colab.research.google.com/drive/1yv-qNp6fDTIYubIAPaiMUrCUymTREt9c?usp=sharing
- Video pick: https://huggingface.co/styal/Armstral-3B/resolve/main/pick.mp4
- Video push: https://huggingface.co/styal/Armstral-3B/resolve/main/push.mp4
- Dataset pointing-merged: https://huggingface.co/datasets/styal/pointing-merged
- Dataset pointing-contract-thinking: https://huggingface.co/datasets/styal/pointing-contract-thinking
- Dataset Armstral-3B-pointing-multiturn: https://huggingface.co/datasets/styal/Armstral-3B-pointing-multiturn
- Adaptador pointing-halo-sft-v3exact: https://huggingface.co/styal/pointing-halo-sft-v3exact
- Adaptador pointing-halo-contract-thinking-merged: https://huggingface.co/styal/pointing-halo-contract-thinking-merged
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
