# siliconmind-co/gemma-4-31B-it-RTL-SDFT-run3

## Resumen

gemma-4-31B-it-RTL-SDFT-run3 es un fine-tuning del modelo google/gemma-4-31B-it desarrollado por siliconmind-co dentro de su programa de investigacion gemma4_rtl. El modelo esta especializado en la generacion de RTL (Verilog/SystemVerilog) a partir de especificaciones en lenguaje natural, una tarea central en el diseno de hardware digital. Se trata de un artefacto de investigacion, no de un modelo de produccion, segun declara el propio autor.

La tecnica de entrenamiento es la autodestilacion on-policy (SDFT, self-distillation fine-tuning): el estudiante genera sus propias completaciones y un profesor congelado, que es una copia del modelo base con un bloque privilegiado que contiene el RTL correcto, puntua esas completaciones. La perdida es la divergencia KL forward sobre todo el vocabulario en cada token de la completacion, incluyendo los tokens de razonamiento.

El checkpoint publicado corresponde a la epoca 3 de la run 3 (paso 291 de 291). Sobre 300 modulos de validacion nunca vistos, alcanza una tasa de acierto de 0,509 frente a 0,326 del base, una ganancia emparejada de +0,183 con intervalo de confianza del 95 % de [+0,143, +0,222]. En el benchmark CVDP, sin embargo, la mejora no se transfiere de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con modo de razonamiento (thinking) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el entrenamiento usa hasta 32.768 tokens de generacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (con license_link a los terminos de la licencia Gemma 4) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer decoder-only de 31.273 millones de parametros con capacidad de razonamiento explicito mediante etiquetas think. El fine-tuning se realizo con SDFT (self-distillation fine-tuning) sobre 3.104 prompts de especificacion a RTL procedentes de la linea "describe" del autor, con especificaciones escritas por un escritor de especificaciones con verificacion de afirmaciones y un ciclo de borrador/reconciliacion/reparacion, usando el RTL dorado como evaluador. Los prompts se reparten en tres niveles: 2.592 donde el profesor privilegiado supero al estudiante, 106 donde ambos resolvieron parcialmente y 406 donde ambos resolvieron (una quinta parte de ese nivel). Se reservaron 300 modulos de la misma distribucion para validacion.

El profesor es una copia congelada del modelo base que recibe, ademas de la especificacion, un bloque privilegiado con la implementacion correcta y una instruccion para razonar desde los requisitos. La perdida es la KL forward sobre todo el vocabulario en cada token de la completacion (incluido el razonamiento), calculada en fragmentos de 512 tokens. La receta: 3 epocas (291 pasos), 32 prompts por paso, 1 rollout por prompt, learning rate pico de 5e-6 con decaimiento coseno a cero y 10 pasos de calentamiento, gradient clip 1.0, bf16 con DeepSpeed ZeRO-3 y offload del optimizador a CPU, FlexAttention y muestreador vLLM colocado a temperatura 1.0, top_p 0.95, top_k 64 y 32.768 tokens maximos. La pila es TRL 1.18.0 con el entrenador SDFT experimental y la perdida fragmentada propia del autor.

## Capacidades

- Generacion de RTL en Verilog y SystemVerilog a partir de especificaciones en lenguaje natural, con evaluacion de equivalencia lockstep contra el RTL dorado bajo un estimulo con semilla.
- Razonamiento explicito (thinking mode) habilitado por defecto, con cadenas de razonamiento mas cortas que el base en la distribucion de entrenamiento (aproximadamente un tercio) y un 7 % mas largas en CVDP.
- Generacion de texto conversacional y respuesta a instrucciones heredadas del modelo base Gemma 4.
- Procesamiento de entrada multimodal imagen-texto segun los tags del repositorio (image-text-to-text), aunque no se detalla su uso en la model card.
- Uso en protocolos agenticos (CVDP agentic con extension de objetivo), con la salvedad de comportamiento descrita en limitaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de modulos RTL a partir de especificaciones: el modelo traduce descripciones funcionales en lenguaje natural a Verilog/SystemVerilog sintetizable, adecuado por su entrenamiento especifico en la tarea y su validacion con equivalencia lockstep contra implementaciones doradas.
- Asistencia en diseno de hardware digital: ayuda a ingenieros a redactar borradores de modulos, registros y maquinas de estados a partir de requisitos, reduciendo el tiempo de codificacion inicial.
- Generacion de testbenches y estimulos: aunque no se documenta explicitamente, su conocimiento de la sintaxis y semantica RTL permite producir estimulos de verificacion coherentes con el diseno generado.
- Prototipado rapido en flujos de FPGA/ASIC: util para explorar variantes de implementacion antes de la sintesis, con la ventaja de que el modelo ha aprendido idiomas de estilo concretos de los RTL dorados.
- Investigacion en destilacion on-policy: el checkpoint sirve como referencia reproducible de la tecnica SDFT aplicada a dominios de codificacion especializada, con receta y metricas documentadas.
- Evaluacion comparativa de modelos en CVDP: util como punto de comparacion para estudiar la transferencia de mejoras in-distribution a benchmarks estandar de generacion de RTL.
- Integracion en asistentes de codigo para EDA: puede incorporarse en entornos de edicion con plantilla de chat del modelo base y decodificacion configurada, siempre con supervision humana dado su caracter de artefacto de investigacion.

## Benchmarks y rendimiento

Held-out spec-to-RTL (300 modulos nunca entrenados, 5 muestras cada uno, equivalencia lockstep contra el dorado bajo estimulo con semilla, emparejado contra un remuestreo del base del mismo dia):

| Checkpoint | Tasa de acierto | Ganancia emparejada vs base 0,326 | IC 95 % |
|---|---|---|---|
| Epoca 1 | 0,469 | +0,143 | [+0,104, +0,180] |
| Epoca 2 | 0,497 | +0,171 | [+0,134, +0,208] |
| Epoca 3 (este) | 0,509 | +0,183 | [+0,143, +0,222] |

CVDP one-shot (arnes oficial Docker de NVIDIA, cid002 + cid003, 172 problemas, n=20, pass@k insesgado):

| Modelo | pass@1 | pass@5 | pass@10 | pass@20 |
|---|---|---|---|---|
| Este modelo (n=20) | 44,16 | 59,68 | 63,66 | 66,86 |
| Base gemma-4-31B-it, misma decodificacion (n=20) | 43,87 | 58,25 | 62,83 | 66,28 |
| Base agrupado n=30 | 43,76 | 58,22 | 62,39 | 65,48 |

Emparejado por problema contra el base agrupado: +0,40 en pass@1, IC 95 % [-2,33, +3,17], p de permutacion intra-problema = 0,53. La ganancia in-distribution no se transfiere a CVDP de forma estadisticamente significativa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se requiere al menos una GPU de 80 GB o varias GPU.
- Cuantizacion: no se publican pesos cuantizados (sin GGUF), por lo que el despliegue en consumer GPU no esta soportado de forma directa con los artefactos disponibles.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism. No cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta en bf16.
- Opciones de despliegue: transformers con la plantilla de chat del modelo base; vLLM es viable para el muestreador (el autor lo uso en entrenamiento) y TGI podria funcionar si soporta la arquitectura Gemma 4. llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. La decodificacion recomendada (temperatura 1.0, top_p 0.95, top_k 64, max_new_tokens 32.768) implica generaciones largas por la presencia de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-RTL-SDFT-run3 | 31,27 B | no disponible | RTL spec-to-code via SDFT | apache-2.0 (terminos Gemma 4) | Hugging Face, 170 descargas |
| google/gemma-4-31B-it (base) | 31,27 B | no disponible | Modelo generalista con thinking | terminos Gemma 4 | Hugging Face |
| Alternativas especializadas en RTL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara no apto para produccion.
- La mejora in-distribution (+0,183 en tasa de acierto) no se transfiere a CVDP: +0,40 pass@1 con IC que cruza cero y p = 0,53, es decir, sin significacion estadistica.
- Comportamiento agentico problematico: en el protocolo agentico de CVDP el modelo termina un turno con mensaje vacio justo despues de escribir un fichero en el 15 % de las sesiones (frente al 3 % del base), lo que un arnes agentico puede interpretar como respuesta final. La evaluacion estaba en curso en el momento de la publicacion.
- Impronta de estilo de los RTL dorados: directivas `timescale` en el 2 % de las respuestas (frente al 16 % del base) y declaraciones `input wire` mas frecuentes, lo que puede no coincidir con las convenciones del proyecto del usuario.
- Riesgo de alucinacion en RTL: aunque el modelo se evalua con equivalencia lockstep, no se documentan garantias de sintetizabilidad ni de correccion funcional fuera de la distribucion de entrenamiento.
- Idiomas soportados no documentados; la model card esta en ingles y no se especifica cobertura multilingue.
- Licencia: apache-2.0 en el repositorio pero con license_link a los terminos de la licencia Gemma 4, que pueden imponer restricciones adicionales al uso comercial; conviene revisar dichos terminos.
- Sin pesos cuantizados publicados, lo que limita el despliegue en hardware de gama media.
- Datos de contaminacion: el autor declara que no se usaron problemas de benchmark para entrenar (politica de contaminacion: ninguno filtrado, e203 como familia de control).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siliconmind-co/gemma-4-31B-it-RTL-SDFT-run3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Terminos de la licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio TRL (entrenador SDFT experimental): https://github.com/huggingface/trl
- DeepSpeed ZeRO-3: https://www.deepspeed.ai/
- vLLM: https://github.com/vllm-project/vllm
- FlexAttention: https://pytorch.org/blog/flexattention/
