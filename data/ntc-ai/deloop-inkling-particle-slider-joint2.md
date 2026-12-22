# ntc-ai/deloop-inkling-particle-slider-joint2

## Resumen

deloop-inkling-particle-slider-joint2 es un adaptador de investigacion publicado por ntc-ai sobre el modelo base nokeepai/Inkling-2-Mini-Unbound (revision v3). Su objetivo es comprimir en una sola pasada el comportamiento que el modelo base obtiene al ejecutar dos o tres pasadas recurrentes sobre sus capas intermedias. El adaptador predice la memoria que esas capas reciben normalmente de una pasada anterior y ajusta su atencion, de modo que en inferencia solo se necesita el modelo original mas un "slider" de intensidad.

El resultado reportado por el autor es un salto de precision del 26,2% al 81,2% en una evaluacion personalizada de 942 preguntas de cuatro opciones de ARC-Challenge, frente al 94,9% del modelo nativo con tres pasadas. El adaptador ocupa aproximadamente 11 MB y se distribuye junto con codigo de inferencia en Python que no requiere instalar ParticleGAN ni realizar pasadas adicionales del profesor.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: el propio autor advierte de que no se ha cualificado para generacion de contexto largo, decodificacion con cache KV, entradas multimodales ni calidad general de chat, y que el modelo base es un modelo sin filtrar que puede producir contenido incorrecto o inseguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer de profundidad recurrente (Inkling-2-Mini-Unbound); actualiza las 12 capas intermedias con prediccion de memoria y ajuste de atencion dependiente de la entrada |
| Parametros totales | No disponible para el adaptador (tamano de fichero ~11 MB); no disponible para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el modelo base se descarga en ~19,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para adaptadores y codigo; Apache 2.0 para los pesos base (nokeepai/Inkling-2-Mini-Unbound) |
| Formato de pesos | Safetensors (joint2-896.safetensors, joint2-1792.safetensors) |

## Arquitectura y entrenamiento

El adaptador se acopla a las 12 capas intermedias del modelo base y actua en una unica pasada. Para cada capa, predice la memoria que esas capas recibirian de una pasada previa en el modelo recurrente original y modula la atencion en funcion de la entrada. El autor describe el mecanismo como un adaptador enrutado ("routed adapter") que no puede expresarse mediante una fusion PEFT estandar, porque las actualizaciones dependen de la entrada y existe una rama de memoria adicional. En inferencia solo se necesita el modelo base y un parametro escalar de intensidad ("strength") que interpola entre el comportamiento de una pasada plana y el comportamiento destilado.

El entrenamiento se realizo por destilacion de conocimiento desde el modelo profesor nativo de tres pasadas, usando preguntas sin etiquetar de la misma familia de benchmark (ARC-Challenge). Se publican dos checkpoints: uno tras 896 actualizaciones y otro tras 1.792. El autor senala que duplicar datos y actualizaciones no produjo una ventaja clara: en 174 preguntas no vistas previamente, el checkpoint de 1.792 pasos con strength 0,4375 obtuvo 140/174 frente a 141/174 del checkpoint de 896 pasos con strength 0,5. El pipeline declarado es multiple-choice y la evaluacion puntua el siguiente token A-D.

## Capacidades

- Resolucion de preguntas de opcion multiple de ciencias (formato ARC-Challenge) mediante puntuacion del siguiente token A-D.
- Recuperacion del comportamiento de multiples pasadas recurrentes en una sola pasada, con control fino mediante el parametro strength.
- Ejecucion en GPU CUDA con un cargador Python propio que mantiene los expertos empaquetados en GPU.
- No se ha cualificado para generacion de texto abierta de calidad, contexto largo, decodificacion con cache KV ni entradas multimodales.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de investigacion sobre profundidad recurrente: el adaptador permite comparar el coste computacional de una pasada frente a dos o tres pasadas en el mismo modelo base, manteniendo la precision en tareas de opcion multiple.
- Reduccion de latencia en inferencia de modelos recurrentes: al eliminar las pasadas adicionales, se reduce el numero de forward passes necesarios para alcanzar precisiones cercanas a las del modelo nativo de tres pasadas.
- Banco de pruebas para tecnicas de destilacion de conocimiento: el par de checkpoints (896 y 1.792 pasos) y las metricas publicadas sirven para estudiar el efecto de escalar datos y actualizaciones en adaptadores de destilacion.
- Analisis de adaptadores enrutados dependientes de la entrada: el codigo de inferencia y el formato de pesos permiten estudiar mecanismos de actualizacion que no se expresan con PEFT estandar.
- Reproduccion de resultados de ARC-Challenge: los scripts evaluate_arc.py y predictions.csv permiten auditar las predicciones registradas contra el dataset original sin cargar el modelo base.
- Prototipado de sistemas de respuesta a preguntas cientificas de cuatro opciones en ingles, siempre que se acepte que el modelo no esta cualificado para produccion ni para generacion abierta.
- Estudio de la relacion entre strength y precision: el barrido de validacion publicado (validation.json) permite analizar como varia la exactitud con la intensidad del adaptador.

## Benchmarks y rendimiento

Evaluacion personalizada del autor sobre 942 preguntas de cuatro opciones de ARC-Challenge (puntuacion del siguiente token A-D):

| Sistema | Pasadas | Correctas (de 942) | Precision |
|---|---:|---:|---:|
| Inkling Unbound v3 plano | 1 | 247 | 26,2% |
| Inkling Unbound v3 plano | 2 | 558 | 59,2% |
| Joint2, 896 actualizaciones (strength 0,5) | 1 | 762 | 80,9% |
| Joint2, 1.792 actualizaciones (strength 0,5) | 1 | 765 | 81,2% |
| Profesor nativo | 3 | 894 | 94,9% |

El autor indica que el checkpoint de 1.792 pasos recupero 518 de las 647 respuestas correctas que separan una y tres pasadas (80,1% de la brecha). En 174 preguntas no vistas previamente, el checkpoint de 1.792 pasos con strength 0,4375 obtuvo 140/174 frente a 141/174 del checkpoint de 896 pasos con strength 0,5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria; el autor probo en una RTX A6000 de 48 GB.
- Descarga inicial de aproximadamente 19,5 GB para el modelo base Inkling-2-Mini-Unbound v3 (el adaptador ocupa ~11 MB).
- El cargador mantiene los expertos empaquetados en GPU, por lo que el consumo de VRAM depende del modelo base, no del adaptador.
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo (RTX 4090, 3090, etc.); no disponible.
- Opciones de despliegue: cargador Python propio incluido en el repositorio (inkling_deloop.py) con Python 3.12 en Linux; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pasadas | Precision ARC (942) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Inkling Unbound v3 plano (1 pasada) | 1 | 26,2% | Apache 2.0 (base) | Hugging Face |
| Inkling Unbound v3 nativo (3 pasadas) | 3 | 94,9% | Apache 2.0 (base) | Hugging Face |
| Joint2 896 (strength 0,5) | 1 | 80,9% | MIT (adaptador) | Hugging Face |
| Joint2 1.792 (strength 0,5) | 1 | 81,2% | MIT (adaptador) | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es un modelo sin filtrar y puede producir contenido inseguro o incorrecto.
- Las completaciones cortas en modo greedy pueden repetir texto o cambiar a formato de examen.
- No se ha cualificado para generacion de contexto largo, decodificacion con cache KV, entradas multimodales ni calidad general de chat.
- La evaluacion se limita a preguntas de opcion multiple de ciencias en ingles; no se ha demostrado transferencia a otras tareas ni a conversacion.
- El entrenamiento uso preguntas sin etiquetar de la misma familia de benchmark, por lo que los resultados pueden no generalizar fuera de ARC-Challenge.
- El adaptador no puede fusionarse con PEFT estandar: requiere el cargador Python proporcionado.
- Cualquier revision del modelo base distinta de la v3 fijada (14d5c3e1...) tiene pesos diferentes y puede no ser compatible.
- La licencia MIT cubre adaptadores y codigo; los pesos base siguen bajo Apache 2.0 de nokeepai y el dataset ARC bajo CC BY-SA 4.0.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Revision v3 fijada: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/14d5c3e1ced6140d2f150feb74e4c60f65be7bf5
- Protocolo y resultados: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/EXPERIMENT.md
- Predicciones registradas: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/predictions.csv
- Barrido de validacion: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/validation.json
- Metricas de entrenamiento: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/evaluation/frames.csv
- Configuracion del modelo y entrenamiento: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/joint2.json
- Checkpoint 896: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/resolve/main/joint2-896.safetensors
- Checkpoint 1.792: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/resolve/main/joint2-1792.safetensors
- Licencia: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-joint2/blob/main/THIRD_PARTY_NOTICES.txt
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Paper ARC (arXiv:1803.05457): https://arxiv.org/abs/1803.05457
- Proyecto HyperGAN Deloop: https://github.com/HyperGAN/deloop-inkling-particle-slider
- Repositorio Inkling host: https://github.com/HyperGAN/inkling-particle-slider/tree/7d43491da7822a6ba2479bc3e2a7a4f
