# wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld

## Resumen

Phi-4-mini-instruct-SFT-ALFWorld es un checkpoint de ajuste fino supervisado (SFT) sobre el modelo base microsoft/Phi-4-mini-instruct, desarrollado por el usuario wayne-SFT como punto de partida para experimentos de aprendizaje por refuerzo (RL) en el entorno ALFWorld. No se trata de un modelo final orientado a produccion, sino de una politica inicial deliberadamente subentrenada: el autor detuvo el entrenamiento tras 20 pasos de optimizacion de un plan de 50, buscando una tasa de exito de validacion moderada (banda objetivo del 20-30%) en lugar de una saturada.

El modelo resuelve una tarea muy concreta: la navegacion e interaccion en ALFWorld, un entorno textual de tareas domesticas donde el agente debe completar objetivos mediante comandos de accion. Se entrena con pares (prompt, respuesta) generados a partir del conjunto `alf_sft_hc_n200`, que contiene 3254 filas de entrenamiento. El checkpoint final alcanza una tasa de exito de validacion del 18,51% (media de tres semillas de muestreo), por debajo de la banda objetivo, y se eligio por decision de los autores al no existir ningun checkpoint guardado dentro de dicha banda.

Con 3.836.021.760 parametros y pesos en F32 (195 tensores safetensors), hereda la arquitectura Phi-3/Phi-4-mini del modelo base, con una ventana de contexto que el propio entrenamiento limita a 1280 tokens de longitud maxima de secuencia. Su relevancia es metodologica: documenta con detalle un procedimiento de seleccion de checkpoints para RL y sirve como referencia reproducible para otros investigadores que trabajen en agentes sobre ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3/Phi-4-mini, `phi3` en transformers) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1280 tokens de longitud maxima de secuencia en entrenamiento; contexto nativo del modelo base no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (F32, 195 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-4-mini-instruct de Microsoft, un transformer decoder-only de 3.800 millones de parametros aproximadamente. El ajuste fino se realizo con entrenamiento supervisado de parametros completos (behavior cloning) sobre pares (prompt, respuesta) del dataset `alf_sft_hc_n200`, usando el `fsdp_sft_trainer` de verl (commit `20bd331`, fsdp2) con FSDP2. El plan de entrenamiento contemplaba 1 epoca de 50 pasos con batch global de 64 filas (micro-batch de 4 por GPU en 1 GPU), longitud maxima de secuencia de 1280 tokens, optimizador AdamW con learning rate pico de 1e-05, betas [0.9, 0.95], weight decay de 0.01, gradient clipping de 1 y schedule coseno con warm-up lineal del 10% (5 pasos). La semilla de entrenamiento fue la 1.

El checkpoint publicado corresponde al paso 20 de 50. El run guardaba cada 5 pasos y se detuvo tras el paso 35, pero el schedule de learning rate no se acorto, de modo que todas las actualizaciones hasta el paso 20 son las del run completo. La seleccion del punto de partida siguio una regla fijada antes de ver resultados: tomar el primer checkpoint que alcanzara el 25% de exito en validacion, o el anterior si caia en la banda 20-30% y estaba mas cerca del 25%, confirmandolo con tres semillas. Ningun checkpoint guardado cayo en la banda (los pasos adyacentes 23 y 24 obtuvieron 16,00% y 34,96% con semilla 0), por lo que los autores eligieron el paso 20. No se aplico RLHF ni DPO en esta fase; el objetivo es servir de politica inicial para RL posterior.

## Capacidades

- Generacion de texto conversacional multi-turno en el dominio de ALFWorld (comandos de accion, navegacion, manipulacion de objetos).
- Razonamiento de agente de multiples pasos: episodios de hasta 50 acciones por tarea.
- Behavior cloning sobre trayectorias humanas o de politica experta del dataset `alf_sft_hc_n200`.
- Capacidad de seguir instrucciones en formato de prompt/respuesta del entorno ALFWorld.
- Soporte de tool calling / function calling: no disponible de forma explicita; las acciones del entorno se emiten como texto.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades generales del modelo base (codigo, matematicas, razonamiento): potencialmente presentes pero no evaluadas ni garantizadas tras el ajuste corto.

## Casos de uso

- Punto de partida para investigacion en RL de agentes: el checkpoint esta disenado explicitamente como politica inicial para experimentos de aprendizaje por refuerzo sobre ALFWorld, con una tasa de exito del 18,51% que deja margen de mejora.
- Reproduccion de experimentos de SFT: permite replicar el procedimiento de seleccion de checkpoints documentado por los autores (regla de banda 20-30% y confirmacion con tres semillas).
- Estudio comparativo de modelos base para agentes: junto a los checkpoints equivalentes de Llama-3.2-3B-Instruct y Llama-3.1-8B-Instruct, permite comparar el rendimiento inicial de distintos modelos de 3-8B en ALFWorld (18,51% frente a 13,71% y 21,19%).
- Analisis de curvas de aprendizaje en SFT: los resultados por paso (8,76% en el paso 5, 3,28% en el 10, 10,18% en el 15, 19,22% en el 20, hasta 41,04% en el 35) sirven para estudiar la dinamica de entrenamiento en tareas de agente.
- Baseline para evaluacion de tecnicas de RL: cualquier mejora sobre el 18,51% de validacion puede atribuirse al algoritmo de RL aplicado sobre este punto de partida.
- Docencia y divulgacion sobre agentes LLM: el modelo card documenta con inusual detalle el proceso de entrenamiento, seleccion y evaluacion, lo que lo hace util como material didactico.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las tasas de exito de validacion en ALFWorld (`valid_seen` con 140 juegos y `valid_unseen` con 134 juegos, 274 items por semilla, episodios de hasta 50 acciones, muestreo con vLLM a temperatura 0,4, top-p 1, sin top-k).

| Semilla de muestreo | Exitos | Tasa de exito |
|---|---:|---:|
| 0 | 35/140 + 18/134 | 19,22% |
| 1 | 27/140 + 21/134 | 17,48% |
| 2 | 36/140 + 16/134 | 18,83% |
| Media | | 18,51% |

Evolucion por paso de optimizacion (semilla 0):

| Paso | Tasa de exito (semilla 0) | Media semillas 0, 1, 2 |
|---:|---:|---:|
| 5 | 8,76% | |
| 10 | 3,28% | |
| 15 | 10,18% | |
| 20 (este checkpoint) | 19,22% | 18,51% |
| 21 | 15,64% | |
| 22 | 14,20% | |
| 23 | 16,00% | 18,10% |
| 24 | 34,96% | |
| 25 | 31,97% | |
| 30 | 40,28% | |
| 35 | 41,04% | |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en F32 ocupan aproximadamente 15,3 GB (3.836.021.760 parametros x 4 bytes), a los que hay que sumar el espacio de activaciones y cache KV. En F32 se recomienda al menos 20-24 GB de VRAM.
- En cuantizacion de 8 bits, el modelo ocuparia unos 3,8 GB; en 4 bits, unos 1,9 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para F32; RTX 3090, RTX 4080 o superiores para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en F32 y en GPUs con 8-12 GB usando cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), vLLM (usado por los autores para la evaluacion), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se menciona soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con los otros puntos de partida SFT del mismo estudio en ALFWorld:

| Modelo | Parametros | Pasos SFT | Epocas | Exito validacion (media 3 semillas) | Licencia |
|---|---:|---:|---:|---:|---|
| Phi-4-mini-instruct-SFT-ALFWorld (este) | 3,8B | 20 | 0,40 | 18,51% | MIT |
| Llama-3.2-3B-Instruct-SFT-ALFWorld | 3,2B | 18 | 0,36 | 13,71% | no disponible |
| Llama-3.1-8B-Instruct-SFT-ALFWorld | 8B | 15 | 0,30 | 21,19% | no disponible |

El checkpoint de Phi-4-mini supera al de Llama-3.2-3B en exito de validacion con un coste de parametros similar, y queda por debajo del de Llama-3.1-8B, que tiene mas del doble de parametros. La comparacion con modelos de proposito general (no ajustados a ALFWorld) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint deliberadamente subentrenado: solo 20 de 50 pasos de optimizacion (0,40 epocas). No es un modelo final ni un SFT saturado.
- Tasa de exito de validacion del 18,51%, por debajo de la banda objetivo del 20-30% fijada por los autores. No debe interpretarse como un resultado de rendimiento final.
- Dominio extremadamente estrecho: entrenado unicamente para ALFWorld. El comportamiento fuera de ese entorno no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion y de comandos invalidos en el entorno, inherente a un agente entrenado con behavior cloning y pocos pasos.
- Longitud maxima de secuencia de 1280 tokens en entrenamiento; no se documenta el contexto nativo del modelo base ni su comportamiento mas alla de esa longitud.
- Idiomas soportados no documentados; el entrenamiento se realizo en el formato textual de ALFWorld (ingles).
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion y su uso comercial carece de sentido practico dado su caracter de checkpoint de investigacion.
- Sin datos de benchmarks estandar ni evaluaciones de sesgo; no se han realizado auditorias de seguridad.
- Pesos en F32 sin conversiones: el repositorio ocupa 17,8 GB, lo que encarece el almacenamiento y la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Checkpoint hermano Llama-3.2-3B-Instruct-SFT-ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.1-8B-Instruct-SFT-ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.2-3B-Instruct-SFT-WebShop: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint hermano Phi-4-mini-instruct-SFT-WebShop: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Repositorio verl (framework de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog del estudio: no disponible en la informacion proporcionada
