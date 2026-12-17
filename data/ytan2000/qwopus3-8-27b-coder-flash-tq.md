# YTan2000/Qwopus3.8-27B-Coder-Flash-TQ

## Resumen

Qwopus3.8-27B-Coder-Flash-TQ es una cuantizacion en formato GGUF propietario (TQ4) del modelo Jackrong/Qwopus3.8-27B-Coder-Flash, un fine-tune orientado a codigo sobre Qwen3.8-27B (27.320.697.856 parametros). Lo publica el usuario YTan2000 y esta pensado para ejecutarse con el motor tqLLM, que anade decodificacion especulativa exacta mediante un modelo borrador DFlash2 de 0,79 GB. El objetivo es claro: reducir el peso del modelo a 14,63 GB (frente a 16,8 GB de un Q4_K_M convencional) y acelerar la decodificacion un 24 % en la misma GPU, manteniendo la calidad.

La relevancia practica esta en que permite servir un modelo de 27B en GPUs de 24 GB (RTX 3090, 4090) y en hardware arm64 como GB10/DGX Spark, con un servidor compatible con la API de OpenAI. La contrapartida es la dependencia total del motor tqLLM: los tensores TQ4 usan un tipo GGUF propio (300) que llama.cpp, Ollama y LM Studio no pueden cargar.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos del Hub; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B) con cabezal MTP; cuantizacion TQ4 con rotacion por bloques de 128 pesos |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el comando de ejemplo; 64K en las pruebas de velocidad; 75K+ tokens de historial en sesiones de agentes |
| Tipos de cuantizacion | TQ4 (4,125 bits por peso) en el cuerpo, Q6_K en el cabezal de salida y Q4_K en embeddings; borrador DFlash2 en TQ3 |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipo TQ4 propietario de tqLLM, tipo GGUF 300) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27,3 mil millones de parametros desarrollado por el equipo Qwen de Alibaba, con cabezal MTP (multi-token prediction). Sobre el, Jackrong publico Qwopus3.8-27B-Coder-Flash, un fine-tune especializado en codigo cuya fuente es BF16. La version TQ no reentrena el modelo: es una cuantizacion del fine-tune en la que el cuerpo se almacena en TQ4 (4,125 bits por peso), el cabezal de salida en Q6_K y los embeddings en Q4_K, tomados del Q4_K_M de Jackrong.

La innovacion tecnica principal es el esquema de cuantizacion TQ4, derivado de TurboQuant de Google Research: rota cada bloque de 128 pesos y almacena una escala FP16 por bloque junto con codigos de 16 niveles, de modo que la rotacion reparte los valores atipicos y permite una sola escala por cada 128 pesos. Ademas, el repo incluye un modelo borrador DFlash2 (Qwen3.8-27B-DFlash2-TQ3, 0,79 GB) entrenado sobre el modelo base y compatible con el fine-tune; el motor tqLLM lo usa para decodificacion especulativa exacta, donde cada token aceptado es identico al que generaria el modelo grande, solo que mas rapido. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo: el fine-tune esta orientado a tareas de programacion.
- Razonamiento matematico: GSM8K del 96,0 % y 80,0 en la tarea reasonmath de BenchLoop.
- Modo de razonamiento activable mediante la variable `REASONING=on` del servidor.
- Tool calling / function calling: tarea toolcall de BenchLoop con 86,7.
- Agentes y razonamiento multi-paso: soporta sesiones largas de uso de herramientas, aunque con la advertencia de bucles de razonamiento repetitivo en historiales de 75K+ tokens.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Decodificacion especulativa exacta integrada con el borrador DFlash2.
- Extraccion de datos estructurados (dataextract: 88,1) y seguimiento de instrucciones (instructfollow: 87,8).
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD a traves del endpoint compatible con OpenAI (`/v1/chat/completions`) para revisiones, parches y generacion de tests, con 93,8 en la tarea coding de BenchLoop.
- Asistente de programacion local en estacion de trabajo: con 14,63 GB cabe en una RTX 3090 o 4090 de 24 GB, y con el borrador DFlash2 alcanza 196,4 tok/s de decodificacion, suficiente para autocompletado interactivo.
- Agentes de uso de herramientas: el soporte de tool calling (86,7) permite construir agentes que invocan APIs y ejecutan pasos multiples; conviene fijar `presence_penalty` a 1,5 en sesiones largas para evitar bucles.
- Extraccion de datos estructurados: la tarea dataextract (88,1) lo hace adecuado para convertir texto no estructurado en JSON o tablas dentro de procesos ETL.
- Razonamiento matematico y resolucion de problemas: GSM8K del 96,0 % con decodificacion greedy permite usarlo en tutoria o verificacion de calculos.
- Despliegue en hardware arm64: el servidor tqLLM funciona en GB10/DGX Spark, donde arranca en 18 s y genera a 61,7 tok/s, util para entornos de borde o laboratorio.
- Procesamiento de prompts largos: con 1.822 tok/s de prefill en prompts de 14.401 tokens y 1.740 tok/s en 29.887 tokens, es viable para analisis de repositorios o documentos extensos.

## Benchmarks y rendimiento

Calidad, mismo motor y misma GPU (RTX 3090), comparando TQ_L con el Q4_K_M de Jackrong:

| Metrica | TQ_L | Jackrong Q4_K_M |
|---|---:|---:|
| Tamano | 14,63 GB | 16,8 GB |
| GSM8K (200, greedy) | 96,0 % | 96,0 % |
| MMLU-Pro (subconjunto de 291 preguntas, thinking off) | 83,8 % | 81,4 % |
| KLD frente al Qwopus BF16, prosa + codigo | 0,016 | 0,017 |
| KLD, prosa / codigo | 0,019 / 0,012 | 0,016 / 0,017 |
| KLD, chat con thinking | 0,20 | 0,24 |
| Mismo token top que BF16 (todo el texto) | 93,0 % | 93,2 % |

BenchLoop por tarea (RTX 3090, mismo motor):

| Tarea | TQ_L | Q4_K_M |
|---|---:|---:|
| coding | 93,8 | 93,8 |
| toolcall | 86,7 | 86,7 |
| dataextract | 88,1 | 87,4 |
| reasonmath | 80,0 | 80,0 |
| instructfollow | 87,8 | 87,8 |

Velocidad (RTX 3090 24 GB, tqLLM 1.4.0 RC, greedy, contexto 64K, KV q8, 4 prompts x 2, 400 tokens cada uno):

| Metrica | TQ_L | Q4_K_M |
|---|---:|---:|
| Decode tok/s, borrador DFlash2 | 196,4 | 158,9 |
| Decode tok/s, sin borrador | 51,6 | 40,5 |
| Prefill tok/s, prompt de 14.401 tokens | 1.822 | 1.700 |
| Prefill tok/s, prompt de 29.887 tokens | 1.740 | 1.607 |

Comando de ejemplo (32K de contexto, KV tq3, borrador DFlash2):

| Hardware | Arranque | Respuesta de 512 tokens | Primer token con prompt de 26.199 tokens |
|---|---:|---:|---:|
| RTX 3090 24 GB | 136 s | 149,2 tok/s | 14,3 s |
| GB10 (DGX Spark) | 18 s | 61,7 tok/s | 23,7 s |

Nota del autor: el MMLU-Pro sobre 291 preguntas tiene un error estandar de unos 2,2 puntos; el KLD de chat con thinking se aleja del BF16 en ambos ficheros, lo que apunta al fine-tune y no a la cuantizacion.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 14,63 GB; con el borrador (0,79 GB) y la cache KV (q8 o tq3) el conjunto esta disenado para GPUs de 24 GB.
- GPUs recomendadas: RTX 3090, RTX 4090 y serie RTX 50 en x86-64; GB10 / DGX Spark en arm64.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; no se documentan pruebas en tarjetas de 16 GB.
- Opciones de despliegue: exclusivamente tqLLM 1.2.3 o superior (`docker pull ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`). llama.cpp, Ollama y LM Studio no pueden cargar los tensores TQ4.
- Latencia y throughput: 196,4 tok/s de decode con borrador y 51,6 tok/s sin el en RTX 3090; 149,2 tok/s en respuesta de 512 tokens con el comando de ejemplo; 14,3 s hasta el primer token con un prompt de 26.199 tokens en RTX 3090 y 23,7 s en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Coder-Flash-TQ (este) | 27,3B | 32K-64K | GSM8K 96,0 %; MMLU-Pro 83,8 % | Apache 2.0 | GGUF TQ4, solo tqLLM |
| Jackrong/Qwopus3.8-27B-Coder-Flash-GGUF Q4_K_M | 27,3B | no disponible | GSM8K 96,0 %; MMLU-Pro 81,4 % | Apache 2.0 | GGUF estandar, 16,8 GB |
| Jackrong/Qwopus3.8-27B-Coder-Flash (BF16) | 27,3B | no disponible | Referencia de KLD | Apache 2.0 | Safetensors BF16 |
| Qwen3.8-27B (base) | 27,3B | no disponible | No disponible | no disponible | no disponible |

Frente al Q4_K_M de Jackrong, este fichero es 2,2 GB mas pequeno, decodifica un 24 % mas rapido con el borrador y obtiene resultados iguales o superiores en todas las filas de calidad publicadas, a cambio de quedar atado al motor tqLLM.

## Limitaciones y advertencias

- Dependencia del motor: los tensores TQ4 (tipo GGUF 300) solo los carga tqLLM; no hay soporte en llama.cpp, Ollama ni LM Studio.
- Bucles de razonamiento: en sesiones largas de uso de herramientas (75K+ tokens de historial) el fine-tune puede entrar en bucles repetitivos mas a menudo que el Qwen3.8-27B base; el autor recomienda `presence_penalty` de 1,5. El Q4_K_M de Jackrong se comporta igual, por lo que el origen es el fine-tune.
- Idioma: solo ingles etiquetado; no hay datos de rendimiento en castellano.
- Alucinacion: no se publican tasas de alucinacion; el KLD de chat con thinking frente al BF16 es 0,20, notablemente mas alto que en prosa y codigo.
- Licencia: Apache 2.0 en el modelo, pero el modelo borrador tiene su propio aviso de licencia en `drafters/NOTICE`, que conviene revisar antes de uso comercial.
- Tamano de muestra: el MMLU-Pro se evalua sobre 291 preguntas (error estandar de unos 2,2 puntos), por lo que diferencias pequenas no son significativas.
- La velocidad con borrador depende del texto: codigo y respuestas con mucha copia aceptan mas borradores que prosa abierta.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwopus3.8-27B-Coder-Flash-TQ
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- GGUF del modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash-GGUF
- Organizacion Qwen: https://huggingface.co/Qwen
- Motor tqLLM: https://tqllm.com
- Creditos del motor: https://tqllm.com/credits
- Repositorio DFlash: https://github.com/z-lab/dflash
- Paper DFlash2: https://arxiv.org/abs/2602.06036
- TurboQuant (Google Research): https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/
- Imagen del modelo: https://huggingface.co/YTan2000/Qwopus3.8-27B-Coder-Flash-TQ/resolve/main/thumbnail.png
