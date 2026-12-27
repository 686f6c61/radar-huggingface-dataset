# spacecatjp/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta y cuantizado por spacecatjp. El modelo base es un transformer de 27.854.794.240 parametros (aproximadamente 27,85 mil millones) con capacidad de entrada de imagen y texto, orientado a tareas conversacionales y de razonamiento, segun los metadatos del Hub (pipeline `image-text-to-text`).

El repositorio publica 15 variantes GGUF de texto (desde Q3_K_S de 12,512 GB hasta Q8_0 de 29,613 GB) mas un proyector multimodal `mmproj` en F16 de 3,85 GB, creadas con llama.cpp b13717 y matrices de importancia (imatrix) propias y de Unsloth. Incluye una variante especial `Q3-protect` optimizada para presupuestos de 16 GB de VRAM, y una variante NVFP4 a partir del checkpoint NVFP4 de Meta.

Su relevancia practica radica en que permite ejecutar un modelo de ~28B con vision en GPUs de consumo (16-32 GB) mediante cuantizacion agresiva, con mediciones reales en una RTX 5090 sobre una bateria de tareas SQLite y datos de divergencia KL frente al BF16. El repositorio ocupa 265,6 GB y acumula 1.453 descargas desde su creacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), no disponible el detalle exacto |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en las pruebas se usaron 4.608 y 9.216 tokens de contexto por slot) |
| Tipos de cuantizacion | GGUF: Q3_K_S, Q3_K_S-IM, Q3-protect, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, UIM (Q3_K_S-UIM, Q4_K_M-UIM, Q5_K_M-UIM, Q6_K-UIM), Mix-IQ4_XS, Mix-Q4_K_XL y NVFP4; proyector mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no disponible (BF16 y NVFP4 segun la model card) |

## Arquitectura y entrenamiento

La model card disponible corresponde al repositorio de cuantizacion, no al modelo base, por lo que no detalla la arquitectura interna del transformer de Meta ni los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF, DPO u otras fases de alineacion): esos datos no estan disponibles en la informacion proporcionada. Lo que si se documenta es que el modelo acepta entrada de imagen y texto (`image-text-to-text`) y que dispone de un modo de razonamiento configurable por peticion (niveles `medium` y `xhigh`), cuyo presupuesto de salida incluye los tokens de razonamiento.

En cuanto al proceso de cuantizacion, spacecatjp cuantizo directamente su propia conversion a BF16 del checkpoint original de Meta con llama.cpp b13717. Las variantes con sufijo IM usan una matriz de importancia propia (calibracion de spacecatjp) y las UIM usan los presets de llama.cpp b13683 con la matriz de importancia de Unsloth. La variante especial `Q3-protect` aplica una mezcla de precision: 104 pesos K/V de atencion en Q5_K, el embedding de entrada en Q4_K, la capa de salida en Q6_K, 312 tensores Q3_K y 313 tensores F32. Frente a Q3_K_S-IM, y por unas 224 MB adicionales, la divergencia KL media reportada frente a BF16 baja de 0,086599 a 0,074316 y la concordancia top-1 sube de 92,026% a 93,203% en las mismas 1.530 posiciones de codigo Python (PPL de 2,828012 para Q3-protect). Las variantes Mix parten tambien de la conversion BF16 propia, aunque la descripcion de su receta queda cortada en la model card.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Comprension de imagenes junto con texto mediante el proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-F16.gguf` (3,85 GB).
- Razonamiento con presupuesto configurable: niveles de esfuerzo `medium` (por ejemplo, 4.096 tokens de salida) y `xhigh` (8.192 tokens), segun la model card.
- Generacion de codigo SQL y tareas de bases de datos SQLite (bateria `muse-sql-v1` de 8 tareas con verificacion de filas y orden).
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`) y con llama.cpp.
- Decodificacion especulativa mediante el asistente drafter `ggml-org/Muse-Glimmer-1.5-30B-GGUF` DFlash-2 Q4_0, probado en un slot unico con 8 tokens de borrador.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni el detalle de cobertura multilingue.

## Casos de uso

- Ejecucion local en GPU de 24 GB: con Q4_K_M (16,935 GB de archivo) se puede servir texto e imagenes en una RTX 4090 o RTX 5090 con margen para el contexto y el proyector mmproj; la model card recomienda Q5_K_M para texto y Q4_K_M para imagenes a 8K de contexto en 24 GB.
- Despliegue en GPU de 16 GB: la variante Q3_K_S-IM o Q3-protect (12,5-12,7 GB) permite inferencia de texto; para imagen se indica Q3_K_S-IM con la opcion `--no-mmproj-offload`. Como referencia, con drafter especulativo activo la lectura maxima de VRAM tras respuesta fue de 15.902 MiB en una RTX 5090, aunque no se probo en una GPU fisica de 16 GB.
- Asistente de SQLite y bases de datos: la bateria de pruebas da 8/8 tareas SQLite resueltas con Q3-protect, Q3_K_M, Q5_K_M, Q6_K, Q8_0, las cuatro UIM y las variantes Mix-Q4_K_XL y NVFP4 en modo `medium`, con tiempos de 27,78 s (Mix-IQ4_XS) a 61,81 s (Q8_0) para ocho peticiones concurrentes sobre una RTX 5090.
- Documentos con imagenes: escaner de facturas, capturas de pantalla o figuras tecnicas en un pipeline local con llama.cpp, usando el mmproj F16 y contexto de 8K con Q4_K_M en 24 GB o Q6_K en 32 GB.
- Inferencia serverless o en endpoints gestionados: la etiqueta `endpoints_compatible` permite publicar variantes GGUF a traves de la infraestructura de endpoints de Hugging Face sin gestionar el hardware propio.
- Optimizacion de costes con decodificacion especulativa: emparejando la variante cuantizada con el drafter DFlash-2 Q4_0 se obtiene un modo de baja latencia para cargas de un solo slot, util en asistentes interactivos.
- Evaluacion y experimentacion academica: las recetas reproducibles (imatrix propia, UIM, Mix, Q3-protect) y las metricas de KL y concordancia top-1 permiten estudiar el impacto de la cuantizacion a 3-4 bits sobre un modelo multimodal de ~28B en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica una evaluacion propia de 8 tareas SQLite concurrentes (`muse-sql-v1`) en Windows, RTX 5090, llama.cpp b13717, Flash Attention, temperatura 0 y semilla 1. Los tiempos incluyen la correccion y excluyen la carga del modelo.

| GGUF | Tamano (GB) | medium 4096 | xhigh 8192 |
|---|---:|---:|---:|
| Q3_K_S | 12,512 | 7/8 · 62,01 s | 8/8 · 178,54 s |
| Q3_K_S-IM | 12,512 | 7/8 · 61,59 s | 8/8 · 116,21 s |
| Q3-protect | 12,737 | 8/8 · 56,00 s | 8/8 · 113,90 s |
| Q3_K_M | 13,681 | 8/8 · 40,40 s | 8/8 · 104,85 s |
| Q4_K_M | 16,935 | 7/8 · 35,08 s | 8/8 · 107,88 s |
| Q5_K_M | 19,811 | 8/8 · 47,00 s | 8/8 · 79,14 s |
| Q6_K | 22,867 | 8/8 · 50,62 s | 8/8 · 92,30 s |
| Q8_0 | 29,613 | 8/8 · 61,81 s | 8/8 · 113,52 s |
| Q3_K_S-UIM | 12,512 | 7/8 · 45,06 s | 8/8 · 168,64 s |
| Q4_K_M-UIM | 16,935 | 8/8 · 38,62 s | 8/8 · 81,42 s |
| Q5_K_M-UIM | 19,811 | 8/8 · 33,77 s | 8/8 · 102,85 s |
| Q6_K-UIM | 22,867 | 8/8 · 61,09 s | 8/8 · 80,15 s |
| Mix-IQ4_XS | 15,679 | 8/8 · 27,78 s | 7/8 · 94,09 s |
| Mix-Q4_K_XL | 15,686 | 8/8 · 29,74 s | 8/8 · 85,95 s |
| NVFP4 | 17,620 | 8/8 · 35,40 s | 8/8 · 75,86 s |

El propio autor advierte de que son resultados de muestra pequena, no latencias de peticion unica ni un ranking general. Aparte, se reportan metricas de fidelidad frente a BF16 en 1.530 posiciones de codigo Python: Q3_K_S-IM con KL 0,086599 y top-1 92,026%; Q3-protect con KL 0,074316, top-1 93,203% y PPL 2,828012.

## Requisitos de hardware

- VRAM segun la tabla del autor: 16 GB (Q3_K_S-IM o Q3-protect para texto; imagenes solo con Q3_K_S-IM y `--no-mmproj-offload`), 24 GB (Q5_K_M para texto, Q4_K_M para imagenes a 8K), 32 GB (Q6_K con margen o Q8_0 para maxima fidelidad en texto; Q6_K para imagenes).
- Proyector multimodal: `mmproj-Muse-Glimmer-1.5-30B-F16.gguf`, 3,85 GB adicionales.
- GPU de referencia: todas las mediciones se hicieron en una unica RTX 5090; las cifras de 16 y 24 GB son estimaciones del autor, no mediciones. Con el drafter especulativo y contexto 9.216 la lectura maxima de VRAM tras respuesta fue de 15.902 MiB.
- GPU de consumo: si, en el rango de 16 a 32 GB, dependiendo de la cuantizacion elegida; no se han publicado pruebas en GPUs de gama media o en A100/H100.
- Despliegue: llama.cpp (b13717, con Flash Attention) es el runtime documentado; tambien hay compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, Ollama ni TGI.
- Latencia: los tiempos de la tabla corresponden a ocho peticiones SQLite concurrentes, de 27,78 s a 61,81 s en modo `medium` y de 75,86 s a 178,54 s en `xhigh`; no se publica throughput por token ni latencia de peticion unica.
- Ajuste practico: la card recomienda partir de `medium` con 4.096 tokens de salida para SQL y subir a `xhigh` con 8.192 si el razonamiento agota el presupuesto, reservando contexto para el prompt (por ejemplo `-c 9216 -np 1`).
- Espacio en disco: el repositorio completo ocupa 265,6 GB, pero basta con descargar un archivo GGUF (12,5-29,6 GB) mas el mmproj si se quiere vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (spacecatjp) | 27,85B | no disponible | GGUF (15 variantes + mmproj) | Apache-2.0 | Mediciones en RTX 5090; 8/8 en SQLite con casi todas las variantes |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 27,85B | no disponible | Peso completo | Apache-2.0 (heredada) | Fuente de la cuantizacion; sin datos de rendimiento en la informacion disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 27,85B | no disponible | NVFP4 | Apache-2.0 (heredada) | Checkpoint NVFP4 de Meta del que parte la variante NVFP4 |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | GGUF con matriz de importancia | Apache-2.0 (heredada) | Usado como fuente de la imatrix para las variantes UIM |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF (DFlash-2 Q4_0) | no disponible | no disponible | GGUF (drafter) | no disponible | Asistente de decodificacion especulativa citado en la model card |

No se han identificado en la informacion disponible modelos comparables de otros autores de la misma categoria o tamano, por lo que las alternativas listadas son variantes o derivados del mismo modelo base.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo en la model card; al ser cuantizaciones de un modelo de Meta, hereda los sesgos del modelo base.
- Alucinacion y fiabilidad: la evaluacion publicada se limita a 8 tareas SQLite y a 1.530 posiciones de codigo Python; el propio autor advierte de que son muestras pequenas y no una clasificacion general. En modo `medium`, varias variantes fallan una de las 8 tareas (Q3_K_S, Q3_K_S-IM, Q3_K_S-UIM y Q4_K_M); en `xhigh`, Mix-IQ4_XS cae a 7/8.
- Razonamiento y presupuesto de salida: el presupuesto de salida incluye los tokens de razonamiento, por lo que un limite bajo puede truncar la respuesta final; el autor recomienda `xhigh` con 8.192 tokens cuando `medium` no basta.
- Contexto: no se especifica la longitud de contexto nativa del modelo; las pruebas usaron 4.608 y 9.216 tokens por slot. No se indica el coste en memoria del cache KV para contextos mayores.
- Vision: no se probo la entrada de imagen con la variante Q3-protect ni en una GPU fisica de 16 GB; la combinacion de imagenes y 16 GB solo esta soportada segun la tabla con Q3_K_S-IM y `--no-mmproj-offload`.
- Hardware: las cifras de 16 y 24 GB son estimaciones no medidas; todas las mediciones se hicieron en RTX 5090 con llama.cpp b13717 en Windows y con uso de escritorio incluido en el pico, por lo que las cifras pueden variar en otros entornos. La VRAM reportada con drafter (15.902 MiB) deja muy poco margen en una GPU de 16 GB.
- Licencia: Apache-2.0 (segun el Hub y la model card), permisiva para uso comercial; conviene verificar los pesos del modelo base de Meta antes de un uso comercial, ya que su licencia no esta confirmada en la informacion disponible.
- Idiomas: los idiomas soportados figuran como no disponibles; no se garantiza cobertura de castellano mas alla de la que tenga el modelo base.
- Repositorio: ocupa 265,6 GB en total; hay que descargar solo el archivo GGUF deseado y el proyector mmproj si se necesita vision. El README presenta los enlaces en ingles y japones, sin version en castellano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Repositorio de construccion y evaluacion: https://github.com/spacecatjp/muse-glimmer-1.5-30b-gguf
- Sumas de verificacion SHA-256: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- README en japones: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/README.ja.md
- Proyector multimodal mmproj F16: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-F16.gguf
- Matriz de importancia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a
- Drafter especulativo DFlash-2 Q4_0: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
