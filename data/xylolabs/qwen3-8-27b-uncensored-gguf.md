# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Xylolabs. El cambio principal respecto al modelo original es la eliminación de la dirección de rechazo ("refusal direction") de los pesos, una técnica de abliteración que reduce la tasa de negativas del modelo ante peticiones que el original declina. El resultado se distribuye en cinco niveles de cuantización para llama.cpp, con los proyectores de visión correspondientes, lo que permite ejecutar un modelo multimodal de 27.320 millones de parámetros en hardware de consumo.

El modelo conserva la arquitectura y capacidades del Qwen3.8-27B original, incluyendo entrada de imagen y texto (pipeline image-text-to-text), modo de razonamiento configurable mediante etiquetas think y una ventana de contexto que la model card escala hasta 256K tokens según el hardware. Los pesos se ofrecen en Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M, con matrices de importancia (imatrix) para las cuantizaciones de menor precisión.

Su relevancia práctica es doble: por un lado, permite desplegar localmente un modelo de 27B con visión en GPUs de 24 GB; por otro, ofrece una variante sin los filtros de rechazo del modelo base, lo que interesa a quienes investigan comportamiento de modelos, generación creativa sin restricciones o evaluación de sesgos. La licencia Apache 2.0 del modelo base se mantiene, aunque el autor declara haber modificado los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-27B (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware de la model card; 32K en GPUs de 24-32 GB, 128K en 48 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj separados para vision e imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del Qwen3.8-27B original en la documentacion proporcionada: la model card del derivado solo describe el proceso de modificacion. Se sabe que es un transformer multimodal de 27.320 millones de parametros con capacidad de entrada de imagen y texto, y que el modelo base es un finetune de Qwen/Qwen3.8-27B. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es la abliteracion: se elimina de los pesos la direccion de rechazo, de modo que el modelo responde a muchas peticiones que el original declina. Posteriormente los pesos se convierten a GGUF y se cuantizan usando una matriz de importancia (`Qwen3.8-27B-Uncensored.imatrix`, 27,30 MB) para los niveles de cuantizacion. La model card incluye mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 del propio modelo modificado, lo que permite evaluar la perdida de fidelidad de cada cuantizacion (por ejemplo, Q4_K_M alcanza 95,127% de top-1 en WikiText-2 y 97,379% en chat).

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante los proyectores `mmproj` en F16 o Q8_0.
- Modo de razonamiento activable o desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`, heredado del modelo base.
- Respuestas reducidas en rechazos: cubre peticiones que el modelo original declina.
- Capacidades multilingues limitadas a ingles y coreano segun la declaracion de la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas de forma especifica para este derivado.

## Casos de uso

- Despliegue local en GPU de consumo: con Q4_K_M (16,564 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite ejecutar un modelo de 27B con vision en un equipo de escritorio.
- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo abliterado frente al Qwen3.8-27B original permite estudiar como se distribuye la direccion de rechazo en los pesos y que comportamientos cambian.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas que el modelo base suele rechazar, usando el modo sin razonamiento para respuestas directas.
- Asistencia multimodal en local: descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados usando los proyectores mmproj, sin enviar datos a servicios externos.
- Procesamiento de contexto largo en servidor: con Q8_0 (29,047 GB) en una H100 de 80 GB se alcanzan 256K de contexto, util para analisis de documentacion extensa o audiolibros transcritos.
- Prototipado de pipelines con llama.cpp: la disponibilidad de cinco cuantizaciones con metricas KL y top-1 publicadas permite elegir el equilibrio precision/memoria adecuado para cada etapa de desarrollo.
- Evaluacion de sesgos y seguridad: el modelo sirve como caso de estudio de que ocurre cuando se elimina el rechazo sin reentrenamiento adicional, util para auditorias de seguridad en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion frente a los pesos BF16 del propio modelo modificado:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,5 GB (Q3_K_M), 15,3 GB (IQ4_XS), 16,6 GB (Q4_K_M), 22,4 GB (Q6_K) y 29,0 GB (Q8_0), mas 0,6-0,9 GB del proyector de vision.
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K; RTX 6000 Ada o 2 x 24 GB con Q8_0 y 128K; H100, H200, B200, B300, RTX PRO 6000 Blackwell, DGX Spark o Mac Studio M5 Max/Ultra con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con las cuantizaciones Q4_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`. No se mencionan otros runners en la model card, aunque el formato GGUF es compatible con otros motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Xylolabs Qwen3.8-27B-Uncensored-GGUF | 27,32B | Hasta 256K segun hardware | Si (mmproj) | Apache 2.0 | GGUF cuantizado | Abliterado; 5 niveles de cuantizacion |
| Qwen/Qwen3.8-27B (base) | 27,32B | no disponible en la informacion | Si (pipeline image-text-to-text) | Apache 2.0 | Safetensors | Modelo original con rechazos intactos |
| Otras alternativas de 27B con vision | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de los pesos, lo que reduce las negativas del modelo pero tambien puede degradar su comportamiento en tareas que requieren matices de seguridad; no hay evaluacion de capacidades frente al modelo base en la model card (seccion pendiente).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas para este derivado.
- Idiomas declarados: solo ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara haber modificado los pesos; conviene revisar el fichero `NOTICE` del repositorio antes de redistribuir.
- El contenido generado sin filtros de rechazo puede ser inapropiado, ofensivo o danino; el despliegue en produccion requiere moderacion externa.
- Requiere una version concreta o posterior de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden no cargar los ficheros correctamente.
- El contexto maximo de 256K depende del hardware y de la cuantizacion; en GPUs de 24 GB se limita a 32K.
- La model card enlaza a rutas del usuario `hletrd` en las insignias y las imagenes, lo que sugiere que el repositorio puede ser un espejo o una publicacion derivada; verificar la procedencia antes de confiar en los datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md (ruta indicada en la model card)
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE (ruta indicada en la model card)
