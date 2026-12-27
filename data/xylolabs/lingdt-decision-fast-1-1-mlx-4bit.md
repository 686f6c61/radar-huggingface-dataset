# Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit

## Resumen

LingDT-Decision-Fast-1.1-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo LingDT-Decision-Fast-1.1, desarrollado originalmente por antdigital-ai y redistribuido por Xylolabs. No es un modelo conversacional: es un modelo de decision especializado en dos tareas concretas, elegir entre opciones (single y multi) y extraer spans con nombre (information extraction) en texto en ingles y chino. Su arquitectura es `bailing_moe_v3`, una variante MoE, y la version cuantizada ocupa 5,42 GB en el repositorio.

La relevancia de esta ficha radica en que antdigital-ai cerro los repositorios de la version 1.1, por lo que esta cuantizacion de Xylolabs, generada a partir de los pesos BF16 GGUF originales, es una de las pocas formas de ejecutar el modelo en hardware Apple con MLX. El modelo no tiene modo chat y se invoca mediante peticiones JSONL con un formato estricto de entrada y salida.

La cuantizacion a 4 bits introduce una degradacion medible frente a los pesos BF16 en FP32: el acuerdo en tareas single cae al 96,75 % y el F1 de span exacto al 66,47 %, segun la evaluacion de 1.200 prompts publicada por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el repositorio tambien ofrece GGUF, MLX 8-bit y NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe_v3`, una variante de mezcla de expertos (MoE) identificada en los tags del repositorio. No se dispone de informacion sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es `antdigital-ai/LingDT-Decision-Fast-1.1`, cuyos repositorios de la version 1.1 han sido cerrados por el autor original.

La cuantizacion MLX 4-bit fue generada por Xylolabs a partir de los pesos BF16 GGUF de antdigital-ai. El repositorio incluye un script `lingdt_request.py` que acepta peticiones JSONL con tareas `single`, `multi` y `extract`. En la tarea `extract`, los campos pueden incluir una descripcion y los spans se devuelven como offsets de caracteres sobre el campo `content`, con el fin excluido. Segun la model card, el modelo se ejecuto con un prompt por tarea sobre la build de CPU de MLX para Linux y no se ha probado aun en un Mac.

## Capacidades

- Seleccion de una opcion entre varias (`single`): el modelo recibe un estado y una lista de opciones y devuelve el indice de la opcion correcta, contado desde 0.
- Seleccion multiple (`multi`): devuelve el conjunto de indices de las opciones correctas.
- Extraccion de spans con nombre (`extract`): identifica fragmentos de texto correspondientes a campos definidos, con offsets de caracteres y soporte opcional de descripcion por campo.
- Procesamiento bilingue: ingles y chino.
- Sin modo chat: no mantiene conversaciones ni genera texto libre; solo responde a peticiones estructuradas.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de intenciones en pipelines de atencion al cliente: se envia el mensaje del usuario como `state` y una lista cerrada de intenciones como `options`; el modelo devuelve el indice de la intencion, lo que permite enrutar la conversacion sin generar texto libre.
- Extraccion de entidades en documentos logisticos: con la tarea `extract` y campos como `city`, `quantity` o `address`, el modelo devuelve offsets de caracteres que se pueden usar para poblar bases de datos o formularios.
- Moderacion de contenido con etiquetas predefinidas: la tarea `multi` permite marcar varias categorias de riesgo sobre un texto en ingles o chino en una sola pasada.
- Enriquecimiento de datos para entrenamiento: extraccion masiva de spans sobre corpus bilingues para construir datasets etiquetados de forma automatica, aprovechando la salida estructurada en JSONL.
- Validacion de respuestas en sistemas de preguntas y respuestas: dado un enunciado y un conjunto de candidatos, el modelo selecciona la opcion correcta, util como filtro barato antes de un modelo generativo mayor.
- Procesamiento local en Apple Silicon: al estar en formato MLX 4-bit y ocupar 5,42 GB, puede ejecutarse en un Mac con memoria unificada suficiente para tareas de extraccion y clasificacion sin depender de la nube.
- Normalizacion de campos en formularios: extraccion de valores concretos (ciudades, cantidades, nombres) de texto libre en ingles y chino para su volcado a estructuras tabulares.

## Benchmarks y rendimiento

Evaluacion sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino) comparada con las respuestas de los pesos BF16 de antdigital-ai en FP32. KL mas bajo es mejor.

| Archivo | Tamano | Single KL | Multi KL | Single agreement | Multi agreement | Character F1 | Exact-span F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00 % | 93,50 % | 97,95 % | 84,83 % |
| antdigital-ai Q8_0 | 8,64 GB | 0,0042 | 0,0019 | 99,00 % | 94,75 % | 97,66 % | 83,96 % |
| Xylolabs Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75 % | 92,00 % | 97,06 % | 79,59 % |
| antdigital-ai Q5_K_M | 5,96 GB | 0,0130 | 0,0055 | 98,25 % | 87,75 % | 96,29 % | 74,31 % |
| Xylolabs 5,18 GB | 5,18 GB | 0,0148 | 0,0053 | 98,00 % | 87,75 % | 95,97 % | 73,08 % |
| antdigital-ai Q4_K_M | 5,18 GB | 0,0269 | 0,0108 | 96,00 % | 83,00 % | 94,80 % | 67,65 % |
| Xylolabs MLX 4-bit | 5,42 GB | 0,0212 | 0,0095 | 96,75 % | 80,00 % | 94,78 % | 66,47 % |

Los datos de las filas GGUF provienen del repositorio GGUF de Xylolabs y de los archivos propios de antdigital-ai. La model card enlaza tambien `BENCHMARKS.md` con la tasa de acierto de los archivos, no incluida en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 5,42 GB en pesos 4-bit; se necesita margen adicional para el contexto y las estructuras de inferencia.
- GPU recomendadas: no se especifican GPU concretas; el formato MLX esta orientado a Apple Silicon (memoria unificada). La model card indica que se ejecuto sobre la build de CPU de MLX para Linux, no en un Mac.
- Cabe en GPU de consumo: no hay datos especificos para GPU NVIDIA o AMD; al ser MLX, la ruta natural es Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm==0.32.2` y `mlx==0.33.0`, con el script `lingdt_request.py` incluido en el repositorio. Existen variantes GGUF (compatibles con llama.cpp), MLX 8-bit y NVFP4 en repositorios separados de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs LingDT-Decision-Fast-1.1-MLX-4bit | no disponible | no disponible | Single agreement 96,75 %, Exact-span F1 66,47 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs LingDT-Decision-Fast-1.1-MLX-8bit | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs LingDT-Decision-Fast-1.1-GGUF | no disponible | no disponible | Q8_0: Exact-span F1 84,83 %; Q5_K_M: 79,59 % | Apache 2.0 | Hugging Face (GGUF) |
| antdigital-ai LingDT-Decision-Fast-1.1 (BF16) | no disponible | no disponible | Referencia de evaluacion en FP32 | Apache 2.0 | Repositorios cerrados por el autor |

No se dispone de datos de modelos comparables de otros autores para esta tarea concreta de decision y extraccion de spans.

## Limitaciones y advertencias

- No tiene modo chat: no admite generacion de texto libre ni conversaciones multi-turno; solo responde a peticiones JSONL con tareas `single`, `multi` o `extract`.
- La cuantizacion 4-bit degrada el rendimiento frente a BF16: el acuerdo en tareas multi baja al 80,00 % y el F1 de span exacto al 66,47 %, lo que puede ser insuficiente para extraccion precisa en produccion.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- Los repositorios originales de la version 1.1 de antdigital-ai estan cerrados, lo que limita la trazabilidad y el soporte del modelo base.
- La model card indica que el modelo se ejecuto sobre la build de CPU de MLX para Linux y no se ha probado en un Mac, por lo que el soporte en Apple Silicon no esta verificado por el autor de la cuantizacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en las tareas de decision ni longitud de contexto soportada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por las condiciones de redistribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Variante GGUF: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Variante NVFP4: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- Benchmarks detallados: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit/blob/main/NOTICE
