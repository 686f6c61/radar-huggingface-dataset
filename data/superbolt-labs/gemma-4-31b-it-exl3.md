# superbolt-labs/gemma-4-31B-it-EXL3

## Resumen

SuperBolt EXL3-SC es una cuantizacion del modelo multimodal `google/gemma-4-31B-it` publicada por SuperBolt Labs el 24 de diciembre de 2026. Reduce el peso original en BF16 (57,18 GiB de VRAM) hasta un rango de 9,52 a 14,64 GiB segun la variante de bits por peso (2,50 a 4,00 bpw), manteniendo el pipeline image-text-to-text de Gemma 4 31B Instruct.

La cuantizacion emplea el formato EXL3 de ExLlamaV3 combinado con una asignacion convexa-optima por tensor guiada por sensibilidad KL (LDLQ-shaped per-tensor KL sensitivity, con las etapas `sc_trace`, `sc_measure --shaped` y `sc_optimize --alpha 2.0`), ademas de embeddings, `lm_head` y torre de vision en 6 bits. El resultado se distribuye en cuatro ramas (4,00 / 3,50 / 3,00 / 2,50 bpw) con verificacion KLD frente al BF16 de referencia (PPL 1,1817, ruido de suelo KLD 0,00019 y Top-1 99,70 %).

Su relevancia practica es inmediata: permite servir un Gemma 4 31B multimodal en GPUs de 16 y 24-32 GiB, con rendimiento medido en una RTX 5090 de 62,7 a 85,2 tok/s en decodificacion, mediante ExLlamaV3/TabbyAPI, o con extensiones de terceros para vLLM y SGLang. El repositorio figura con 0 descargas y 0 me gusta, tamano 0,0 GB y no publica idiomas explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | heredada de google/gemma-4-31B-it (familia Gemma 4, transformer multimodal; arquitectura interna no detallada en la model card) |
| Parametros totales | 31B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base y los benchmarks de velocidad se miden a 4K y 32K tokens) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) con calibracion KL por tensor; ramas 4,00 bpw_sc (main), 3,50 bpw, 3,00 bpw y 2,50 bpw; embeddings, `lm_head` y torre de vision a 6 bits |
| Idiomas soportados | no disponible en la model card (heredados de google/gemma-4-31B-it) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | EXL3 (formato propietario de ExLlamaV3; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo desde cero: cuantiza `google/gemma-4-31B-it`. El modelo base es un Gemma 4 de 31B de parametros en version Instruct con capacidad multimodal image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovacion del release reside en el procedimiento de cuantizacion. SuperBolt Labs aplica asignacion convexa-optima de bits por tensor guiada por sensibilidad KL en tres pasos (`sc_trace`, `sc_measure --shaped` y `sc_optimize --alpha 2.0`), con traza LDLQ-shaped, y mantiene embeddings, `lm_head` y la torre de vision en 6 bits para preservar la calidad multimodal. El resultado se evalua contra la referencia BF16 (PPL 1,1817; suelo de ruido KLD 0,00019 y Top-1 99,70 %) y se publica como cuatro ramas de distinta tasa binaria entre 4,00 y 2,50 bpw, lo que permite intercambiar calidad por huella de memoria de forma granular.

## Capacidades

- Generacion de texto e inferencia instruccional sobre Gemma 4 31B Instruct (pipeline `image-text-to-text`).
- Entrada multimodal de imagen y texto: la torre de vision se incluye cuantizada a 6 bits, de modo que la capacidad de imagen se mantiene en el cuantizado.
- Razonamiento y generacion en varios turnos: hereda las capacidades del modelo base, aunque el repositorio no documenta cifras propias.
- Etiquetas think: la model card no las menciona explicitamente para esta cuantizacion; el comportamiento de razonamiento prolongado corresponde al base Gemma 4 31B IT.
- Soporte de tool calling y function calling: no documentado en el repositorio; depende del modelo base y del motor de servicio.
- Uso en agentes y razonamiento multi-paso: no documentado de forma especifica en esta cuantizacion.
- Capacidades multilingues: no disponibles explicitamente; heredadas del modelo base.
- Compatibilidad de servicio: ExLlamaV3 y TabbyAPI de forma nativa; vLLM mediante `yeasah/vllm-exl3-plugin` (NVIDIA sm_80 o superior); SGLang mediante `sybil-solutions/trellis-serve` con `--quantization exl3`.
- Soporte de cache KV en FP8 en los lanzadores de vLLM y SGLang (`--kv-cache-dtype fp8` y `fp8_e4m3`), orientado a reducir memoria en contextos largos.

## Casos de uso

- Asistente multimodal en GPU consumer de 16 GiB: la rama 3,50 bpw ocupa 12,93 GiB de pesos; con la cache KV en FP8 y una ventana moderada puede servir un VLM de 31B en RTX 4080/4090 o RTX 5080, resolviendo preguntas sobre capturas, fotos de producto o documentos escaneados.
- Despliegue en servidor de 24 o 32 GiB por instancia: la rama `main` (4,00 bpw_sc, 14,64 GiB) es la opcion de mayor fidelidad (KLD 0,00652, Top-1 98,24 %) y encaja en una RTX 4090, L4 o A10G con margen para cache KV a 32K.
- Analisis documental con imagenes y contexto largo: combinando la capacidad image-text-to-text con el rendimiento medido a 32K tokens (62,7 a 74,6 tok/s segun rama en RTX 5090) permite procesar PDFs escaneados, facturas o informes multi-pagina en una sola peticion.
- Inferencia local en estaciones de trabajo sin HBM de datacenter: ExLlamaV3 y TabbyAPI ofrecen un servidor compatible con OpenAI; los lanzadores de SuperBolt Labs (`superbolt-labs/recipes`) simplifican arrancar la rama adecuada a la memoria disponible.
- Sustitucion de BF16 en entornos con VRAM restringida: el BF16 original exige 57,18 GiB, mientras que la rama 2,50 bpw baja a 9,52 GiB (minimo 12 GiB de GPU), lo que posibilita probar el 31B en tarjetas de gama media a cambio de KLD 0,06827 y Top-1 94,45 %.
- Servicio de alto throughput con SGLang o vLLM: los lanzadores con plugin EXL3 permiten batching continuo y cache KV FP8 en sm_80+, util para cargas tipo descripcion automatica de imagenes o moderacion visual con latencias controladas.
- Evaluacion comparativa de politicas de cuantizacion: la matriz publicada (PPL, KLD medio en nats, Top-1 % y tok/s en RTX 5090 a 4K y 32K) sirve como punto de partida reproducible para decidir entre 4,00 y 2,50 bpw segun el presupuesto de memoria y calidad.

## Benchmarks y rendimiento

Datos publicados en la model card, todos frente a la referencia BF16 (57,18 GiB de VRAM, PPL 1,1817, suelo de ruido KLD 0,00019 y Top-1 99,70 %):

| Rama | VRAM de pesos | PPL | KLD medio (nats) | Top-1 % de coincidencia | Decodificacion en RTX 5090 (4K / 32K) | GPU minima |
|---|---:|---:|---:|---:|---:|---|
| `main` (4,00bpw_sc) | 14,64 GiB | 1,1890 | 0,00652 | 98,24 % | 69,4 / 62,7 tok/s | 24-32 GiB |
| `3.50bpw` | 12,93 GiB | 1,1959 | 0,01224 | 97,74 % | 72,9 / 64,9 tok/s | 16 GiB |
| `3.00bpw` | 11,23 GiB | 1,2143 | 0,02592 | 96,65 % | 78,0 / 69,0 tok/s | 16 GiB |
| `2.50bpw` | 9,52 GiB | 1,2657 | 0,06827 | 94,45 % | 85,2 / 74,6 tok/s | 12 GiB |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; las unicas metricas son las de fidelidad de cuantizacion (PPL, KLD, Top-1) y throughput de decodificacion en RTX 5090.

## Requisitos de hardware

- VRAM de pesos: 9,52 GiB (2,50 bpw), 11,23 GiB (3,00 bpw), 12,93 GiB (3,50 bpw) y 14,64 GiB (main, 4,00 bpw_sc). La referencia BF16 del modelo base requiere 57,18 GiB.
- GPU minima indicada por el autor: 12 GiB para 2,50 bpw, 16 GiB para 3,00 y 3,50 bpw, y 24-32 GiB para la rama `main`.
- En consumer: cabe en RTX 3090/4090 (24 GiB) con la rama `main` y espacio para cache KV, y en GPU de 16 GiB con las ramas 3,50 y 3,00 bpw; la rama 2,50 bpw apunta a equipos de 12 GiB.
- En datacenter: funciona en cualquier NVIDIA sm_80 o superior cuando se sirve con el plugin de vLLM para EXL3; el motor nativo es ExLlamaV3.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (nativo), vLLM con `yeasah/vllm-exl3-plugin`, SGLang con `sybil-solutions/trellis-serve` (`--quantization exl3`) y descarga con `hf download` indicando `--revision main`, `3.50bpw`, `3.00bpw` o `2.50bpw`.
- Rendimiento medido en RTX 5090: entre 62,7 tok/s (rama `main` a 32K) y 85,2 tok/s (rama 2,50 bpw a 4K). La longitud de contexto de 32K degrada entre un 9 % y un 13 % respecto a 4K segun la rama.
- Cache KV en FP8 disponible en los lanzadores de vLLM y SGLang, lo que reduce la memoria adicional asociada a contextos largos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Peso/VRAM de pesos | Contexto | Calidad publicada | Licencia |
|---|---|---|---:|---|---|---|
| superbolt-labs/gemma-4-31B-it-EXL3 (este) | Cuantizacion EXL3 de Gemma 4 31B IT | 31B | 9,52-14,64 GiB | no disponible (medido a 4K y 32K) | KLD 0,00652-0,06827; Top-1 94,45-98,24 % sobre BF16 | Gemma Terms of Use |
| google/gemma-4-31B-it (base) | Modelo original BF16 | 31B | 57,18 GiB | no disponible | Referencia: PPL 1,1817, ruido KLD 0,00019, Top-1 99,70 % | Gemma Terms of Use |
| Otras cuantizaciones de Gemma 4 31B en EXL3 (GGUF, AWQ, GPTQ) | Cuantizaciones alternativas | 31B | no disponible | no disponible | no disponible | segun el publicador (Gemma Terms of Use si derivan del base) |
| Modelos multimodales de 30B en formato similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es frente al modelo base BF16: la rama `main` conserva un 98,24 % de coincidencia Top-1 y un KLD de 0,00652 a cambio de reducir el peso de 57,18 GiB a 14,64 GiB, es decir, aproximadamente un 74 % menos de memoria. No hay datos publicados de cuantizaciones GGUF u otras alternativas para una comparativa numerica fiable.

## Limitaciones y advertencias

- Fidelidad de cuantizacion: incluso la rama `main` (4,00 bpw_sc) introduce un KLD medio de 0,00652 nats y un 1,76 % de perdida de coincidencia Top-1 respecto a BF16; la rama 2,50 bpw sube a KLD 0,06827 y Top-1 94,45 %, por lo que no es recomendable para tareas de alta precision.
- Formato no estandar: los pesos estan en EXL3, exclusivo de ExLlamaV3. No hay conversion documentada a GGUF, safetensors ni compatibilidad con llama.cpp u Ollama.
- Requisitos de software: los caminos de vLLM y SGLang dependen de plugins de terceros (`yeasah/vllm-exl3-plugin` y `sybil-solutions/trellis-serve`) no oficiales, con soporte limitado a NVIDIA sm_80 o superior; no hay soporte documentado para AMD, Apple Silicon ni CPU.
- Licencia: sujeta a los Gemma Terms of Use, que imponen obligaciones de uso y notificacion al distribuir derivados; revisar antes de un despliegue comercial.
- Idiomas y contexto: la model card no declara lista de idiomas ni longitud de contexto maxima para esta cuantizacion; hay que verificar la ficha del base `google/gemma-4-31B-it` antes de usarla para requisitos de ventana.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinacion en la model card; al proceder de un modelo de lenguaje de 31B, siguen presentes los riesgos habituales y se acentuan al bajar a 2,50 bpw.
- Repositorio con tamano declarado de 0,0 GB y 0 descargas en la fecha de la ficha: comprobar la integridad de los archivos de las cuatro ramas antes de integrarlo en pipelines.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) especificos para este modelo ni resultados de evaluacion multimodal: solo se documenta la fidelidad frente al BF16.
- Rendimiento dependiente del hardware: las cifras de decodificacion son de una RTX 5090 con cache KV FP8; con GPU anteriores, precision de cache distinta o contextos mayores, el throughput puede caer de forma apreciable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-31B-it-EXL3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion SuperBolt Labs Gemma 4 31B IT: https://huggingface.co/collections/superbolt-labs/gemma-4-31b-it-6b2d564f8a4670da58a72683
- Recetas y lanzadores de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/google/gemma-4-31b-it
- ExLlamaV3 (formato EXL3 y utilidades de optimizacion): https://github.com/turboderp-org/exllamav3
- Perfil de SuperBolt Labs: https://huggingface.co/superbolt-labs
