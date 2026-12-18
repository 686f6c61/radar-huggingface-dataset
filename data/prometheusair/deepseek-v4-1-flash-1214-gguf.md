# prometheusAIR/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, un modelo multimodal (image-text-to-text) de arquitectura Mixture-of-Experts desarrollado por DeepSeek y cuantizado por el usuario prometheusAIR. El modelo base esta disenado para tareas de razonamiento, generacion de codigo, tool use y comprension de imagenes, e incorpora un mecanismo propietario de "engram" (tablas de memoria asociativa de gran tamano) junto con un proyector de vision.

La relevancia de esta publicacion radica en que ofrece cuantizaciones de 2 y 3 bits (IQ2_XXS, IQ2_XS, IQ3_XXS) calibradas con imatrix que reducen un modelo de ~748.000 millones de parametros a entre 346 y 388 GiB, ejecutables en llama.cpp estandar (build b13176 o superior) sin necesidad de forks. Incluye tambien el proyector de vision en BF16 y el fichero imatrix, con recetas de cuantizacion detalladas por grupo de tensores y metricas de divergencia KL frente a una referencia.

El modelo esta publicado bajo licencia MIT y su repo ocupa 746,8 GB. Las cuantizaciones estan orientadas a despliegues de alta capacidad (multiples GPUs de datacenter o configuraciones hibridas GPU+RAM con NVMe para las tablas engram).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con mecanismo engram y proyector de vision; layout GGUF `deepseek41` |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (validado a 256K en la configuracion de referencia); ejemplo de ejecucion con 65.536 |
| Tipos de cuantizacion | IQ3_XXS, IQ2_XS, IQ2_XXS (expertos enrutados); Q8_0, BF16 y F32 en otros grupos de tensores; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multi-shard, 10 ficheros por cuantizacion) + `mmproj` BF16 + imatrix GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 748.494.643.824 parametros totales. La model card de la cuantizacion revela detalles estructurales relevantes: existen 80 tensores de gate/up de expertos enrutados y 40 tensores de down, repartidos en al menos 36 capas (se mencionan capas hasta la 35 en las recetas). Ademas incorpora un "shared expert", un "indexer" con query/key/projection, un "compressor", un "router", un modulo "mHC", "engram gate", "attention sinks" y normas. Las tablas engram tienen 2 x 384 millones de filas x 256 dimensiones y se almacenan en un shard independiente de 194,6 GiB que se mapea en memoria y se lee bajo demanda desde disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion emplea calibracion imatrix y una receta diferenciada por grupo de tensores: los expertos enrutados (93-95% de los bytes no-engram) usan IQ3_XXS/IQ2_XS/IQ2_XXS, mientras que atencion, expert compartido, indexer query y proyeccion KV de engram usan Q8_0; el compresor y las claves/proyecciones del indexer se mantienen en BF16; router, mHC, engram gate, attention sinks y normas en F32; y `token_embd` y `output` en BF16. Las tablas engram se cuantizan a Q8_0 a partir de los valores FP8 de la release.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think), con presupuesto de razonamiento configurable (`--reasoning-budget`, 4096 tokens en el ejemplo) y posibilidad de desactivarlo por peticion mediante `enable_thinking: false`.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector de vision `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`.
- Tool use / function calling, segun los tags del modelo (`tool-use`).
- Capacidades de agente y razonamiento multi-paso, con plantilla de chat oficial de DeepSeek (`chat_template.jinja`) sin modificar.
- Contexto largo de hasta 262.144 tokens, validado en la configuracion de referencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de conversacion multi-turno (`conversational`).

## Casos de uso

- Razonamiento complejo con contexto largo: el modelo admite hasta 262K tokens, lo que permite alimentar documentos extensos (informes, expedientes, bases de codigo completas) y mantener el hilo de razonamiento con el modo thinking activado.
- Analisis de imagenes en pipelines documentales: usando `--mmproj`, se pueden procesar capturas, diagramas o paginas escaneadas junto con texto para extraccion de informacion estructurada.
- Agentes con tool calling: los tags `tool-use` y la plantilla de chat oficial permiten integrar el modelo en frameworks de agentes que invocan funciones externas, con razonamiento multi-paso.
- Asistencia a la programacion en entornos de desarrollo: el modelo puede generar y revisar codigo con ventanas de contexto muy amplias, adecuado para repositorios grandes.
- Despliegue self-hosted en infraestructura de datacenter: al ejecutarse en llama.cpp estandar (b13176+), encaja en entornos con GPUs de 96 GB (RTX PRO 6000 Blackwell) mas RAM DDR5 y NVMe para las tablas engram.
- Investigacion en cuantizacion extrema: las recetas por grupo de tensores y las metricas de divergencia KL publicadas sirven como referencia reproducible para estudiar el impacto de cuantizaciones de 2-3 bits en MoE de gran escala.
- Atencion al cliente o asistentes conversacionales de dominio amplio: la combinacion de contexto largo, modo thinking y tool use permite gestionar conversaciones multi-turno con acceso a herramientas y documentacion extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de calidad de la cuantizacion frente a una referencia GGUF (expertos MXFP4 bit-exactos, tronco FP8 ampliado a BF16, tablas engram en Q8_0), evaluadas en wikitext-2 test (40 chunks de 4096 tokens):

| Metrica | IQ3_XXS | IQ2_XS | IQ2_XXS |
|---|---|---|---|
| Divergencia KL media | 0,110 | 0,147 | 0,184 |
| Divergencia KL mediana | 0,023 | 0,033 | 0,047 |
| Mismo token top-1 | 89,2% | 87,5% | 86,0% |
| Perplejidad vs referencia | +4,3% | +8,5% | +11,5% |

## Requisitos de hardware

- VRAM/RAM para pesos: IQ3_XXS 194,0 GiB; IQ2_XS 171,9 GiB; IQ2_XXS 152,1 GiB (pesos a retener en VRAM + RAM). El shard de engram (194,6 GiB) se mapea en memoria y se lee de disco bajo demanda, por lo que ocupa disco, no RAM.
- Almacenamiento: 388,6 GiB (IQ3_XXS), 366,4 GiB (IQ2_XS) o 346,6 GiB (IQ2_XXS) para los ficheros GGUF; 0,9 GiB para el proyector de vision; 1,5 GiB para el imatrix. El repo completo ocupa 746,8 GB.
- Configuracion de referencia validada: RTX PRO 6000 Blackwell 96 GB (GPU0) + RTX 5070 Ti 16 GB (GPU1), Ryzen 9 9950X3D, 128 GB DDR5, con el shard engram en NVMe RAID. Con IQ3_XXS a 256K de contexto y vision: 90.202 MiB usados en GPU0 y 9.168 MiB en GPU1 tras la carga; pico de 90.536 MiB en GPU0 durante el escalon de 255K.
- No cabe en GPUs de consumo individuales: incluso la cuantizacion mas agresiva (IQ2_XXS) requiere 152 GiB de pesos, por lo que es necesario repartir entre varias GPUs y RAM del sistema.
- Opciones de despliegue: llama.cpp estandar (build b13176 o superior) mediante `llama-server`, con soporte de `--fit` por defecto para colocar en RAM lo que no entra en GPU, `-ncmoe` para mantener expertos en RAM, `-ot` para reglas de colocacion por tensor y `--tensor-split`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la cuantizacion IQ3_XXS fue la unica validada con colocacion explicita; con una sola GPU o cuantizaciones menores funciona el comando por defecto con `--fit`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 748,5 mil millones | hasta 262.144 tokens | MIT | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214-GGUF (esta ficha) | 748,5 mil millones | hasta 262.144 tokens | MIT | Hugging Face (`prometheusAIR/DeepSeek-V4.1-Flash-1214-GGUF`) |
| DeepSeek-V4.1-Flash-1017-GGUF (release anterior del mismo autor) | no disponible | no disponible | MIT | Hugging Face, requiere fork de llama.cpp |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: la perplejidad aumenta entre un 4,3% (IQ3_XXS) y un 11,5% (IQ2_XXS) respecto a la referencia, con divergencia KL media de hasta 0,184.
- El campo `general.file_type` de los GGUF informa de `Q8_0` pese a que los expertos estan en IQ2/IQ3; hay que fiarse de la tabla de recetas y no de la etiqueta del Hub.
- El shard de engram (194,6 GiB) debe mantenerse en disco rapido (NVMe) y con carga mapeada en memoria; cargarlo en RAM anadiria ~195 GiB adicionales.
- La descarga de ficheros de ese tamano requiere Xet (`hf_xet`), el valor por defecto de `hf download` / `huggingface_hub`.
- El modo thinking esta activado por defecto y consume tokens de contexto; conviene fijar `--reasoning-budget` o desactivarlo por peticion.
- La colocacion explicita de tensores solo se valido para IQ3_XXS; con otras cuantizaciones o una sola GPU hay que confiar en el `--fit` por defecto.
- El repositorio ocupa 746,8 GB y las cuantizaciones individuales entre 346 y 388 GiB, lo que exige infraestructura de almacenamiento y memoria muy superior a la de un equipo de consumo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso mas alla de la licencia MIT.
- La fecha de creacion del repositorio (diciembre de 2026) y el numero de descargas (2.280) indican una publicacion muy reciente con validacion limitada por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prometheusAIR/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release anterior del cuantizador: https://huggingface.co/prometheusAIR/DeepSeek-V4.1-Flash-1017-GGUF
- Proyecto llama.cpp (build b13176 o superior): no se proporciona enlace en la informacion disponible
