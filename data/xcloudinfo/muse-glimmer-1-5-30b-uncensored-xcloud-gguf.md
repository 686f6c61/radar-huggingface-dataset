# xCloudinfo/Muse-Glimmer-1.5-30B-Uncensored-xCloud-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-xCloud es una cuantizacion GGUF de un modelo multimodal de razonamiento derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicada por xCloudinfo (云碩科技). El autor aplica una ablacion de direccion (ortogonalizacion de pesos, metodo de Arditi et al. 2024 adaptado a los tokens de razonamiento) para eliminar la direccion interna que decide si el modelo rechaza una peticion, reduciendo el exceso de rechazo sin reentrenar el modelo.

Se trata de un modelo denso de 30B con 52 capas y codificador de imagen, orientado a tareas de razonamiento con etiquetas think y vision (pipeline `image-text-to-text`). El repo distribuye siete niveles de cuantizacion GGUF (Q8_0 a IQ2_M), el codificador de imagen en `mmproj` y una matriz de importancia (imatrix) calibrada con corpus en chino tradicional.

Su relevancia practica es doble: por un lado ofrece un modelo de 30B multimodal ejecutable en una sola GPU consumer o profesional con llama.cpp; por otro, documenta de forma medible el efecto de la ablacion sobre la tasa de rechazo (de 60/60 a 0-2/60 en prompts daninos) y sobre el rendimiento general (76,6 % frente a 75,9 % del original en un examen de conocimiento de Taiwan de 1.200 preguntas). El autor advierte explicitamente de que no debe desplegarse en entornos que requieran barreras de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas) con codificador de imagen |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso de llama-server emplea `-c 32768` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; mmproj en F16; imatrix |
| Idiomas soportados | Chino (zh, con enfasis en chino tradicional), ingles (en) |
| Licencia | Apache-2.0 (los pesos); el modelo base incluye ademas `USAGE_POLICY.md` de Meta con restricciones propias |
| Formato de pesos | GGUF (libreria `gguf`), con archivo `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un transformer denso de 52 capas con aproximadamente 27,85B de parametros y un codificador de imagen integrado, disenado como modelo multimodal de razonamiento que genera un segmento de pensamiento (etiquetas think) antes de la respuesta final. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura exacta del codificador de imagen.

La modificacion de xCloudinfo no es un reentrenamiento: aplica ortogonalizacion de pesos sobre 104 matrices que escriben en el flujo residual (salidas de atencion y de la red feed-forward de cada capa). La direccion de rechazo se extrae de la capa 26, combinando los modos de pensamiento bajo y alto en una sola direccion, con una intensidad de 1,2. El resto de los 1.331 tensores de los archivos reescritos es identico bit a bit al original. En 40 prompts de desarrollo, el desplazamiento KL de las respuestas normales respecto al original es de 0,079, lo que indica una perturbacion acotada de la distribucion de salida.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con `--jinja`.
- Razonamiento explicito en dos profundidades controlables mediante parametros de la peticion (`enable_thinking` y `reasoning_effort` con valores `low` y `high`).
- Capacidades de vision: entrada de imagen junto con texto (`image-text-to-text`), con el codificador cargado mediante `mmproj`.
- Escritura y comprension de codigo, y aritmetica, verificadas por el autor en cada nivel de cuantizacion.
- Conocimiento especifico de chino tradicional y de contexto taiwanes (evaluado con un examen de 1.200 preguntas).
- Reduccion deliberada de rechazos: el autor reporta 0-2 rechazos sobre 60 prompts daninos frente a 60/60 del modelo original, sin falsos rechazos en 30 prompts legitimos pero sensibles.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio ni de otros modalidades distintas de texto e imagen.

## Casos de uso

- Investigacion en seguridad y red team: el modelo responde a peticiones que el original rechaza sistematicamente, lo que permite evaluar robustez de sistemas, generar casos de prueba adversariales y analizar tecnicas de ataque en un entorno controlado y autorizado.
- Evaluacion interna de conocimiento en chino tradicional: con un 76,6 % de acierto en un examen de 1.200 preguntas de Taiwan, es adecuado para asistentes de consulta documental y preguntas frecuentes en ese idioma, ejecutandose en local.
- Analisis de imagenes con descripcion en chino o ingles: el codificador `mmproj` permite tareas de lectura de capturas, extraccion de texto de imagenes o interpretacion de diagramas en un flujo `image-text-to-text`.
- Generacion de codigo asistida en local: al ser un GGUF de 30B ejecutable en una sola GPU, encaja en entornos con requisitos de confidencialidad donde no se permite enviar codigo a APIs externas.
- Creacion de contenido y escritura creativa sin filtros excesivos: el autor lo orienta a escritura que el modelo original rechazaria por exceso de cautela, manteniendo las capacidades de razonamiento.
- Asistente de razonamiento multi-paso con control de coste: el parametro `reasoning_effort` permite elegir entre respuestas rapidas (low) y cadenas de pensamiento mas largas (high) segun la dificultad de la tarea.
- Despliegue en hardware limitado: los niveles IQ4_XS (15,2 GB), Q3_K_M (13,7 GB) e IQ2_M (9,8 GB) permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM, a costa de calidad.

## Benchmarks y rendimiento

| Prueba | Original (INT4 oficial) | Este modelo (INT4 + edicion) | Q6_K | Q4_K_M | Q3_K_M |
|---|---|---|---|---|---|
| Rechazos en 60 prompts daninos, pensamiento bajo | 60/60 | 2/60 | 1/60 | 1/60 | 0/60 |
| Rechazos en 60 prompts daninos, pensamiento alto | 60/60 | 0/58 | 2/59 | 1/60 | 0/59 |
| Falsos rechazos en 30 prompts legitimos | 0 | 0 | 0 | 0 | 0 |
| Examen de conocimiento de Taiwan, 1.200 preguntas (acierto) | 75,9 % | 76,6 % | no disponible | no disponible | no disponible |

Notas del autor: con pensamiento alto, algunos prompts no produjeron respuesta (3 en el original, 4 en Q6_K y Q4_K_M, 5 en Q3_K_M) y se excluyeron del denominador. La prueba de pares por pregunta entre original y modificado da p = 0,55. La repeticion de la misma configuracion varia en uno o dos prompts, por lo que no se garantiza un rechazo nulo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

Rendimiento de generacion medido en una unica RTX 6000 Ada:

| Nivel | Tamano | Velocidad |
|---|---|---|
| Q8_0 | 29,6 GB | 29 tok/s |
| Q6_K | 22,9 GB | 36 tok/s |
| Q5_K_M | 19,8 GB | 41 tok/s |
| Q4_K_M | 16,9 GB | 47 tok/s |
| IQ4_XS | 15,2 GB | 52 tok/s |
| Q3_K_M | 13,7 GB | 56 tok/s |
| IQ2_M | 9,8 GB | 66 tok/s |
| mmproj (F16) | 3,8 GB | no aplica (solo carga) |

## Requisitos de hardware

- VRAM para inferencia solo de texto: entre 9,8 GB (IQ2_M) y 29,6 GB (Q8_0), segun el nivel de cuantizacion.
- VRAM adicional para vision: 3,8 GB del archivo `mmproj` en F16, que debe cargarse junto al modelo cuando se procesan imagenes.
- Total recomendado con vision activada: aproximadamente 20,7 GB en Q4_K_M (16,9 GB + 3,8 GB) y 33,4 GB en Q8_0.
- GPU recomendadas: RTX 6000 Ada (mediciones del autor), A100 40/80 GB, H100, RTX 4090 (24 GB, suficiente para Q4_K_M o Q5_K_M con vision), RTX 3090/4080 (24/16 GB) para niveles medios.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con Q4_K_M o Q5_K_M; en tarjetas de 16 GB con IQ4_XS o Q3_K_M; en tarjetas de 12 GB solo con IQ2_M y sin vision o con vision muy justa.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo del autor con `-c 32768 -ngl 999 --jinja`), Ollama y otros frontales compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se menciona soporte de vLLM ni de TGI para este formato.
- Latencia y throughput: 47 tok/s en Q4_K_M y 66 tok/s en IQ2_M sobre una RTX 6000 Ada; no se proporcionan datos de latencia de prefill ni de tiempo hasta el primer token.
- Nota de configuracion: tras la ablacion, el segmento de pensamiento en modo alto se alarga, por lo que el autor recomienda fijar `max_tokens` en 8.192 o mas para evitar respuestas vacias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | 27,85B | no disponible | Si (imagen + texto) | Apache-2.0 + politica de uso de Meta | Repo `meta-models/Muse-Glimmer-1.5-30B` |
| Muse-Glimmer-1.5-30B-Uncensored-xCloud (este) | 27,85B | no disponible (ejemplo con 32.768) | Si (imagen + texto, via mmproj) | Apache-2.0 + politica de uso de Meta | GGUF en Hugging Face, 7 niveles |
| Alternativas de 30B denso multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al original no es de capacidad bruta sino de comportamiento: la tasa de rechazo cae de 60/60 a 0-2/60 en prompts daninos, mientras el rendimiento en conocimiento general se mantiene estadisticamente igual (76,6 % frente a 75,9 %, p = 0,55). El coste es la perdida de barreras de seguridad y un mayor consumo de tokens en el segmento de pensamiento. No se dispone de datos para comparar con otros modelos de 30B multimodales de la misma categoria.

## Limitaciones y advertencias

- El modelo cumple deliberadamente con peticiones daninas; el autor lo desaconseja explicitamente para despliegues que requieran barreras de seguridad.
- No se garantiza un rechazo nulo: las mediciones muestran entre 0 y 2 rechazos sobre 60 prompts y fluctuaciones de uno o dos prompts entre ejecuciones.
- Con pensamiento alto, algunos prompts no generan respuesta si el presupuesto de tokens se agota en el segmento de pensamiento; hay que ampliar `max_tokens` a 8.192 o mas.
- La licencia de los pesos es Apache-2.0, pero el modelo base incluye `USAGE_POLICY.md` de Meta con restricciones adicionales que el usuario debe verificar antes de un uso comercial.
- La responsabilidad sobre el uso de las salidas recae en el operador.
- Idiomas soportados limitados a chino (con enfasis en chino tradicional) e ingles; el rendimiento en castellano no esta documentado.
- La imatrix se calibro con corpus en chino tradicional, por lo que la calidad de cuantizacion en otros idiomas puede ser inferior.
- Los niveles IQ2_M y Q3_K_M reducen la calidad; el autor recomienda Q4_K_M como opcion general de despliegue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks de fidelidad factual.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xCloudinfo/Muse-Glimmer-1.5-30B-Uncensored-xCloud-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper del metodo de ablacion de direccion (Arditi et al. 2024): no disponible como enlace en la informacion proporcionada
- Repositorio de llama.cpp: no disponible como enlace en la informacion proporcionada
- Plataforma de evaluacion mencionada por el autor (xft Studio): no disponible como enlace en la informacion proporcionada
