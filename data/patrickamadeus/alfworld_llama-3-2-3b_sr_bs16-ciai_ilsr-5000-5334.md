# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5000.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5000.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un banco de tareas de manipulacion de objetos en texto con estructura de juegos tipo TextWorld. Lo publica el usuario patrickamadeus en Hugging Face y aplica el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina datos de trayectorias expertas con datos de autorreflexion generados por el propio modelo.

El modelo no es un asistente generalista: es un especialista en seguir instrucciones de ALFWorld, navegar habitaciones, recoger y colocar objetos y completar tareas en un maximo de 50 pasos. Emplea la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parametros totales y una ventana de entrenamiento de 4.096 tokens. Su relevancia actual reside en que demuestra que un modelo de 3B, ajustado con datos de experiencia temprana y autorreflexion, alcanza un 87,5 % de tasa de exito en el split valid_seen de ALFWorld, un resultado competitivo para su tamano.

La ficha se centra en el checkpoint publicado en la actualizacion 5.000 de un calendario de 5.334 actualizaciones (1,88 epocas sobre 42.666 filas), sin estado del optimizador. Es un artefacto de investigacion reproducible, no un modelo listo para producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; la ventana nativa de Llama 3.2 3B es mayor, pero no se documenta en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el perfil multilingue de Llama 3.2, no declarado por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atencion causal estandar, y se somete a un ajuste fino supervisado completo (todos los parametros, bf16) con LlamaFactory sobre 4 GPU A100 de 40 GB en DeepSpeed ZeRO-2 con paralelismo de datos. Se usa paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3 % de warmup, semilla 0 y checkpointing de gradientes. El lote es de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre todos los turnos del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

Los datos proceden de osunlp/early-experience, carpeta alfworld/: 21.335 filas expertas extraidas de las guias doradas integradas en los juegos de entrenamiento de ALFWorld y 21.331 filas de autorreflexion generadas por el propio modelo (el brazo SR del nombre). En total, 42.666 filas y 1,88 epocas. El metodo sigue a Zhang et al. (arXiv 2510.08558), "Agent Learning via Early Experience", que mezcla experiencia experta con reflexiones del agente para mejorar la politica sin interaccion en linea adicional. No se documenta RLHF ni DPO; el ajuste es puramente supervisado. El checkpoint publicado corresponde a la actualizacion 5.000 de 5.334 y no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de ALFWorld: interpretar la observacion actual, elegir una accion valida y mantener el estado de la tarea.
- Seguimiento de instrucciones de manipulacion de objetos: localizar, coger, calentar, enfriar, limpiar y colocar objetos en receptaculos.
- Planificacion de multiples pasos con un limite de 50 acciones por episodio.
- Autorreflexion: el modelo fue entrenado con filas de reflexion propias, por lo que puede generar analisis de sus fallos previos dentro del formato de entrenamiento.
- Formato de agente textual de ALFWorld (observaciones y comandos en lenguaje natural), no tool calling generico ni function calling estructurado.
- Capacidades multilingues: no disponibles de forma declarada; el entrenamiento es en ingles por la naturaleza de ALFWorld.
- No se documenta soporte de vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en agentes basados en lenguaje: reproducir el experimento de "early experience" con un checkpoint ya entrenado y comparar la tasa de exito frente al modelo base en valid_seen.
- Evaluacion de tecnicas de autorreflexion: usar el modelo como politica de referencia para medir cuanto aportan las filas de reflexion frente a las puramente expertas en tareas de manipulacion.
- Generacion de datos sinteticos de trayectorias: ejecutar el agente sobre nuevos juegos de ALFWorld para producir rollouts que alimenten un posterior ajuste o un filtro de calidad.
- Estudio de generalizacion en entornos TextWorld: analizar como se comporta un modelo de 3B en tareas con vocabulario y layouts distintos a los de entrenamiento.
- Linea base para comparativas de agentes pequenos: servir como referencia de 3B frente a modelos mayores en el mismo benchmark, con un coste de inferencia bajo.
- Prototipado de planificadores de acciones en dominios de hogar simulado: reutilizar el formato de observacion/accion para entornos domesticos textuales antes de pasar a simuladores 3D.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, worker seeds 1000+, max 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 87,5 % (checkpoint 5.000) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas cache KV y overhead; unos 9-10 GB en la practica con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,2 GB.
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento (4 x A100 40 GB con ZeRO-2); para inferencia basta una RTX 4090, RTX 3090, L4 o incluso una RTX 4060 Ti de 16 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits y con 12-16 GB en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama requieren convertir los safetensors a GGUF o cargar el checkpoint; al ser un ajuste de Llama 3.2 3B, el pipeline de conversion es el estandar de Llama.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5000.5334 | 3,6 B | 4.096 (entrenamiento) | 87,5 % | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K nativo | no disponible en la informacion | llama3.2 | Hugging Face |
| Otros agentes ALFWorld de la literatura | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al checkpoint publicado.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para ALFWorld y puede degradar su comportamiento conversacional general respecto al Llama 3.2 3B Instruct original.
- Puntuacion optimista: no hay conjunto de validacion separado; los checkpoints se seleccionan sobre el mismo test de 128 episodios, lo que infla la tasa de exito reportada.
- Sesgos: no documentados por el autor; al heredar Llama 3.2, arrastra los sesgos del modelo base, aunque el ajuste en un dominio cerrado los hace menos visibles.
- Riesgo de alucinacion: alto en acciones no validas del entorno (objetos o receptaculos inexistentes), aunque el bucle de ALFWorld penaliza esas acciones.
- Contexto limitado a 4.096 tokens en entrenamiento; secuencias mas largas pueden degradar el rendimiento.
- Idioma: entrenado en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales.
- Pesos unicamente: no se incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento desde este checkpoint.
- Bajo uso comunitario (34 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5000.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
