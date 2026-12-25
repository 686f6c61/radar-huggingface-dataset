# RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx

## Resumen

El modelo `RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` es una variante cuantizada a 4 bits en formato MLX del modelo base `google/gemma-4-E4B-it`, publicada por el usuario RobotoDS. Se trata de un ajuste QLoRA aplicado directamente sobre los pesos cuantizados del modelo original con el objetivo de recuperar la degradación de precisión que introduce la cuantización posterior al entrenamiento (PTQ) en tareas de tool calling y búsqueda multihop sobre documentos. El modelo está destinado a ejecutarse en dispositivos Apple Silicon, incluyendo iPads de 8 GB (por ejemplo, iPad Air M3) y Macs, dentro de aplicaciones como PDFAssistan o Eureka Buddy.

La relevancia de esta variante radica en que, según la model card, la cuantización naive a 4 bits hace caer el rendimiento del modelo base de 31/32 (96,9 %) a 27/32 (84,4 %) en una evaluación de 32 casos de book-agent. Mediante un ciclo de recuperación QLoRA de 60 pasos (rango 8, top 24 capas, lr 1.5e-5) fusionado de vuelta a 4 bits, el autor reporta una recuperación hasta 30/32 (93,8 %), con un consumo de 4,20 GB de RAM activa y una latencia media de aproximadamente 2,3 s, frente a los 10,45 s del modelo base con modo de razonamiento activado. El modelo incorpora las etiquetas de think en su flujo nativo (`gemma4Native`) y se distribuye bajo los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun modelo base `google/gemma-4-E4B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (q-bits=4, q-group-size=64) |
| Idiomas soportados | Bilingüe segun tags (`bilingual`, de uso en evaluacion EN+ES); idiomas oficiales no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Arquitectura basada en el modelo base `google/gemma-4-E4B-it`, del que no se proporcionan detalles estructurales en la informacion disponible. El proceso de adaptacion consiste en una cuantizacion a 4 bits en formato MLX (`q-bits=4`, `q-group-size=64`) seguida de una recuperacion mediante QLoRA aplicada directamente sobre los pesos cuantizados. Segun la model card, el ciclo de recuperacion emplea rango 8, se restringe a las 24 capas superiores, usa una tasa de aprendizaje de 1.5e-5 y consta de 60 pasos, con una evolucion de val_loss de 0,510 a 0,422. Posteriormente los adaptadores se fusionan de vuelta en los pesos de 4 bits.

El objetivo del ajuste es optimizar el comportamiento de tool calling nativo (`gemma4Native`) con las etiquetas de think desactivadas, asi como la busqueda multihop sobre libros, en el contexto de un flujo de RAG. No se indica el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales mas alla del ajuste supervisado con QLoRA. Tampoco se especifican innovaciones arquitectonicas propias de esta variante mas alla de la propia recuperacion QLoRA sobre pesos cuantizados.

## Capacidades

- Generacion de texto y razonamiento con el modo de razonamiento desactivado por defecto (Think OFF), orientado a baja latencia.
- Tool calling nativo (`gemma4Native`) con soporte declarado para 10 acciones distintas evaluadas en el caso de book-agent.
- Orquestacion de agentes y razonamiento multihop para busqueda y extraccion de informacion sobre documentos tipo libro.
- Integracion con flujos de RAG y busqueda (A: Search) en ingles y espanol (EN+ES), segun la evaluacion reportada.
- Capacidad de abstenerse de llamar herramientas cuando no corresponde (D: No-Tool, 6/6 en la evaluacion).
- Compatibilidad con cuantizacion de 4 bits MLX y ejecucion en Apple Silicon, incluidos iPads de 8 GB.
- Soporte del flujo con etiquetas de think heredado del modelo base, aunque el uso recomendado es con Think OFF.

## Casos de uso

- Asistente de lectura y busqueda sobre PDFs y libros: el modelo se utiliza en aplicaciones como PDFAssistan o Eureka Buddy para indexar y consultar libros, generando llamadas a herramientas de busqueda (RAG) con respuestas multihop. La evaluacion especifica de book-agent reporta 7/8 en la categoria multihop y abstencion, con latencia media de ~2,3 s.
- Ejecucion local en iPad de 8 GB: con 4,20 GB de RAM activa y un margen de aproximadamente 1,1 GB frente al limite Jetsam, permite ejecutar el agente junto a un modelo de embeddings como EmbeddingGemma 2 en un iPad Air M3.
- Agente conversacional con tool calling en ingles y espanol: la evaluacion de busqueda cubre EN+ES (7/8 en esta variante) y el modelo usa tool calling nativo en formato `gemma4Native`, adecuado para asistentes bilingues en Mac o iPad.
- Pipeline de automatizacion documental en macOS: por su bajo consumo de RAM (4,20 GB activa) y formato safetensors MLX, puede desplegarse junto a otras tareas locales en un Mac Apple Silicon sin competir por VRAM de GPU dedicada.
- Prototipado rapido de agentes de investigacion: el ciclo de Think OFF reduce la latencia (de 10,45 s a ~2,3 s segun la comparativa de la model card), lo que facilita iterar en flujos de investigacion sobre documentos con ciclos de espera cortos.
- Despliegue de asistentes con control de herramientas en entornos restringidos: con 10/10 en la evaluacion de acciones (C: All 10 Actions) y 6/6 en la decision de no usar herramienta, es apto para entornos donde las acciones del agente estan acotadas a un conjunto fijo de herramientas.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia de 32 casos de book-agent:

| Modelo / Modo | Overall | A: Busqueda (EN+ES) | B: Multihop y abstencion | C: 10 acciones | D: Sin herramienta | Disco / RAM activa | Latencia media |
|---|---|---|---|---|---|---|---|
| Base `gemma-4-E4B-it` (`.xml` + Think ON) | 29/32 (90,6 %) | 8/8 | 7/8 | 9/10 | 5/6 | ~5,0 GB / ~5,3 GB | 10,45 s |
| Base `gemma-4-E4B-it` (`gemma4Native` + Think OFF) | 26/32 (81,3 %) | 6/8 | 5/8 | 9/10 | 6/6 | 15 GB / 14,9 GB | 3,86 s |
| PTQ 4 bits sin recuperacion | 27/32 (84,4 %) | 7/8 | 5/8 | 9/10 | 6/6 | 3,9 GB / 4,20 GB | ~2,2 s |
| `RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` (Think OFF) | 30/32 (93,8 %) | 7/8 | 7/8 | 10/10 | 6/6 | 3,9 GB / 4,20 GB | ~2,3 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM activa estimada: 4,20 GB en formato 4 bits MLX (3,9 GB en disco), segun la model card.
- Dispositivos objetivo: Apple Silicon, incluyendo iPads de 8 GB (el autor menciona iPad Air M3) y iPads de 16 GB, asi como Macs Apple Silicon.
- Encaje en memoria de iPad de 8 GB: con 4,20 GB activos el autor indica ~1,1 GB de margen frente a Jetsam, ademas de ejecutarse junto a EmbeddingGemma 2.
- GPU dedicadas: no aplica de forma directa; el runtime MLX esta orientado a Apple Silicon. No hay datos en la informacion disponible sobre ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: formato MLX (libreria `mlx`), con integracion en aplicaciones como PDFAssistan o Eureka Buddy. No se indican soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia media reportada de ~2,3 s por peticion en la evaluacion de 32 casos (frente a 10,45 s del modelo base con Think ON). No se indica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Overall (32 casos) | RAM activa | Latencia media | Licencia |
|---|---|---|---|---|---|
| `RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` | 4 bits MLX con recuperacion QLoRA | 30/32 (93,8 %) | 4,20 GB | ~2,3 s | Gemma Terms of Use |
| `google/gemma-4-E4B-it` (`.xml` + Think ON) | Base, sin cuantizar | 29/32 (90,6 %) | ~5,3 GB | 10,45 s | Gemma Terms of Use |
| `google/gemma-4-E4B-it` (`gemma4Native` + Think OFF) | Base, sin cuantizar | 26/32 (81,3 %) | 14,9 GB | 3,86 s | Gemma Terms of Use |
| PTQ 4 bits sin recuperacion | 4 bits MLX sin ajuste | 27/32 (84,4 %) | 4,20 GB | ~2,2 s | Gemma Terms of Use |

No se dispone de informacion sobre otros modelos comparables fuera del ecosistema Gemma 4 en la informacion proporcionada. La comparativa se restringe a las cuatro configuraciones evaluadas por el autor en el mismo conjunto de 32 casos.

## Limitaciones y advertencias

- Los resultados reportados provienen de una evaluacion propia de 32 casos sobre tareas de book-agent, no de benchmarks estandarizados ni de terceros; la varianza estadistica sobre una muestra tan pequena es alta.
- El ajuste QLoRA se ha realizado sobre un flujo de 60 pasos y 24 capas concretas, lo que puede sesgar el modelo hacia las tareas de book-agent y RAG evaluadas y degradar su comportamiento general fuera de ese dominio.
- El modo recomendado es Think OFF (`gemma4Native`); el rendimiento con las etiquetas de think activadas no se reporta para esta variante cuantizada.
- No se dispone de datos sobre sesgos, toxicidad, idiomas oficiales ni comportamiento fuera del contexto bilingue EN+ES evaluado.
- Uso comercial sujeto a los Gemma Terms of Use, con las restricciones y obligaciones de atribucion que establece dicha licencia.
- No se proporciona la longitud de contexto ni el tamano real de parametros, por lo que la planificacion de memoria para contextos largos no puede validarse con los datos disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin verificacion independiente de los resultados.
- La pestana de pipeline no esta disponible, por lo que no se confirma su clasificacion automatica en la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
