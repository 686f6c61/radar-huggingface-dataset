# rubixhacker/nanbeige4.3-3b-loom

## Resumen

Nanbeige4.3-3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar Nanbeige/Nanbeige4.3-3B-GGUF, en su cuantizacion Q4_K_M. Lo publica el usuario rubixhacker y no aporta pesos nuevos: su valor esta en empaquetar el modelo base de 3.000 millones de parametros para que se ejecute de forma optimizada sobre las GPU integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB), mediante el runtime loom-serve del ecosistema HRX/Loom.

El modelo subyacente, Nanbeige4.3-3B, es un transformer denso de 3B parametros desarrollado por Nanbeige, con soporte de modo de razonamiento opcional (etiquetas think) que puede activarse o desactivarse por peticion mediante `chat_template_kwargs`. Este paquete concreto resuelve el problema de servir ese modelo con buen rendimiento en hardware AMD consumer y profesional sin CUDA, algo historicamente complicado en el ecosistema ROCm.

La relevancia actual del artefacto es fundamentalmente de ingenieria de inferencia: la model card documenta mediciones frente a llama.cpp ROCm (build b1384) sobre el mismo GGUF y la misma maquina, con ganancias de hasta +117 % en decodificacion a 32k de contexto en Strix Halo y un 94 % del roofline de memoria en decodificacion de prompt corto. No se trata, por tanto, de un fine-tune ni de un modelo nuevo, sino de un envoltorio de despliegue con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nanbeige4.3-3B); paquete de despliegue Loom sobre GGUF Q4_K_M |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 32k tokens medidos en los benchmarks del paquete (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base: no disponibles en esta ficha |
| Idiomas soportados | no disponible (la model card del paquete no los detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json`; checkpoint original en GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | loom-serve (hrx-loom 0.3.0, hrx-system e2c41a7); tambien via Lemonade |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3B parametros de Nanbeige, servido aqui en cuantizacion Q4_K_M sin modificaciones. El paquete Loom no altera los pesos: genera dos presets de ejecucion (`chat` para Strix Halo y `chat-r9700` para la R9700) y una tarjeta `model.json` que describen como cargar y servir el GGUF en el runtime. La generacion se realizo con el flujo de trabajo loom-skills.

A nivel de inferencia, el paquete activa dos opciones relevantes: `completion_spin_ns=4294967295`, que habilita espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo en la GPU), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica. Las mediciones de rendimiento de la model card se tomaron con esta configuracion. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con la API `/v1/chat/completions` de loom-serve.
- Modo de razonamiento opcional controlable por peticion mediante `enable_thinking` (etiquetas think); por defecto la model card lo muestra desactivado.
- Servicio compatible con la interfaz OpenAI de chat completions, lo que facilita integrarlo en clientes y frameworks existentes.
- Ejecucion en GPU AMD via ROCm a traves de loom-serve, sin necesidad de CUDA.
- Soporte de multiples peticiones concurrentes (medido con 4 streams en paralelo).
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con Strix Halo: el paquete permite servir un chatbot de 3B parametros con 49,5 tok/s de decodificacion en prompt corto, suficiente para interaccion en tiempo real sin depender de la nube.
- Procesamiento de documentos largos en local: con 801 tok/s de prefill a 32k tokens y 19,3 tok/s de decodificacion en ese mismo contexto, es adecuado para resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en una sola pasada.
- Despliegue en servidores con Radeon AI PRO R9700: los 124,1 tok/s de decodificacion y 6.139 tok/s de prefill a 1k permiten atender cargas de trabajo de varios usuarios sobre una GPU profesional de 32 GB.
- Prototipado de agentes y pipelines de razonamiento: el modo thinking activable por peticion permite alternar entre respuestas rapidas y cadenas de razonamiento mas elaboradas segun la tarea, sin cambiar de modelo.
- Evaluacion comparativa de runtimes de inferencia AMD: al incluir mediciones frente a llama.cpp ROCm con la misma maquina y los mismos prompts, sirve como referencia reproducible para decidir el stack de serving en hardware AMD.
- Integracion en herramientas de escritorio via Lemonade: el comando `lemonade pull rubixhacker/nanbeige4.3-3b-loom` permite incorporar el modelo a aplicaciones locales con una sola orden, util para asistentes de codigo o edicion de texto sin conexion.
- Bancheo de throughput concurrente: con 177,6 tok/s agregados en 4 streams en Strix Halo y 447,3 tok/s en la R9700, es viable para entornos de evaluacion con varios usuarios simultaneos.

## Benchmarks y rendimiento

Rendimiento medido del runtime Loom frente a llama.cpp ROCm b1384, mismo GGUF y misma maquina (mediana de 2 sesiones, 2026-12-10):

Strix Halo (gfx1151, Ryzen AI Max+ 395, perfil de energia por defecto):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 49,5 | +9 % | 94 % |
| Decodificacion tok/s, contexto 2k | 42,7 | +17 % | 88 % |
| Decodificacion tok/s, contexto 32k | 19,3 | +117 % | 85 % |
| Prefill tok/s, documento 1k | 2.014,3 | +50 % | 60 % |
| Prefill tok/s, documento 2k | 1.957,6 | +48 % | 61 % |
| Prefill tok/s, documento 8k | 1.506,9 | +47 % | 58 % |
| Prefill tok/s, documento 16k | 1.057,0 | +40 % | 51 % |
| Prefill tok/s, documento 32k | 801,1 | +62 % | 55 % |
| 4 streams, decodificacion agregada tok/s | 177,6 | +25 % | 88 % |

Radeon AI PRO R9700 (gfx1201, 32 GB, perfil de energia por defecto):

| Metrica | Loom | % del roofline |
|---|---|---|
| Decodificacion tok/s, prompt corto | 124,1 | 88 % |
| Decodificacion tok/s, contexto 2k | 110,2 | 84 % |
| Decodificacion tok/s, contexto 32k | 52,2 | 86 % |
| Prefill tok/s, documento 1k | 6.139,5 | 38 % |
| Prefill tok/s, documento 2k | 6.013,3 | 38 % |
| Prefill tok/s, documento 8k | 5.016,4 | 40 % |
| Prefill tok/s, documento 16k | 3.799,8 | 38 % |
| Prefill tok/s, documento 32k | 2.450,0 | 34 % |
| 4 streams, decodificacion agregada tok/s | 447,3 | 82 % |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden exclusivamente rendimiento de inferencia.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) o AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 3B parametros ocupa del orden de 2 GB, pero la model card no publica el consumo exacto del pool reservado con `--pool_backing=fixed`.
- GPU consumer: el paquete esta orientado a GPU AMD con ROCm; no se documenta compatibilidad con GPU NVIDIA ni con graficas consumer AMD distintas de las citadas.
- Despliegue: loom-serve (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull rubixhacker/nanbeige4.3-3b-loom`). Soporte de vLLM, llama.cpp, Ollama o TGI para este paquete: no disponible.
- Throughput: 49,5 tok/s de decodificacion en Strix Halo y 124,1 tok/s en la R9700 con prompt corto; el prefill cae a 801,1 y 2.450,0 tok/s respectivamente a 32k de contexto.
- Nota de rendimiento: las cifras se obtuvieron con espera activa (`completion_spin_ns=4294967295`), que incrementa el uso de CPU durante la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Enfoque |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-loom (este paquete) | 3B denso | hasta 32k medidos | GGUF Q4_K_M + Loom, GPU AMD | MIT | Serving optimizado en Strix Halo y R9700 |
| Nanbeige/Nanbeige4.3-3B-GGUF (base) | 3B denso | no disponible | GGUF, cualquier runtime compatible (llama.cpp, etc.) | no disponible en esta ficha | Checkpoint original sin empaquetar |
| llama.cpp ROCm b1384 sobre el mismo GGUF | 3B denso | 38k configurado en el benchmark | GGUF, llama.cpp | no disponible | Runtime generico; referencia de comparacion en la model card |

No se dispone de datos de benchmarks de calidad ni de otros modelos de 3B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos nuevos ni mejoras de calidad: hereda integramente el comportamiento, los sesgos y el riesgo de alucinacion del modelo base Nanbeige4.3-3B, sobre el que no se aporta documentacion en esta ficha.
- Compatibilidad de hardware muy restringida: solo se documentan Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantia de funcionamiento en otras GPU AMD, NVIDIA o CPU.
- El rendimiento medido depende de la espera activa de GPU, que consume CPU de forma continua durante la inferencia y puede interferir con otras cargas en la misma maquina.
- El preset reserva el pool de memoria por adelantado (`--pool_backing=fixed`), lo que puede impedir compartir la GPU con otros procesos.
- Los benchmarks comparan contra una unica build de llama.cpp (b1384) con argumentos de servidor concretos y sin barrido de ajustes; los margenes no deben extrapolarse a otras configuraciones.
- No se documentan los idiomas soportados; el comportamiento multilingue del modelo base no esta verificado en esta ficha.
- Las cifras de rendimiento son de inferencia, no de calidad: no hay resultados de MMLU, HumanEval ni similares que permitan evaluar la utilidad del modelo para tareas concretas.
- Aunque la licencia del paquete es MIT, conviene verificar la licencia del modelo base Nanbeige4.3-3B antes de un uso comercial, ya que no se detalla en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/rubixhacker/nanbeige4.3-3b-loom
- Modelo base (GGUF): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Datos brutos de rendimiento (info.json): incluido en el repositorio del paquete en Hugging Face
