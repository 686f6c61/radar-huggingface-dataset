# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits para MLX (Apple Silicon) del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez una variante "uncensored/abliterated" del Mistral 5 Flash Preview de Mistral AI, desarrollado en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B parametros totales y 24,1B activos, con ventana de contexto de 1M tokens y entrada multimodal texto e imagen.

El problema que resuelve esta publicacion concreta es el despliegue local en equipos Apple Silicon de un modelo frontera de gran tamano: los pesos originales en precision nativa no caben en memoria unificada de consumo, mientras que esta version MLX 2-bit ocupa 125,39 GB y cabe en 128 GB de memoria unificada (116,78 GiB declarados). La cuantizacion es mixta: expertos enrutados en 2 bits (group_size=128), atencion y FFN en 4 bits, y embeddings, cabeza de salida y latentes en 8 bits, lo que da una media de 2,38 bits por peso.

Es relevante ahora porque demuestra que un MoE de 422B puede ejecutarse en un Mac Studio de gama alta con una perdida medida de calidad (KL medio de 0,31756 frente al modelo nativo sin cuantizar), aunque el soporte de `mlx-lm` para la arquitectura `mistral_large5` sigue pendiente y el repositorio incluye un cargador Metal propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral 5 / `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits (expertos enrutados, group_size=128), 4 bits (atencion y FFN), 8 bits (embeddings, cabeza y latentes); media 2,38 bpw |
| Idiomas soportados | 50 idiomas declarados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo `license: other`) |
| Formato de pesos | Safetensors MLX + `tekken.json` (tokenizador n4-v6, ~262k de vocabulario) |
| Tamano del repositorio | 125,4 GB (125,39 GB de pesos) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |
| Libreria | mlx |
| Modelo base | Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos de la familia Mistral 5 (`mistral_large5`), con 422,1B parametros totales y 24,1B activos por token. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La variante Uncensored aplica abliteration, es decir, una modificacion de los pesos para eliminar la direccion de rechazo aprendida, y la cuantizacion MLX se ha medido "inclusive of abliteration shift", segun la model card.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion mixta por tipo de tensor: 2 bits para los expertos enrutados con `group_size=128`, 4 bits para atencion y FFN, y 8 bits para embeddings, cabeza de salida y latentes. El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mlx-lm` para `mistral_large5` aun no esta disponible. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en varios niveles de esfuerzo (low, high, max), con compromiso ajustable entre latencia y precision por peticion.
- Programacion y tareas agenticas: la model card del modelo base destaca "particular strength in agentic and coding workloads", incluido uso de herramientas multi-paso y tareas de horizonte largo.
- Uso de herramientas (tool calling / function calling) y razonamiento multi-paso para flujos de agentes.
- Capacidad multimodal de entrada: texto e imagen en la entrada, texto en la salida (`image-text-to-text`).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Multilingue: 50 idiomas declarados, incluidos castellano, catalan no listado pero si ga, y un conjunto amplio de lenguas europeas, asiaticas y de India.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` del tokenizador Mistral (`ChatCompletionRequest`).
- Variante abliterated: la model card la etiqueta como "uncensored" y "abliterated", lo que implica una reduccion deliberada de los rechazos.

## Casos de uso

- Copiloto de programacion en local sobre Mac: el modelo soporta tool calling y tareas agenticas multi-paso, y con 24,1B parametros activos mantiene un coste de computo por token bajo pese a los 422,1B totales, por lo que es viable como asistente de codigo en un Mac Studio de 128 GB.
- Analisis de repositorios y documentos extensos: la ventana de 1M tokens permite cargar arboles de codigo completos o expedientes largos sin troceado agresivo, algo util en revision de codigo y auditoria documental.
- Flujos agenticos de larga duracion: el nivel de razonamiento `max` y la ventana de 1M tokens lo hacen adecuado para agentes que encadenan decenas de llamadas a herramientas dentro de una misma sesion.
- Procesamiento de documentos con imagenes: al aceptar imagen y texto en la entrada, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas en pipelines de extraccion de informacion.
- Atencion al cliente multilingue: con 50 idiomas declarados y contexto largo, puede mantener conversaciones multi-turno con historial extenso y cambiar de idioma dentro de la misma sesion.
- Generacion aumentada por recuperacion (RAG) en entornos con requisitos de privacidad: al ejecutarse en Apple Silicon sin salida a la nube, encaja en escenarios donde los documentos no pueden enviarse a una API externa.
- Evaluacion y red teaming de modelos: la variante abliterated es util para estudiar comportamiento sin rechazos y medir sesgos o riesgos antes de decidir politicas de despliegue.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, medidas sobre WikiText-2, Mistral v15 chat y texto reservado (`160×512` tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,31756 | 0,44349 | 0,16039 | 0,34881 | 81,19% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 125,39 GB y la model card indica que caben en 128 GB de memoria unificada de Apple Silicon (116,78 GiB declarados en el texto de la ficha).
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300, segun la model card de Mistral 5 Flash Preview.
- Hardware objetivo de esta variante: equipos Apple Silicon con 128 GB de memoria unificada (Mac Studio de gama alta); no cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en Mac de 64 GB.
- Despliegue: libreria `mlx` con el cargador incluido `mlx_mistral_large5.py`, `mistral-common` para el tokenizador `tekken.json` y `huggingface-hub` para la descarga. No hay soporte upstream de `mlx-lm` para `mistral_large5` en el momento de la publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Pesos MLX 2-bit, 125,4 GB, solo Apple Silicon |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Modelo base sin cuantizar de esta variante |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Referencia nativa usada para medir la cuantizacion |

Otras alternativas de la misma categoria (MoE frontera open weight) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La variante esta abliterated/uncensored: se ha eliminado la direccion de rechazo, por lo que puede producir contenido que el modelo base rechazaria. Requiere filtros y politicas de moderacion propios si se despliega en produccion.
- La cuantizacion en 2 bits introduce degradacion medible: KL medio de 0,31756 y acuerdo top-1 del 81,19% frente al modelo nativo, con peor resultado en WikiText-2 (KL 0,44349).
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia propia con condiciones adicionales a las open weight habituales; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni soporte de vLLM, TGI o llama.cpp para esta variante en la informacion disponible.
- El soporte upstream de `mlx-lm` para `mistral_large5` sigue pendiente, por lo que la integracion depende de un cargador incluido en el repositorio, con el riesgo de mantenimiento que ello implica.
- El pipeline declarado es `image-text-to-text`, pero la model card describe estos pesos como "MLX 2-bit text-only weights"; la disponibilidad real de la torre de vision en esta cuantizacion no esta confirmada en la informacion disponible.
- El recuento de parametros indicado en la ficha de Hugging Face aparece marcado como no verificado, por lo que las cifras de 422,1B y 24,1B proceden de la model card del modelo base.
- Riesgo de alucinacion no cuantificado: no hay datos publicados de evaluacion de veracidad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Referencia nativa: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-2bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md
