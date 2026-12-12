# webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-8B-A1.3B-GGUF es la distribucion en formato GGUF del modelo WebBrain-LingLoop-8B-A1.3B, un transformer con bucle de profundidad desarrollado por webbrain-one. Se trata de una adaptacion del modelo base Ling-3.0-tiny que repite las capas centrales dos veces con pesos compartidos, anadiendo un adaptador de atencion de profundidad entre pasadas. El resultado es un modelo de 7.906.024.864 parametros totales con solo 1.300 millones activos por token, lo que lo situa en la categoria de MoE disperso de bajo coste computacional.

La relevancia de esta publicacion radica en su enfoque practico: distribuye cinco builds GGUF cuantizados, desde 4,34 GB hasta 15,85 GB, con un conjunto de evaluacion de 700 casos ejecutado en una RTX 5090. El autor reporta que el build Q4_K_M con cabeza de salida BF16 obtiene el mejor promedio en ocho suites (57,51%) y 59,38% en BFCL de tool calling, superando a un modelo de 27B en cuantizacion ternaria en la misma comparativa.

El modelo esta pensado para ejecucion local en llama.cpp mediante un runtime parcheado (LingLoop Engine), ya que requiere soporte especifico de la arquitectura `bailingmoe3_loop`. Los comandos genericos de llama.cpp u Ollama no cargan estos ficheros. La licencia y los idiomas soportados no se declaran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de profundidad (looped transformer), base BailingMoE3 con atencion KDA + MLA |
| Parametros totales | 7.906.024.864 (~7,9B) |
| Parametros activos | ~1,3B (segun denominacion A1.3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M, Q4_K_M con cabeza BF16, IQ4_XS mixto con BF16 out, IQ3_M mixto con BF16 out |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 43,2 GB |
| Modelo base | webbrain-one/WebBrain-LingLoop-8B-A1.3B |
| Descargas | 11.644 |
| Likes | 20 |

## Arquitectura y entrenamiento

La arquitectura parte de Ling-3.0-tiny y aplica un esquema de bucle de profundidad. Las capas 0 a 3 (prelude) y 20 a 23 (coda) se ejecutan una sola vez. Las capas 4 a 19 (core) se ejecutan dos veces con pesos compartidos: la primera pasada ocupa los slots fisicos 4 a 19 y la segunda los slots virtuales 24 a 39. Entre ambas pasadas actua un adaptador de atencion de profundidad de 12,63M parametros con puertas de rango 64 que transmite informacion entre pasadas. Cada pasada mantiene su propio estado recurrente KDA y su propia cache KV de MLA, lo que implica que el coste de memoria de contexto se duplica respecto a un transformer convencional de la misma profundidad.

La cuantizacion GGUF es selectiva: los tensores del lector de bucle y de las puertas se mantienen en FP32, y solo se cuantizan los pesos base congelados. El autor no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica principal es el bucle de profundidad con pesos compartidos, que incrementa la profundidad efectiva sin aumentar el numero de parametros, combinado con un adaptador de paso cruzado que modula la informacion entre las dos pasadas.

## Capacidades

- Generacion de texto conversacional y completado de prompts en modo single-turn mediante `--single-turn` y la plantilla de chat de Ling.
- Tool calling y function calling: evaluado con BFCL, con 61,25% de media desde safetensors y 59,38% en el build Q4_K_M.
- Razonamiento multi-paso y uso de agentes: el conjunto de evaluacion incluye suites de agente y MiniWoB++ con observaciones de DOM textual.
- Aritmetica basica verificada: el autor reporta que una completion BF16 con el prompt "17 times 23" devuelve 391.
- Cadena de pensamiento breve: la model card advierte que la ruta de chat puede anadir un razonamiento corto antes de la respuesta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de navegador web: el modelo forma parte del ecosistema WebBrain, un agente de navegador open source, y su evaluacion en MiniWoB++ con DOM textual sugiere uso directo en automatizacion de tareas de navegador con observaciones estructuradas.
- Tool calling en asistentes locales: con 59,38% en BFCL en el build Q4_K_M de 5,62 GB, es adecuado para asistentes que invocan funciones en entornos con recursos limitados, como un portatil con GPU consumer.
- Automatizacion de tareas de oficina: el soporte de function calling y la ventana de contexto (no declarada) permiten encadenar llamadas a APIs de calendario, correo o ficheros en flujos multi-paso.
- Prototipado de agentes en Apple Silicon: existe un build MLX de 4 bits publicado por el mismo autor, pensado para desarrollo local en Mac.
- Evaluacion de arquitecturas con bucle de profundidad: util para investigadores que quieran medir el efecto del bucle y del adaptador de paso cruzado frente a un transformer plano del mismo tamano, usando el runtime LingLoop Engine.
- Despliegue en GPU consumer: el build IQ3_M de 4,34 GB cabe en GPUs con 6-8 GB de VRAM, lo que permite ejecucion local en tarjetas de gama media para tareas de chat y tool calling sencillo.
- Sustitucion de modelos mayores en entornos con restricciones de memoria: el autor compara el build Q4_K_M con un modelo de 27B en cuantizacion ternaria y reporta mejor BFCL e IFEval estricto, lo que lo hace candidato para entornos donde no cabe un modelo mayor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de 700 casos en una RTX 5090. El promedio de ocho suites pondera igual cada suite no visual; BFCL pondera igual single-turn (80 casos) y multi-turn (20 casos).

| Build | Tamano | Promedio ocho suites | BFCL |
|---|---:|---:|---:|
| Q4_K_M BF16 out | 5,13 GB | 57,51% | 59,38% |
| Q4_K_M | 5,62 GB | 57,00% | 59,38% |
| IQ3_M mixed BF16 out | 4,34 GB | 55,66% | 57,50% |
| BF16 | 15,85 GB | 54,31% | 52,50% |
| IQ4_XS mixed BF16 out | 4,95 GB | 53,65% | 58,12% |

Comparativa de tool calling (BFCL, media):

| Modelo | BFCL medio |
|---|---:|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny (base) | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

Comparativa a tamano similar:

| Metrica | WebBrain-LingLoop Q4_K_M (5,62 GB) | Ternary Bonsai 2.5 27B PTQ1_0 (5,99 GB) |
|---|---:|---:|
| BFCL | 59,38% | 57,50% |
| IFEval estricto | 77/120 | 73/120 |

Comprobaciones adicionales reportadas: `test-llama-archs -a loop` con 3 de 3 variantes de bucle superadas; perplejidad en un prompt de paridad de 58 tokens de 4,326 para el modelo Python con bucle (el dato del modelo GGUF equivalente queda truncado en la model card). No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: entre 4,5 GB y 6 GB para los builds de 4,34-5,62 GB con overhead de contexto; en torno a 8 GB para Q6_K (7,32 GB); 16-18 GB para BF16 (15,85 GB).
- GPU recomendadas: RTX 5090 para las evaluaciones publicadas; cualquier GPU con 8 GB o mas para Q4_K_M; GPUs con 6 GB para IQ3_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M; el build IQ3_M apunta a 6 GB. Existe build MLX 4-bit para Apple Silicon.
- Opciones de despliegue: exclusivamente llama.cpp parcheado mediante LingLoop Engine (Linux CUDA o Apple Silicon). Los comandos genericos de llama.cpp y Ollama no cargan la arquitectura `bailingmoe3_loop`.
- Latencia y throughput: no disponibles. El coste computacional efectivo es de ~1,3B parametros activos, pero el bucle duplica la ejecucion de las capas 4 a 19 y mantiene dos caches KV (KDA y MLA), lo que incrementa el uso de memoria de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL | Licencia | Formato |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B | 7,9B totales, ~1,3B activos | no disponible | 61,25% | no disponible | GGUF, safetensors, MLX |
| Qwen3.6-35B-A3B | 35B totales, 3B activos | no disponible | 53,13% | no disponible en la informacion | no disponible |
| Qwen3.8-27B | 27B | no disponible | 67,50% | no disponible en la informacion | no disponible |
| Ling-3.0-tiny | no disponible | no disponible | 50,63% | no disponible | no disponible |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27B | no disponible | 57,50% | no disponible en la informacion | GGUF ternario |

## Limitaciones y advertencias

- Requiere un runtime parcheado especifico (LingLoop Engine). No funciona con llama.cpp generico ni con Ollama, lo que limita el despliegue estandar y complica el mantenimiento.
- La licencia no esta declarada en la informacion disponible; no se puede confirmar el uso comercial sin consultar el repositorio del autor.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles es incierto.
- La longitud de contexto no esta publicada, y el bucle de profundidad mantiene dos estados (KDA y MLA) por pasada, lo que puede encarecer el contexto largo en memoria.
- Riesgo de alucinacion no cuantificado: no se publican resultados en MMLU, GSM8K ni HumanEval, solo en BFCL, IFEval y suites de agente.
- Los benchmarks proceden del propio autor y se ejecutaron en una unica RTX 5090 con 700 casos; no hay replicacion independiente.
- El modelo base Ling-3.0-tiny obtiene 50,63% en BFCL, por lo que la ganancia del bucle es de 10,63 puntos; el margen frente a modelos mayores sigue siendo de 6,25 puntos en el caso de Qwen3.8-27B.
- Existe una version mas reciente (LingLoop-2 GGUF) publicada por el mismo autor, lo que sugiere que esta ficha corresponde a una iteracion que puede quedar obsoleta.
- El prompt de chat puede insertar una cadena de pensamiento breve no controlada por el usuario, lo que afecta a la reproducibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Version mas reciente: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF
- Build MLX 4-bit: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit
- Version vision: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF
- Runtime LingLoop Engine: https://github.com/esokullu/lingloop-engine#run
- WebBrain (agente de navegador): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- Modelo comparado Ternary Bonsai 2.5 27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
