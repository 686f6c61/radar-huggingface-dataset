# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-1.7B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de Qwen con 2.031.739.904 parametros totales (aproximadamente 2,03 mil millones), orientado a generacion de texto y conversacion. Esta publicacion no introduce un modelo nuevo, sino una escalera de cuantizaciones desde Q2_K hasta Q8_0 pensada para ejecucion local en hardware de consumo y estaciones de trabajo.

La relevancia de esta ficha radica en que permite desplegar un modelo de la familia Qwen3 en equipos con poca VRAM: la variante Q2_K ocupa 0,88 GB y la Q8_0 apenas 2,17 GB. El autor publica ademas una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad de la distribucion de salida.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. El repositorio ocupa 11,0 GB y acumula 1234 descargas en el momento de la consulta. No se dispone de informacion sobre los idiomas soportados en los metadatos de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3. Esta publicacion no entrena el modelo: aplica cuantizacion de pesos en formato GGUF con calibracion mediante imatrix, un metodo que estima la importancia de cada canal de pesos a partir de un corpus de calibracion para reducir el error de cuantizacion en bits bajos. Se ofrecen ocho niveles, desde Q2_K (0,88 GB) hasta Q8_0 (2,17 GB), cubriendo el rango habitual de llama.cpp.

El autor reporta metricas de fidelidad frente a una referencia BF16 en GGUF: divergencia KL media y acuerdo top-1 sobre WikiText-2 y sobre prosa reservada (held-out). No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se incluyen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Razonamiento y generacion de codigo, heredados de las capacidades del modelo base Qwen3-1.7B.
- Ejecucion local con llama.cpp, incluida la CLI `llama-cli` y el endpoint compatible con la API de Hugging Face mediante `-hf`.
- Cuantizacion progresiva que permite ajustar el equilibrio entre calidad y memoria.
- Soporte multilingue: no disponible en los metadatos de esta publicacion.
- Tool calling, modo thinking o capacidades de agente: no disponibles en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Inferencia en portatiles y equipos sin GPU dedicada: con Q2_K (0,88 GB) o Q3_K_M (1,07 GB) el modelo cabe en memoria RAM y se ejecuta por CPU con llama.cpp, util para prototipos y pruebas offline.
- Asistentes conversacionales locales: Q4_K_M (1,28 GB) ofrece un 89,83% de acuerdo top-1 en WikiText-2, suficiente para chatbots de proposito general que deban correr en una GPU de 8 GB.
- Generacion de texto en dispositivos de borde: la variante Q4_K_S (1,24 GB) permite desplegar el modelo en minipCs y placas con poca memoria manteniendo un 89,28% de acuerdo top-1.
- Evaluacion y experimentacion con cuantizacion: la escalera completa con metricas KL y top-1 publicadas sirve para estudiar el impacto de la cuantizacion en la calidad de salida sin entrenar nada.
- Procesamiento por lotes en CPU: Q8_0 (2,17 GB) con 97,50% de acuerdo top-1 en WikiText-2 es adecuado para tareas de clasificacion, resumen o extraccion donde la fidelidad importa mas que la velocidad.
- Despliegue en estaciones de trabajo con GPU de 24 GB o mas: la model card indica Q8_0 con contexto de 32K en RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100 y RTX PRO 6000, lo que permite usarlo como servicio local con ventana larga.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,88 GB | 0,535481 | 71,05% | 0,696087 | 65,39% |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28% | 0,201476 | 80,96% |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36% | 0,083841 | 87,41% |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28% | 0,065105 | 88,60% |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83% | 0,060003 | 89,14% |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45% | 0,023577 | 92,66% |
| Q6_K | 1,67 GB | 0,010279 | 95,67% | 0,009906 | 95,56% |
| Q8_0 | 2,17 GB | 0,003164 | 97,50% | 0,003146 | 97,47% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde menos de 1 GB para Q2_K hasta 2,17 GB para Q8_0, mas el espacio para la cache KV segun el contexto.
- La model card valida Q8_0 con contexto de 32K en RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas puede alojar Q4_K_M o Q5_K_M con contexto moderado; Q8_0 requiere alrededor de 3-4 GB contando cache KV a 32K.
- Opciones de despliegue: llama.cpp (CLI, servidor y bindings), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 2,03 B | 32K | GGUF (8 niveles) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 2,03 B | 32K | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-1.7B | 2,03 B | 32K | GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que la informacion proporcionada no incluye alternativas de otros desarrolladores con las que contrastar parametros y rendimiento. Los datos de rendimiento de tareas para el modelo base no estan disponibles en esta ficha.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: Q2_K baja a 65,39% de acuerdo top-1 en held-out y Q3_K_M a 80,96%, lo que puede degradar tareas sensibles a la precision.
- Las metricas KL y top-1 se miden sobre texto de prosa; no garantizan el comportamiento en codigo, matematicas o dominios especializados.
- Riesgo de alucinacion inherente a un modelo de 2,03 mil millones de parametros, especialmente en tareas de conocimiento factual.
- Idiomas soportados no documentados en esta publicacion; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir tambien las condiciones del modelo base Qwen3-1.7B.
- El contexto de 32K indicado en la tabla de hardware no se acompana de una evaluacion de rendimiento a esa longitud; la calidad en ventanas largas no esta verificada.
- No se documentan capacidades de tool calling, modo thinking ni agentes para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
