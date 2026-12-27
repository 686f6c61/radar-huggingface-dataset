# sliedes/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3.5-4B, publicada por el usuario sliedes para su uso con llama.cpp. El modelo original pertenece a la familia Qwen3.5 de Alibaba y cuenta con 4.326.350.848 parametros en pesos completos. La propuesta de este repositorio no es entrenar ni ajustar el modelo, sino producir ficheros cuantizados que preserven mejor el comportamiento del modelo original que las alternativas disponibles en el ecosistema.

La relevancia del repositorio reside en su enfoque metodologico: el autor mide la divergencia KL respecto al modelo original en BF16 y reporta reducciones del 35-49% frente a las cuantizaciones generadas por la herramienta actual de llama.cpp, y del 55-75% frente a los ficheros de Unsloth, a igualdad de tamano. Se publican dos variantes, Q4 y Q3, con pesos por capa de 5,53 y 4,52 bits respectivamente, calibradas con imatrix.

El prompt de ejemplo del autor invoca el modo de razonamiento activado por defecto y menciona capacidades de conversacion, razonamiento y llamada a herramientas. El modelo es de tipo conversacional y esta etiquetado como compatible con endpoints en el Hub. No se ha reportado ninguna descarga ni interaccion en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL y Q3_K_XL (formato GGUF, cuantizacion dinamica D con imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes llama.cpp); modelo base en safetensors en Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

Los datos disponibles no describen la arquitectura del modelo base Qwen3.5-4B: no se especifica si es transformer denso, MoE, hibrido o SSM, ni la composicion del dataset de entrenamiento, el numero de tokens vistos o la existencia de etapas de RLHF/DPO. El modelo base se distribuye bajo licencia Apache 2.0 y viene acompanado de una plantilla de chat propia que gestiona el modo de razonamiento (etiquetas think) y que rechaza un segundo mensaje de sistema.

En lo relativo a la cuantizacion, la aportacion del repositorio es el metodo: cada tensor recibe su propio tipo de cuantizacion ("D" de dynamic) con calibracion imatrix, y se evalua la divergencia KL respecto al modelo BF16 en varias distribuciones: texto web en cinco idiomas junto a codigo y matematicas, respuestas de chat propias con razonamiento activado y desactivado, respuestas a prompts de programacion a nivel de repositorio (600 prompts de 17 repositorios) y transcripciones de agentes generadas por otros modelos. La reduccion de KL respecto a la herramienta de llama.cpp se situa entre el 35% y el 49% y frente a Unsloth entre el 55% y el 75%. En valores absolutos, el KL del fichero Q4 en texto web es 0,0086 nats por token, frente a 0,0137 de llama.cpp y 0,0199 de Unsloth (mayo). El autor advierte de que parte de la ventaja frente a Unsloth se debe a que sus ficheros emplean una version anterior del metodo Dynamic 2.0.

Los ficheros incluyen la capa extra de prediccion (MTP, multi-token prediction) del modelo original. El autor senala que la carga, el chat y la llamada a herramientas se verificaron en llama.cpp b9180 y 1.1.0, pero que la escritura con la capa MTP mediante decodificacion especulativa no se ha probado.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia.
- Razonamiento con modo thinking activado por defecto; se desactiva con `--reasoning off` en llama-server o con `"chat_template_kwargs": {"enable_thinking": false}` por peticion.
- Generacion de codigo, evaluada en el repositorio con 600 prompts de 17 repositorios y respuestas de agentes.
- Matematicas, incluida en las distribuciones de calibracion y evaluacion.
- Llamada a herramientas (tool calling), verificada en servidor llama.cpp.
- Uso en transcripciones de agentes generadas por otros modelos, segun la evaluacion reportada.
- Capacidad multilingue no documentada de forma explicita; el autor menciona texto web en cinco idiomas en su evaluacion de KL, sin especificar cuales.
- Solo texto: no se distribuye fichero mmproj ni se han probado imagenes.
- Compatible con endpoints del Hub, segun la etiqueta del repositorio.

## Casos de uso

- Ejecucion local de un asistente conversacional de 4B parametros en RTX 4090: el fichero Q4 (2,991 GB) permite generar unos 219 tokens/s, lo que lo hace apto para uso interactivo en escritorio con llama-server.
- Integracion en aplicaciones con requisitos de recursos moderados: el Q3 (2,529 GB) se dirige a entornos donde 0,46 GB de ahorro frente al Q4 son determinantes y la perdida de fidelidad respecto al modelo original es aceptable.
- Agentes de linea de comandos: el repositorio verifica tool calling y evalua sesiones de agente en texto plano, incluyendo la tendencia a cortar turnos sin emitir el siguiente comando (el autor reporta 0 incidencias en 480 turnos por fichero).
- Asistencia de programacion: la evaluacion del Q4 y Q3 cubre respuestas a prompts de repositorio y comprobacion de coincidencia en los primeros 32 tokens con el modelo original.
- Entornos con razonamiento controlado: el modo thinking activado por defecto se puede desactivar por peticion, lo que permite alternar entre generacion rapida y generacion razonada sin cambiar de modelo.
- Despliegue en llama.cpp puro: los ficheros son GGUF estandar para llama.cpp sin parches, con carga verificada en b9180 y 1.1.0, lo que simplifica la integracion en pipelines que fijen esa version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni puntuaciones de tareas). El autor mide fidelidad a la distribucion del modelo original y velocidad de inferencia, no acierto en tareas.

Divergencia KL del Q4 respecto al original (BF16), en nats por token, sobre texto web en cinco idiomas mas codigo y matematicas:

| Fichero | KL (nats/token) |
|---|---|
| Este repositorio | 0,0086 |
| Herramienta de llama.cpp | 0,0137 |
| Unsloth (mayo) | 0,0199 |

Ratios de KL frente a otros ficheros (ratio = este repositorio / otro fichero; menor que 1 significa mas fiel), por nivel y distribucion:

| Distribucion | Q4 frente a llama.cpp | Q4 frente a Unsloth mayo | Q3 frente a llama.cpp | Q3 frente a Unsloth mayo |
|---|---|---|---|---|
| Texto web, codigo y matematicas | 0,63 | 0,434 | 0,65 | 0,331 |
| Respuestas de chat propias, thinking on | 0,56 | 0,319 | 0,60 | 0,247 |
| Respuestas de chat propias, thinking off | 0,59 | 0,333 | 0,64 | 0,276 |
| Respuestas de codigo, thinking off | 0,51 | 0,310 | no disponible | 0,279 |

Coincidencia de los primeros 32 tokens con el original en 700 prompts de codigo y documentos largos (solo Q3):

| Modo | Este repositorio | Unsloth (mayo) | Diferencia (puntos) |
|---|---|---|---|
| Thinking off | 17,7% | 4,0% | +13,7 |
| Thinking on | 30,6% | 10,4% | +20,1 |

Velocidad de generacion reportada: 219 tokens/s (Q4) y 246 tokens/s (Q3) en RTX 4090; la lectura de prompts del Q4 y del Q3 respecto a Unsloth es de 4-5% mas lenta y 7% mas rapida respectivamente.

## Requisitos de hardware

- VRAM: el Q4 ocupa 2,991 GB en disco y el Q3 2,529 GB; el espacio adicional en memoria depende del contexto configurado. El ejemplo del autor usa `-c 16384`, que incrementa de forma apreciable el consumo frente a pesos sin contexto.
- GPU de referencia: RTX 4090, con 219 tokens/s para Q4 y 246 tokens/s para Q3. No se han publicado medidas en A100, H100 ni RTX 3090.
- Cabe holgadamente en GPUs de consumo con 6 GB o mas de VRAM si el contexto es moderado; para 16.384 tokens se requiere mas margen.
- Despliegue: llama.cpp (llama-server o llama-cli) en versiones b9180 o 1.1.0 verificadas; el autor no ha probado versiones anteriores. Tambien admite GGUF de otros motores como Ollama o TGI en la medida en que soporten el formato GGUF y la plantilla del modelo.
- Latencia y throughput: no se reporta latencia de primer token ni velocidad de prompt decoding en cifras absolutas; solo las variaciones porcentuales indicadas en la seccion anterior.
- No se ha probado la decodificacion especulativa con la capa MTP (`--spec-type draft-mtp`).

## Comparativa con modelos similares

| Criterio | Este repositorio (Q4 y Q3) | Herramienta de llama.cpp (`--target-size`) | Unsloth Qwen3.5-4B-GGUF / MTP-GGUF |
|---|---|---|---|
| Parametros del modelo base | 4.326.350.848 | 4.326.350.848 | 4.326.350.848 |
| Contexto | no disponible | no disponible | no disponible |
| Fidelidad KL (Q4, web text) | 0,0086 nats/token | 0,0137 | 0,0199 (mayo) |
| Fidelidad KL (Q3, web text) | 0,0208 | 0,0320 | 0,0628 (mayo) |
| Bits por peso en capas (Q4) | 5,53 | 5,34 | 5,34 |
| Tamano Q4 / Q3 | 2,991 GB / 2,529 GB | 2,991 GB / 2,529 GB | 2,991 GB / 2,529 GB (mayo) |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible en la informacion |
| Metodo | Cuantizacion dinamica D con imatrix | `llama-quantize --target-size` | Dynamic 2.0 |
| Incluye MTP | si (carga verificada, generacion no probada) | no disponible | si (revision de mayo) |

El autor aclara que sus ficheros con el metodo de llama.cpp a igual tamano (11 kB mayores en Q4 y 3 kB en Q3) ya alcanzan ratios de KL de 0,69 y 0,51 frente a Unsloth (mayo), por lo que parte de la ventaja de su repositorio es atribuible a compararse con ficheros de una version anterior del metodo de Unsloth.

## Limitaciones y advertencias

- Solo texto: no hay fichero de vision (mmproj) y no se han probado imagenes con estas cuantizaciones.
- Plantilla de chat restrictiva: la plantilla original del modelo rechaza un segundo mensaje de sistema; los clientes que lo envien deben sustituirla con `--chat-template-file`.
- El modo de razonamiento esta activado por defecto, lo que incrementa la longitud de las respuestas y el consumo de contexto si no se desactiva explicitamente.
- La decodificacion especulativa con MTP no ha sido probada por el autor, aunque la carga del modelo si.
- Las versiones de llama.cpp anteriores a b9180 o 1.1.0 no se han verificado.
- Las metricas publicadas miden fidelidad distribucional al original, no calidad en tareas; no permiten comparar el rendimiento del modelo frente a otras alternativas en benchmarks estandar.
- Puede manifestar sesgos y alucinaciones heredadas del modelo base Qwen3.5-4B; no se incluye informacion especifica sobre mitigaciones.
- Licencia Apache 2.0: sin restricciones conocidas de uso comercial, siempre que se cumplan los terminos de la licencia.
- Aviso operativo: el autor indica que la cuantizacion puede alterar la tendencia a terminar turnos sin emitir el comando siguiente en sesiones de agente; en su prueba reporta 0 casos en 480 turnos por fichero y 1 caso en la herramienta de llama.cpp y Unsloth (mayo) en Q3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
- Documento de metodo: METHOD.md en el repositorio del autor (ruta relativa al propio repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Cuantizaciones de referencia de Unsloth con MTP: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Informe tecnico e implementacion prometidos por el autor: no disponibles todavia en el momento de redactar esta ficha
