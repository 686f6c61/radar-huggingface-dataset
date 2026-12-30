# Xylolabs/LingDT-Decision-Fast-1.1-NVFP4

## Resumen

LingDT-Decision-Fast-1.1-NVFP4 es una cuantizacion en NVFP4 (pesos de 4 bits, activaciones en BF16) del modelo LingDT-Decision-Fast-1.1 de antdigital-ai, publicada por Xylolabs el 27 de diciembre de 2026 para su uso con vLLM. No es un modelo conversacional: esta especializado en dos tareas estructuradas, seleccion de opciones (single y multi) y extraccion de spans con nombre a partir de texto en ingles y chino.

El modelo base emplea la arquitectura Bailing MoE (`bailing_moe_v3`, con ficheros de codigo personalizados), aunque el numero de parametros totales y activos no esta disponible en la informacion proporcionada. La cuantizacion se ha generado con ModelOpt a partir de los pesos BF16/GGUF del autor original y se distribuye con licencia Apache 2.0.

Su relevancia actual es practica: permite ejecutar localmente tareas de enrutado y de extraccion de informacion con un consumo de memoria de 5,7 GB de pesos mas aproximadamente 0,3 GB de cache para un contexto de 32K, lo que lo hace apto para GPUs consumer de 12 GB. Ademas, los repositorios originales de la version 1.1 han sido cerrados por antdigital-ai, por lo que esta cuantizacion es una de las pocas vias publicas para reproducir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase `bailing_moe_v3`, con codigo personalizado) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y el autor advierte de no inferir el tamano a partir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (mencionada en la seccion de hardware de la model card) |
| Tipos de cuantizacion | NVFP4: pesos en 4 bits, activaciones en BF16, generada con ModelOpt |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM), 5,7 GB de tamano de repositorio |

## Arquitectura y entrenamiento

La arquitectura corresponde a `bailing_moe_v3`, un modelo de mezcla de expertos con implementacion de codigo personalizado (`custom_code`) que requiere confiar en el codigo remoto al cargarlo en vLLM. La model card no detalla el numero de expertos, la profundidad de la red ni el mecanismo de enrutado. El entrenamiento tampoco se describe: no hay informacion sobre volumen de tokens, composicion del dataset ni fases de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: Xylolabs partio de los pesos BF16/GGUF de antdigital-ai y aplico NVFP4 con ModelOpt, manteniendo las activaciones en BF16 para preservar la precision dinamica mientras reduce el peso de los parametros.

El modelo no incluye modo chat ni plantilla conversacional: la interfaz es un protocolo JSONL de una peticion por linea con campos `task` (`single`, `multi`, `extract`), `state`, `options`, `content` y `fields`. Las opciones se indexan desde 0 y los spans devueltos son offsets de caracteres sobre `content` con el final excluido. El parametro `--max-tokens` del script de referencia fija la longitud maxima de la peticion. En la comparativa de fidelidad frente a los pesos BF16 en FP32 sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino), la version NVFP4 obtiene una divergencia KL de 0,0245 en `single` y 0,0107 en `multi`, con una tasa de coincidencia de respuestas del 95,75 % y 82,00 % respectivamente, un F1 por caracter del 94,42 % y un F1 de span exacto del 64,70 %.

## Capacidades

- Seleccion de opcion unica (`single`): elige un indice entre las `options` propuestas para un `state` dado.
- Seleccion multiple (`multi`): devuelve un conjunto de indices entre las opciones.
- Extraccion de spans con nombre (`extract`): localiza entidades sobre `content` y devuelve offsets de caracteres; los campos pueden incluir una `description` para desambiguar.
- Procesamiento bilingue ingles y chino en las mismas tareas.
- Salida estrictamente estructurada en JSON, adecuada para consumo programatico.
- Ejecucion en vLLM con cuantizacion NVFP4 (requiere vLLM 0.36.0 segun el ejemplo del autor).
- No dispone de modo chat ni de generacion libre de texto.
- No se documentan tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Enrutado de solicitudes en un backend: el modelo recibe un `state` con el texto de la consulta y una lista cerrada de opciones (por ejemplo, `["tecnico","facturacion","cuenta"]`) y devuelve el indice correspondiente, lo que permite clasificar intenciones antes de invocar un modelo generativo mayor.
- Extraccion de campos en facturas y documentos logisticos: con `task: "extract"`, `content` y una lista de `fields` como `city`, `quantity` o `invoice_id`, devuelve los offsets exactos que se pueden usar para rellenar una base de datos o validar un formulario.
- Clasificacion de tickets en ingles y chino: `task: "multi"` admite devolver varias etiquetas por documento, util para catalogar incidencias con temas solapados.
- Preguntas de seleccion sobre texto estructurado: el ejemplo de la model card (`Which value is prime?` con opciones `["9","13","21"]`) muestra el uso como filtro de bajo coste para descartar candidatos antes de un推理 mas caro.
- Desambiguacion de entidades en pipelines de analisis: extrayendo spans con `description` semantica se pueden resolver referencias a ciudades, organizaciones o productos en lotes masivos.
- Servicio JSONL de alto rendimiento: al ser un modelo de pesos reducidos (5,7 GB) con respuestas de formato fijo, puede desplegarse en vLLM como paso previo en un pipeline de ingesta y procesar lotes con un solo JSON por linea.
- Evaluacion offline en entornos sin acceso a los pesos originales: dado que antdigital-ai ha cerrado los repositorios de la version 1.1, la cuantizacion permite reproducir las tareas de decision y extraccion en un 12 GB de VRAM.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad frente a los pesos BF16 en FP32 sobre 1.200 prompts (400 `single`, 400 `multi`, 400 `extract`, mitad ingles y mitad chino). No hay puntuaciones de benchmarks genericos como MMLU, HumanEval o GSM8K en la informacion disponible.

| Fichero | Tamano | KL single | KL multi | Acuerdo single | Acuerdo multi | F1 caracter | F1 span exacto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00 % | 93,50 % | 97,95 % | 84,83 % |
| Xylolabs Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75 % | 92,00 % | 97,06 % | 79,59 % |
| Xylolabs 5.18GB | 5,18 GB | 0,0148 | 0,0053 | 98,00 % | 87,75 % | 95,97 % | 73,08 % |
| **Xylolabs NVFP4** | **5,70 GB** | **0,0245** | **0,0107** | **95,75 %** | **82,00 %** | **94,42 %** | **64,70 %** |

Lectura de los datos: la version NVFP4 sacrifica sobre todo precision en la tarea de seleccion multiple y en el ajuste exacto de spans (64,70 % frente a 84,83 % del Q8_0), mientras que en extraccion a nivel de caracter se mantiene por encima del 94 %. Las filas GGUF proceden del repositorio de cuantizaciones de Xylolabs.

## Requisitos de hardware

- Peso de los pesos: 5,7 GB en formato NVFP4.
- Cache KV: aproximadamente 0,3 GB para una unica ventana de 32K.
- VRAM total recomendada: 12 GB, incluyendo los buffers de vLLM, segun indica el autor.
- GPU compatibles: cualquier GPU con soporte NVFP4 y al menos 12 GB de memoria; las consumer de gama alta contemporaneas encajan al nivel de memoria, aunque el soporte NVFP4 depende de la generacion de la tarjeta.
- Alternativas en el mismo repositorio de Xylolabs: Q8_0 (8,64 GB), Q5_K_M (5,96 GB), 5,18 GB, mas variantes MLX 8-bit y 4-bit para hardware Apple, que permiten bajar requisitos a costa de fidelidad.
- Despliegue: vLLM 0.36.0 o superior (dependencias del ejemplo: `tokenizers`, `safetensors`, `numpy`, `huggingface_hub`); para instalar se usa `hf download Xylolabs/LingDT-Decision-Fast-1.1-NVFP4 --local-dir LingDT-Decision-Fast-1.1-NVFP4` y se ejecuta `lingdt_request.py --backend vllm --model ... --max-tokens 768`.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de resultados de terceros sobre modelos comparables de la misma categoria (clasificacion por seleccion y extraccion de spans con salida JSON). La comparativa mas directa es entre formatos del propio modelo:

| Variante | Tamano | F1 span exacto | Acuerdo multi | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NVFP4 (esta) | 5,70 GB | 64,70 % | 82,00 % | Apache 2.0 | Hugging Face, vLLM |
| Q5_K_M | 5,96 GB | 79,59 % | 92,00 % | Apache 2.0 | Hugging Face, GGUF |
| Q8_0 | 8,64 GB | 84,83 % | 93,50 % | Apache 2.0 | Hugging Face, GGUF |
| MLX 4-bit | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Original BF16 | no disponible | referencia | referencia | Apache 2.0 | Repositorio original cerrado |

## Limitaciones y advertencias

- No existe modo chat: enviar prompts conversacionales o instrucciones libres no es un uso soportado; el modelo espera el esquema JSON de tres tareas.
- La tarea `multi` y el ajuste exacto de spans son los puntos mas degradados por la cuantizacion NVFP4 (82 % de acuerdo y 64,70 % de F1 exacto), por lo que en aplicaciones donde los offsets deban ser exactos conviene preferir Q5_K_M o Q8_0.
- Solo admite ingles y chino; no hay informacion sobre otros idiomas.
- El modelo es una cuantizacion de un modelo cuyos repositorios 1.1 ha cerrado antdigital-ai; el mantenimiento y las actualizaciones dependen de Xylolabs.
- Requiere `custom_code` (`bailing_moe_v3`), lo que implica cargar codigo remoto y confiar en el al publicar en produccion.
- La arquitectura es MoE: el recuento de parametros y activos no esta documentado, y el autor advierte explicitamente de no inferir el tamano a partir de los pesos.
- El recuento de parametros del repo no esta verificado.
- Riesgo de alucinacion en la extraccion de spans cuando el campo solicitado no existe en `content`; conviene validar que los offsets devueltos son coherentes y que el numero de respuestas coincide con el de peticiones.
- Licencia Apache 2.0, compatible con uso comercial, con las obligaciones habituales de atribucion y fichero NOTICE.
- No hay datos de latencia, throughput ni comportamiento en produccion a escala.

## Enlaces

- Ficha principal en Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Cuantizaciones GGUF del mismo modelo: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Version MLX 8-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/lingdt-decision-fast-1.1-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Resultados detallados de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
- Graficas de precision: accuracy-mean-kl-dark.png y accuracy-span-f1-dark.png en el repositorio de Hugging Face
