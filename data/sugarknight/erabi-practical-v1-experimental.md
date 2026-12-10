# sugarknight/erabi-practical-v1-experimental

## Resumen

ERABI (えらび, "elegir" en japones) es un modelo experimental de clasificacion por eleccion (choice classification) construido por el desarrollador independiente sugarknight sobre `knowledgator/gliclass-instruct-large-v1.0`. No genera texto ni ejecuta herramientas: recibe un contexto, una pregunta de criterio y entre 2 y 16 opciones, y devuelve una distribucion de probabilidad sobre todas las candidatas. Esta pensado como "motor de decision local" para seleccion de herramientas en conversaciones, comportamiento de NPC en videojuegos o clasificacion de peligrosidad de comandos.

Tecnicamente es un ajuste fino de GLiClass Large, una arquitectura de clasificacion zero-shot eficiente derivada de DeBERTa, con unos 438,7 millones de parametros. El autor distribuye tres formatos: safetensors para PyTorch, ONNX FP32 para CPU y ONNX FP16 para GPU, con un limite de 512 tokens para la entrada completa (contexto, pregunta y opciones). La ventana tan corta es la restriccion estructural mas importante del modelo.

La relevancia actual es doble: por un lado ofrece una alternativa de inferencia local a APIs de decision generalistas, y por otro el autor publica una comparativa reproducible de 150 preguntas contra sistemas como Jev, CLEF o GPT-6 Luna. El modelo esta marcado explicitamente como experimental, con 11 descargas y sin likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiClass Large (clasificacion zero-shot sobre encoder tipo DeBERTa), ajuste fino |
| Parametros totales | 438.672.897 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens para la entrada completa (contexto + pregunta + opciones) |
| Tipos de cuantizacion | FP32 (PyTorch safetensors y ONNX), FP16 (ONNX GPU); no se publican GGUF ni NF4 |
| Idiomas soportados | japones, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX FP32, ONNX FP16 |

## Arquitectura y entrenamiento

El modelo parte de `knowledgator/gliclass-instruct-large-v1.0`, un clasificador zero-shot de la familia GLiClass que trata las etiquetas como entradas y calcula puntuaciones de compatibilidad entre el texto y cada candidata. ERABI reutiliza esa cabeza de clasificacion y la reentrena para el formato concreto de tres campos (contexto, pregunta, lista de opciones con id y texto), devolviendo una distribucion normalizada sobre las 2 a 16 alternativas. No hay decodificacion autoregresiva, ni modo de razonamiento, ni atencion lineal: es un encoder puro con una pasada forward por consulta.

El autor indica que el ajuste fino uso datos que incluyen japones, ingles y chino. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican hiperparametros de entrenamiento en la model card; el autor remite a la documentacion `TRAINING.md` del repositorio de GitHub para el formato de datos y el procedimiento de ajuste.

## Capacidades

- Clasificacion por eleccion: dado un contexto, una pregunta de criterio y entre 2 y 16 opciones, devuelve la probabilidad de cada una y el identificador de la mejor candidata.
- Seleccion de herramientas en conversaciones: puede elegir entre funciones como "buscar en web", "generar imagen" o "charlar" a partir del estado de la conversacion.
- Decision de comportamiento para agentes y NPC: util para ramificar acciones en juegos o simulaciones sin invocar un LLM generativo.
- Clasificacion de peligrosidad de comandos: etiquetar comandos o acciones como seguras, dudosas o peligrosas.
- Multilinguee en japones, ingles y chino, con capacidad de mezclar idiomas dentro de la misma entrada.
- No soporta tool calling en sentido estricto: no emite llamadas a funciones ni ejecuta acciones; solo puntua opciones ya enumeradas por el sistema anfitrion.
- No soporta generacion de texto, razonamiento multi-paso ni vision o audio.
- Inferencia local en CPU y GPU mediante ONNX Runtime o PyTorch, con API HTTP local y CLI segun la documentacion del autor.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el sistema pasa el historial reciente como contexto y las herramientas disponibles como opciones; ERABI devuelve la probabilidad de cada herramienta y el orquestador ejecuta la de mayor puntuacion. Encaja porque evita una llamada a un LLM generativo para una decision de etiquetado simple.
- Comportamiento de NPC en videojuegos: en cada turno se envian el estado del jugador y las acciones posibles ("atacar", "huir", "negociar", "ignorar") como opciones, y el motor del juego usa la distribucion para elegir o para introducir variabilidad estocastica.
- Clasificacion de peligrosidad de comandos en terminales o pipelines: antes de ejecutar un comando generado por un agente, se le pasa como contexto y se ofrecen etiquetas de riesgo; si la probabilidad de "peligroso" supera un umbral, se bloquea.
- Filtrado y triaje de tickets de soporte: clasificar cada mensaje entrante en categorias predefinidas (facturacion, incidencia tecnica, cancelacion, consulta general) en japones, ingles o chino, con la ventaja de que las categorias se pueden cambiar en caliente sin reentrenar.
- Moderacion ligera de contenido: puntuar si un fragmento encaja en categorias como "spam", "insulto" o "contenido valido", usando la distribucion de probabilidad como senal de confianza.
- Etiquetado semiautomatico en anotacion de datos: preclasificar ejemplos con un conjunto de etiquetas candidatas para que un anotador humano revise solo los casos de baja confianza.
- Despliegue en dispositivos modestos: al ocupar unos 1,76 GB en ONNX FP32 y unos 0,88 GB en ONNX FP16, cabe en portatiles y en GPUs de consumo, lo que permite decision local sin depender de la nube.

## Benchmarks y rendimiento

El autor publica una comparativa de 150 preguntas (96 de clasificacion de intenciones MASSIVE en japones, ingles y chino, y 54 de relacion entre frases XNLI en ingles y chino) medida el 2026-10-07 en una RTX 5060 Ti de 16 GB con Ryzen 7 5800X y 96 GB de RAM. La metrica es la coincidencia con la etiqueta publicada del dataset, no la puntuacion oficial del benchmark.

| Modelo y configuracion | Acierto | Inicializacion (s) | Media por consulta (ms) | VRAM (GiB) | RAM pico (GiB) |
|---|---:|---:|---:|---:|---:|
| ERABI GPU ONNX FP16 | 70,00 % | 31,32 | 28,80 | 1,66 | 1,60 |
| ERABI GPU ONNX FP32 | 70,00 % | 10,25 | 30,73 | 2,49 | 2,35 |
| ERABI GPU PyTorch FP32 | 70,00 % | 6,87 | 46,66 | 2,13 | 2,01 |
| ERABI CPU ONNX FP32 | 70,00 % | 9,33 | 177,62 | no usa | 2,69 |
| Laya ID + descripcion | 62,67 % | 8,42 | 32,73 | 2,90 | 2,90 |
| Laya clave de texto | 71,33 % | 8,05 | 36,85 | 3,40 | 2,94 |
| CLEF Flash NF4 GPU | 87,33 % | 33,24 | 251,60 | 8,37 | 4,61 |
| CLEF 27B NF4 CPU offload | 90,67 % | 79,70 | 2.095,20 | 13,07 | 14,36 |
| Jev 1.13 API | 90,67 % | no disponible | 357,71 | no disponible | no disponible |
| GPT-6 Luna Decisions | 80,67 % | no disponible | 303,13 | no disponible | no disponible |

El propio autor advierte que las diferencias de pocas preguntas no permiten concluir una superioridad general, y que las entradas son cortas (61 a 133 tokens segun el tokenizador de ERABI). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo y no aplica a esas tareas.

## Requisitos de hardware

- VRAM estimada: unos 1,66 GiB en ONNX FP16 en GPU y 2,49 GiB en ONNX FP32, medidos como incremento de memoria de GPU durante la inferencia, no como consumo exclusivo del modelo.
- RAM en CPU: alrededor de 2,69 GiB de pico de proceso con ONNX FP32 en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 3-4 GB libres; el autor verifico con una RTX 5060 Ti de 16 GB. Cabe sobradamente en una RTX 3060, 4060 o superior.
- Cabe en GPU de consumo: si, con margen amplio. Tambien funciona en CPU con ONNX Runtime a unos 178 ms por consulta en el equipo de referencia.
- Opciones de despliegue: ONNX Runtime (CPU y GPU con CUDA Execution Provider), PyTorch, CLI, API HTTP local y procesamiento por lotes documentados por el autor. No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma nativa.
- Latencia y throughput: 28,80 ms de media por consulta en GPU ONNX FP16 (minimo 20,51 ms, maximo 102,64 ms) y 177,62 ms en CPU. La inicializacion varia entre 6,87 s (PyTorch GPU) y 31,32 s (ONNX FP16 GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en el set de 150 | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| ERABI practical v1 experimental | 438 M | 512 tokens | 70,00 % | Apache 2.0 | Local, ONNX y PyTorch |
| Laya (clave de texto) | no disponible | no disponible | 71,33 % | no disponible | Local |
| CLEF Flash NF4 | no disponible (modelo mayor, requiere 8,37 GiB) | no disponible | 87,33 % | no disponible | Local con GPU de gama alta |
| CLEF 27B NF4 | 27.000 M aprox. | no disponible | 90,67 % | no disponible | Local con offload a CPU, 2 s por consulta |
| Jev 1.13 API | no disponible | no disponible | 90,67 % | propietaria | API, 358 ms por consulta |
| GPT-6 Luna Decisions | no disponible | no disponible | 80,67 % | propietaria | API, 303 ms por consulta |

La ventaja de ERABI no es la precision maxima sino la relacion entre latencia, huella de memoria y coste cero por consulta: es el sistema local mas rapido de la comparativa y el que menos VRAM consume, a costa de unos 17 puntos de acierto frente a CLEF 27B y Jev en este conjunto concreto.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor, con 11 descargas y sin validacion externa; no debe tratarse como componente critico de produccion sin evaluacion propia.
- Limite duro de 512 tokens para la entrada completa: contextos largos deben truncarse o resumirse, lo que puede degradar la decision.
- No genera texto ni ejecuta acciones; solo puntua opciones predefinidas. La calidad depende de como se redacten las opciones.
- Cobertura linguistica limitada a japones, ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Riesgo de sesgo heredado del modelo base y de los datos de ajuste, no cuantificado en la informacion disponible.
- Riesgo de calibracion deficiente: las probabilidades no estan validadas como probabilidades calibradas, por lo que los umbrales deben ajustarse empiricamente.
- La comparativa del autor usa solo 150 preguntas, con entradas cortas y una unica maquina; no es concluyente sobre el rendimiento general.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base GLiClass y sus dependencias deben verificarse por separado.
- El paquete Python `erabi` y los formatos ONNX anaden dependencias de version (Python 3.11 o superior, `onnxruntime` o `onnxruntime-gpu`); mezclar CPU y GPU en el mismo entorno rompe la instalacion.
- En Windows sin privilegios de administrador es necesario configurar `HF_HUB_DISABLE_SYMLINKS=1` para el cache de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sugarknight/erabi-practical-v1-experimental
- Repositorio GitHub: https://github.com/sugarkwork/erabi
- Documentacion de uso: https://github.com/sugarkwork/erabi/blob/main/docs/USAGE.md
- Documentacion de entrenamiento y formato de datos: https://github.com/sugarkwork/erabi/blob/main/docs/TRAINING.md
- Modelo base: https://huggingface.co/knowledgator/gliclass-instruct-large-v1.0
- Guia de PyTorch: https://pytorch.org/get-started/locally/
- Tabla de compatibilidad de ONNX Runtime CUDA: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html
