# YTan2000/Qwen3.8-27B-TQ

## Resumen

Qwen3.8-27B-TQ es una coleccion de cuantizaciones GGUF del modelo Qwen3.8-27B de Alibaba, publicada por el usuario YTan2000 y disenada especificamente para el motor de inferencia tqLLM. El repositorio ofrece cuatro variantes de peso (TQ_XS, TQ_S, TQ_M y TQ_L) que comprimen el modelo original de 27.000 millones de parametros hasta un rango de 11,85 a 14,72 GB, junto con un modelo borrador DFlash2 para decodificacion especulativa exacta. El objetivo es claro: ejecutar un modelo de 27B con contexto largo en GPUs de consumo de 16 GB y 24 GB sin degradar de forma significativa la calidad respecto a BF16.

La relevancia de esta publicacion reside en la combinacion de dos tecnicas: cuantizacion por rotacion de bloques (TQ3 y TQ4, con 3,125 y 4,125 bits por peso respectivamente) y decodificacion especulativa con un borrador de 0,79 GB que verifica el modelo principal en una sola pasada. Segun los datos de la model card, la variante TQ_L alcanza un KLD medio de 0,022 frente a BF16 y conserva el mismo token top en el 93,7 % de los casos. El modelo base Qwen3.8-27B incorpora una cabeza MTP (multi-token prediction) y una plantilla de chat corregida.

Una advertencia importante: estos archivos no son compatibles con llama.cpp, Ollama ni LM Studio, porque utilizan tipos GGUF propietarios del motor tqLLM (tipos 300 y 301). Su despliegue requiere el contenedor Docker de tqLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B, con cabeza MTP); cuantizacion por rotacion de bloques TQ3/TQ4 |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo; atencion dispersa (sparse attention) mas alla de 48K claves en la variante TQ_L-QSA |
| Tipos de cuantizacion | TQ3 (3,125 bits por peso) y TQ4 (4,125 bits por peso); escala FP16 por bloque de 128 pesos; KV cache en tq3 (aproximadamente 3 bits por valor) |
| Idiomas soportados | Ingles (segun la model card); no disponible para otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos propietarios de tqLLM (300, 301); no compatible con llama.cpp, Ollama ni LM Studio |

Tamano de los archivos:

| Archivo | Tamano | Uso previsto |
|---|---|---|
| `Qwen3.8-27B-TQ_XS.gguf` | 11,85 GB | GPUs de 16 GB con mas margen para contexto |
| `Qwen3.8-27B-TQ_S.gguf` | 12,55 GB | GPUs de 16 GB; mas cercano a BF16 que TQ_XS |
| `Qwen3.8-27B-TQ_M.gguf` | 13,14 GB | Mezcla experimental TQ3/TQ4; fuera del conjunto con control de calidad (solo KLD) |
| `Qwen3.8-27B-TQ_L.gguf` | 14,72 GB | GPUs de 24 GB y GB10; mas cercano a BF16 (tensores TQ4) |
| `Qwen3.8-27B-TQ_L-QSA.gguf` | 14,83 GB | TQ_L mas 16 indexadores QSA en FP16; atencion dispersa mas alla de 48K claves |
| `drafters/Qwen3.8-27B-DFlash2-TQ3.gguf` | 0,79 GB | Modelo borrador DFlash2 en pesos TQ3 |
| `mtp-vocab/atx_65536.txt` | 0,4 MB | Lista de tokens del borrador (65.536 ids) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, que incluye una cabeza MTP y una plantilla de chat corregida por froggeric. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es el formato de cuantizacion TQ3/TQ4, derivado de la investigacion TurboQuant de Google Research. Cada bloque de 128 pesos se rota para repartir los valores atipicos (outliers) y se almacena una unica escala FP16 por bloque junto con codigos de 8 o 16 niveles. Esto permite un unico factor de escala por bloque de 128 pesos sin perdida apreciable de precision. La decodificacion especulativa se implementa con el modelo borrador DFlash2 (metodo de Jian Chen, Yesheng Liang y Zhijian Liu, arXiv 2602.06036): el borrador propone varios tokens y el modelo de 27B los verifica en una sola pasada, de modo que cada token aceptado es exacto y la salida es identica a la del modelo sin borrador, solo que mas rapida.

La variante TQ_L-QSA anade 16 indexadores QSA en FP16 procedentes de higa2515/Qwen3.8-27B-QSA-BF16, que habilitan atencion dispersa cuando el contexto supera las 48.000 claves. El almacenamiento del KV cache en formato tq3 (aproximadamente 3 bits por valor) y la gestion TqCache (que mantiene el KV mas antiguo en RAM del sistema cuando no cabe en la GPU) permiten contextos largos en tarjetas de 16 GB, a costa de cierta latencia por PCIe.

## Capacidades

- Generacion de texto conversacional con plantilla de chat embebida y corregida.
- Razonamiento con modo thinking activable mediante la variable `REASONING=on` (la model card menciona etiquetas think).
- Generacion de codigo: la tarea `coding` de BenchLoop obtiene 79,2 en TQ_XS, 85,4 en TQ_S y 87,5 en TQ_L.
- Matematicas y razonamiento: GSM8K con 94,6-95,4 % de acierto segun la variante.
- Tool calling / function calling: tarea `toolcall` de BenchLoop con 86,7 en las tres variantes medidas.
- Seguimiento de instrucciones: tarea `instructfollow` con 76,7 (TQ_XS), 91,1 (TQ_S) y 84,5 (TQ_L).
- Extraccion de datos: tarea `dataextract` con 88,4-92,9.
- Contexto largo: hasta 32.768 tokens en la configuracion de ejemplo, con atencion dispersa mas alla de 48K claves en la variante QSA.
- Decodificacion especulativa exacta mediante el borrador DFlash2.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion local en GPU de 16 GB: con TQ_S (12,55 GB) y el borrador DFlash2 se obtienen 166,5 tok/s en razonamiento y 109,0 tok/s en codigo sobre una RTX 5060 Ti de 16 GB, suficiente para autocompletado y revision de codigo en el puesto de trabajo sin depender de la nube.
- Atencion al cliente automatizada multi-turno: la ventana de 32.768 tokens permite mantener historiales largos de conversacion, y el servidor compatible con OpenAI simplifica la integracion con frameworks existentes.
- Agentes con tool calling: la puntuacion de 86,7 en la tarea `toolcall` de BenchLoop respalda el uso en flujos de agente que invocan funciones externas, con el modo thinking activado para pasos de razonamiento intermedios.
- Analisis de documentos extensos en equipos de 24 GB: la variante TQ_L-QSA con atencion dispersa mas alla de 48K claves permite procesar contratos, informes o bases de codigo completas sin truncar el contexto.
- Extraccion estructurada de datos en pipelines internos: la tarea `dataextract` (88,4-92,9) y el formato GGUF con servidor local facilitan el procesamiento por lotes de documentos en entornos con requisitos de privacidad.
- Despliegue en DGX Spark / GB10: la variante TQ_L esta pensada para GB10, con 72,4 tok/s en razonamiento y 61,0 tok/s en codigo, adecuada para prototipos de investigacion en hardware ARM.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KLD, coincidencia de token top y puntuaciones por tarea para cada variante, lo que permite a investigadores medir el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

Calidad por variante (KLD en GB10; GSM8K, MMLU-Pro y GPQA segun la model card):

| Metrica | TQ_XS | TQ_S | TQ_M | TQ_L |
|---|---:|---:|---:|---:|
| Tamano | 11,85 GB | 12,55 GB | 13,14 GB | 14,72 GB |
| KLD medio frente a BF16 (menor es mejor) | 0,079 | 0,055 | 0,045 | 0,022 |
| Mismo token top que BF16 | 88,6 % | 90,1 % | 91,2 % | 93,7 % |
| GSM8K (1319, greedy, thinking on) | 95,4 % * | 94,6 % | - | 94,9 % |
| MMLU-Pro (subconjunto de 291 preguntas) | 78,7 % * | 83,2 % | - | 83,5 % |
| GPQA Diamond (198) | 84,85 % | 82,83 % | - | 87,88 % |

(*) Medido en RTX 3090; el resto en GB10. El error estandar de MMLU-Pro con 291 preguntas es de aproximadamente 2,4 puntos; las diferencias en GSM8K entre archivos estan dentro del ruido. TQ_M solo tiene datos de KLD.

BenchLoop por tarea (RTX 3090, mismo motor):

| Tarea | TQ_XS | TQ_S | TQ_L |
|---|---:|---:|---:|
| speed | 92,6 | 93,2 | 91,9 |
| toolcall | 86,7 | 86,7 | 86,7 |
| coding | 79,2 | 85,4 | 87,5 |
| dataextract | 92,9 | 89,0 | 88,4 |
| instructfollow | 76,7 | 91,1 | 84,5 |
| reasonmath | 80,0 | 80,0 | 80,0 |

Velocidad (prompts canonicos LocalMaxxing, borrador DFlash2-TQ3, contexto de 32K, thinking on, mediana en tok/s):

| Hardware | TQ_XS razonamiento / codigo | TQ_S razonamiento / codigo | TQ_L razonamiento / codigo |
|---|---:|---:|---:|
| RTX 3090 24 GB | 271,3 / 149,8 | 251,7 / 173,4 | - |
| RTX 5060 Ti 16 GB (Windows 11 / WSL 2) | 175,9 / 98,8 | 166,5 / 109,0 | - |
| GB10 (DGX Spark) | 99,7 / 67,6 | 92,8 / 60,4 | 72,4 / 61,0 |

Todas las filas usan el borrador (decodificacion especulativa, salida exacta). Mediana de 5 ejecuciones (RTX 3090: 3 ejecuciones). El guion indica que no se ha medido. La velocidad de decodificacion con borrador depende del texto: el codigo y las respuestas con mucha copia aceptan mas borradores que la prosa abierta.

## Requisitos de hardware

- VRAM estimada: entre 11,85 GB (TQ_XS) y 14,83 GB (TQ_L-QSA) solo para los pesos; hay que sumar el KV cache (almacenado en tq3, aproximadamente 3 bits por valor) y el borrador de 0,79 GB.
- GPUs de 16 GB: TQ_XS y TQ_S estan disenadas para este rango; con TqCache, el KV mas antiguo se guarda en RAM del sistema si no cabe en la GPU (exacto, con coste de latencia por PCIe).
- GPUs de 24 GB: TQ_L (14,72 GB) y TQ_L-QSA (14,83 GB) estan pensadas para este rango; la RTX 3090 es el hardware de referencia de los benchmarks.
- Hardware ARM: GB10 / DGX Spark con TQ_L; la imagen Docker funciona en x86-64 (RTX 30/40/50) y arm64 (GB10 / DGX Spark).
- Opciones de despliegue: exclusivamente tqLLM 1.0 (`docker pull ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`). No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: segun la tabla de velocidad, de 72,4 a 271,3 tok/s en razonamiento y de 60,4 a 173,4 tok/s en codigo, dependiendo de la variante y del hardware.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (mismo tamano, misma tarea o mismo formato de cuantizacion). La model card solo referencia el modelo base Qwen/Qwen3.8-27B y la fuente BF16 unsloth/Qwen3.8-27B-GGUF, sin ofrecer comparativas con otras cuantizaciones ni con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Incompatibilidad de formato: los tensores TQ3/TQ4 usan tipos GGUF propietarios (300, 301) del motor tqLLM; el modelo no carga en llama.cpp, Ollama ni LM Studio.
- Idioma: la model card solo declara soporte de ingles; no hay datos sobre otros idiomas.
- La variante TQ_M es experimental y queda fuera del conjunto con control de calidad: solo se publica KLD, sin puntuaciones de tarea.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se han documentado sesgos conocidos en la informacion disponible.
- El rendimiento de la decodificacion especulativa depende del tipo de texto: la prosa abierta acepta menos borradores que el codigo o las respuestas con mucha copia.
- El error estandar de MMLU-Pro con 291 preguntas es de aproximadamente 2,4 puntos, por lo que las diferencias pequenas entre variantes no son concluyentes.
- La licencia Apache 2.0 permite uso comercial, pero el borrador DFlash2 incluye un aviso de licencia propio en `drafters/NOTICE` que conviene revisar antes de distribuirlo.
- El modelo base es Qwen3.8-27B, con fecha de creacion del repositorio en 2026; no hay informacion sobre el proceso de entrenamiento ni sobre posibles restricciones adicionales del modelo base.
- La longitud de contexto de 32.768 tokens es la configuracion de ejemplo; el maximo real depende de la VRAM disponible y del uso de TqCache.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YTan2000/Qwen3.8-27B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente BF16 GGUF: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Plantillas de chat corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Indexadores QSA: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Motor tqLLM: https://tqllm.com
- Creditos del motor: https://tqllm.com/credits
- Repositorio DFlash: https://github.com/z-lab/dflash
- Paper DFlash2: https://arxiv.org/abs/2602.06036
- TurboQuant (Google Research): https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/
