# Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit

## Resumen

LingDT-Decision-Fast-1.1-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo LingDT-Decision-Fast-1.1 de antdigital-ai, publicada por Xylolabs. No es un modelo conversacional: es un modelo de decision especializado en elegir entre opciones (tareas "single" y "multi") y en extraer fragmentos nombrados de texto (tarea "extract"), con soporte para ingles y chino. El modelo original usa la arquitectura `bailing_moe_v3` (MoE), segun los tags del repositorio.

La relevancia de esta publicacion es practica: antdigital-ai cerro sus repositorios de la version 1.1, de modo que esta cuantizacion de Xylolabs, derivada de los pesos BF16 en GGUF del autor original, conserva una distribucion accesible bajo licencia Apache 2.0. El repositorio ocupa 8,9 GB e incluye un script (`lingdt_request.py`) con protocolo JSONL de una peticion por linea y una respuesta por linea, pensado para integrarse en pipelines de extraccion y clasificacion mas que para chat.

Segun los datos del autor de la cuantizacion, evaluados sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino) frente a los pesos BF16 originales en FP32, esta version MLX 8-bit obtiene una KL media de 0,0043 en tarea single y 0,0011 en multi, con una concordancia del 99,25 % y 93,50 % respectivamente, y un F1 de span exacto del 85,75 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (MoE, segun tags del repositorio) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor ofrece tambien GGUF Q8_0, Q5_K_M, Q4_K_M, MLX 4-bit y NVFP4 en repositorios separados |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`, codigo personalizado) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `bailing_moe_v3`, un transformer de mezcla de expertos (MoE) con codigo personalizado (`custom_code`), lo que implica que la carga requiere confiar en el codigo incluido en el repositorio. No se dispone de informacion sobre el numero de parametros totales o activos, la longitud de contexto, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; todos esos datos figuran como no disponibles en la informacion proporcionada.

La innovacion destacable de esta publicacion no esta en el entrenamiento, sino en la cuantizacion y el protocolo de uso. Los pesos se derivan de la version BF16 en GGUF de antdigital-ai y se convierten a 8 bits para MLX. El autor reporta que la cuantizacion se valido comparando la distribucion de salida frente a los pesos BF16 en FP32 mediante divergencia KL, con resultados de 0,0043 (single) y 0,0011 (multi), y con una concordancia de respuesta del 99,25 % y 93,50 %. El script `lingdt_request.py` define tres tareas (`single`, `multi`, `extract`) con opciones indexadas desde 0 y spans expresados como offsets de caracteres sobre el campo `content` (extremo final excluido), lo que convierte al modelo en una interfaz determinista de decision y extraccion en lugar de un generador libre.

## Capacidades

- Seleccion de una opcion entre varias (`task: single`), devolviendo el indice de la opcion elegida.
- Seleccion multiple de opciones (`task: multi`), devolviendo el conjunto de indices seleccionados.
- Extraccion de spans nombrados (`task: extract`) sobre un campo `content`, con campos definidos por `name` y, opcionalmente, `description`; los spans se devuelven como offsets de caracteres.
- Procesamiento bilingue de ingles y chino.
- Interfaz JSONL: una peticion JSON por linea y una respuesta JSON por linea, adecuada para procesamiento por lotes.
- No dispone de modo chat ni de generacion de texto libre; la model card indica explicitamente que no tiene chat mode.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificacion de tickets de soporte: enviar el texto del ticket como `state` con un conjunto cerrado de categorias en `options` y usar `task: single` para asignar la categoria; el formato JSONL permite procesar colas completas en lote sin parser de texto libre.
- Enrutamiento de consultas en un sistema multiagente: usar `task: single` para decidir que agente o herramienta debe atender una peticion entre un conjunto fijo de opciones, aprovechando que la salida es un indice y no texto que haya que interpretar.
- Extraccion de entidades en documentos: con `task: extract` y campos como `city`, `amount` o `date`, obtener offsets de caracteres directamente utilizables para resaltar o trocear el texto original en pipelines de procesamiento documental.
- Moderacion y etiquetado multiple: con `task: multi`, marcar todas las categorias aplicables a un texto (por ejemplo, varios tipos de incidencia en un mismo mensaje), algo que una clasificacion de etiqueta unica no cubre.
- Procesamiento de corpus bilingues ingles-chino: el soporte nativo de ambos idiomas permite aplicar el mismo pipeline de extraccion y decision a contenido en las dos lenguas sin modelos separados.
- Evaluacion de opciones en cuestionarios o formularios: dado un enunciado y una lista de respuestas candidatas, seleccionar la correcta con `task: single`; util en generacion de datasets sinteticos o en validacion de preguntas.
- Filtrado previo en pipelines de datos: decidir entre opciones como aceptar, revisar o descartar un registro antes de pasarlo a un modelo generativo mas costoso, reduciendo el coste total de inferencia.

## Benchmarks y rendimiento

El autor publica una comparativa sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino) frente a los pesos BF16 de antdigital-ai en FP32. KL mas baja es mejor; la concordancia indica la frecuencia con la que el archivo da la misma respuesta que la referencia.

| Archivo | Tamano | Single KL | Multi KL | Single agreement | Multi agreement | Character F1 | Exact-span F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00 % | 93,50 % | 97,95 % | 84,83 % |
| antdigital-ai Q8_0 | 8,64 GB | 0,0042 | 0,0019 | 99,00 % | 94,75 % | 97,66 % | 83,96 % |
| Xylolabs Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75 % | 92,00 % | 97,06 % | 79,59 % |
| antdigital-ai Q5_K_M | 5,96 GB | 0,0130 | 0,0055 | 98,25 % | 87,75 % | 96,29 % | 74,31 % |
| Xylolabs 5.18GB | 5,18 GB | 0,0148 | 0,0053 | 98,00 % | 87,75 % | 95,97 % | 73,08 % |
| antdigital-ai Q4_K_M | 5,18 GB | 0,0269 | 0,0108 | 96,00 % | 83,00 % | 94,80 % | 67,65 % |
| Xylolabs MLX 8-bit | 8,89 GB | 0,0043 | 0,0011 | 99,25 % | 93,50 % | 97,95 % | 85,75 % |

Las filas GGUF proceden del repositorio GGUF de Xylolabs y de los archivos propios de antdigital-ai. El autor enlaza ademas `BENCHMARKS.md` con la tasa de acierto y dos graficos (KL media por tamano de archivo y F1 de span exacto por tamano de archivo). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,9 GB, por lo que los pesos en 8 bits requieren del orden de 8,9 GB de memoria para cargarse; el autor no publica cifras de VRAM ni de memoria unificada necesaria en ejecucion.
- El backend es MLX, orientado a Apple Silicon; la model card indica que se ejecuto con un prompt por tarea sobre la build de CPU de MLX para Linux y que todavia no se ha probado en un Mac.
- No se documentan GPU recomendadas (A100, H100, RTX 4090 u otras) ni compatibilidad con CUDA; para CUDA existen las variantes GGUF y NVFP4 del mismo autor en repositorios separados.
- No cabe en GPU consumer de 8 GB en esta cuantizacion de 8 bits; para equipos con menos memoria el autor ofrece MLX 4-bit y GGUF Q5_K_M (5,96 GB) y Q4_K_M (5,18 GB).
- Opciones de despliegue: MLX con `mlx-lm==0.32.2` y `mlx==0.33.0` (versiones fijadas por el autor), mediante el script `lingdt_request.py` con `--backend mlx`; para GGUF, llama.cpp u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-MLX-8bit | no disponible | no disponible | Decision y extraccion de spans, en/zh, sin chat | Apache 2.0 | Hugging Face (Xylolabs) |
| LingDT-Decision-Fast-1.1 (original, antdigital-ai) | no disponible | no disponible | Decision y extraccion de spans, en/zh | Apache 2.0 | Repositorios de la version 1.1 cerrados por el autor; pesos BF16 en GGUF citados como origen de esta cuantizacion |
| LingDT-Decision-Fast-1.1-GGUF (Xylolabs) | no disponible | no disponible | Misma tarea, formatos Q8_0, Q5_K_M y Q4_K_M | Apache 2.0 | Hugging Face (Xylolabs) |
| LingDT-Decision-Fast-1.1-MLX-4bit (Xylolabs) | no disponible | no disponible | Misma tarea, 4 bits para MLX | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos sobre modelos de terceros comparables en la misma categoria (modelos de decision y extraccion de spans bilingues) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre ni mantiene conversaciones; solo responde a las tareas `single`, `multi` y `extract` con el protocolo JSONL documentado.
- Solo soporta ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- La arquitectura `bailing_moe_v3` requiere `custom_code`, por lo que la carga implica ejecutar codigo del repositorio y conviene revisarlo antes de usarlo en produccion.
- Los repositorios de la version 1.1 del autor original (antdigital-ai) estan cerrados, lo que limita la trazabilidad y el soporte upstream; esta cuantizacion se deriva de los pesos BF16 en GGUF citados por Xylolabs.
- El autor advierte de que la ejecucion se ha probado solo sobre la build de CPU de MLX para Linux y no en un Mac, por lo que el rendimiento en Apple Silicon no esta verificado.
- La cuantizacion introduce desviaciones frente a los pesos BF16: en tarea multi la concordancia es del 93,50 % y el F1 de span exacto del 85,75 %, de modo que en extraccion hay una tasa no trivial de spans inexactos que conviene validar en el caso de uso concreto.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de memoria.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo NOTICE incluido en el repositorio.
- No se han publicado datos sobre sesgos, tasas de alucinacion en las tareas soportadas ni comportamiento fuera de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Variante GGUF: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- Benchmarks detallados: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/NOTICE
