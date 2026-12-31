# wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw

## Resumen

Ling-3.3-flash-FITQ2-2bpw es una cuantizacion del modelo inclusionAI/Ling-3.3-flash, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text con 42.126.488.859 parametros totales. La cuantizacion la firma el usuario wrldsuksgo2mars y emplea el metodo FITQ 2.0 (version 2.0.1 del kit de herramientas, con requisito de lector FITQ v2.0.6 o superior), que reduce el modelo a una anchura media de 2,01 bits por peso (bpw) sobre las matrices codificadas del modelo de lenguaje.

El resultado es un paquete de 38 shards, 148,01 GB en disco (137,84 GiB) y 137,71 GiB de pesos en GPU, de los cuales 137,39 GiB corresponden al bloque de texto y 0,32 GiB a la torre de vision. Este nivel de compresion hace viable una mezcla de expertos de 42.000 millones de parametros en hardware donde la version original no cabria, a costa de una fidelidad numerica muy agresiva en las matrices de expertos enrutados.

La relevancia de esta ficha radica en que el modelo no se puede cargar con `transformers`, vLLM ni otros runtimes habituales: depende de la libreria CuteAFD y del formato FITQ 2.0 con soporte de la caracteristica `exact_block_float`. El repositorio tiene 53 descargas y 2 likes, y licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con torre de vision; arquitectura declarada `bailing_moe_v3_vl` (68 capas MoE, 512 expertos enrutados por capa) |
| Parametros totales | 42.126.488.859 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 mixed-bit; codigos `fq0p75`, `fq1`, `fq1p25`, `fq1p5`, `fq1p75`, `fq2`, `fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`, `int8row` y FP8 para las puertas de atencion; cuantizacion de activaciones block-128 dinamica A8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ 2.0 (`v2`, 38 shards), safetensors con codificacion propietaria; manifiesto `fitq_manifest.json` y `cuteafd.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de tipo `bailing_moe_v3_vl` con 42.126.488.859 parametros, compuesto por 68 capas MoE con 512 expertos enrutados cada una (69.632 matrices en total, con `gate_up_proj` y `down_proj` fusionadas). Incluye proyecciones densas centrales, una cabeza `lm_head`, embeddings de tokens y una torre de vision con `linear_proj`. Las puertas de atencion (`f_proj` y `g_proj`) se conservan en FP8 con escalas por bloque en FP32, tal como venian en el modelo fuente.

La cuantizacion aplica codigos de distinta precision segun el bloque: los expertos enrutados usan un reparto mixto muy agresivo (286 matrices a `fq0p75`, 2.170 a `fq1`, y hasta 25.113 a `fq2`), mientras que las proyecciones densas y `lm_head` suben a `fq2`–`fq6` y `plain8` (223 matrices, incluida la cabeza de salida). Los embeddings de tokens se codifican como filas de 8 bits con escala de fila FP16 (`int8row`), la torre de vision combina `fq6` (111 matrices) y BF16 exacto (222), y 830 tensores pequenos (normas, routers, sesgos, convoluciones cortas) se mantienen exactos. No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imagen y texto combinados mediante la torre de vision y `linear_proj`.
- Razonamiento y generacion de codigo: capacidad inferida por la arquitectura MoE de 42.000 millones de parametros; no hay evaluacion publicada en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo `language` del repositorio no esta informado.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion extrema en MoE: este repositorio sirve como referencia reproducible de un MoE de 42.000 millones de parametros a 2,01 bpw, con manifiesto de integridad y SHA-256 por tensor para comparar fidelidad frente a la version 4,01 bpw del mismo autor.
- Despliegue en nodos con memoria limitada: con 137,71 GiB de pesos en GPU, el modelo puede alojarse en un unico nodo de 2 GPU con tensor parallelism TP=2 (compatibilidad nativa declarada), algo inviable para el modelo base en precision completa.
- Evaluacion de pipelines vision-lenguaje: la torre de vision se conserva en BF16 y `fq6`, por lo que permite probar tareas de image-text-to-text manteniendo la mayoria de la precision en la parte visual mientras se comprime el bloque de lenguaje.
- Banco de pruebas de CuteAFD: el repositorio esta construido especificamente para CuteAFD, de modo que sirve para validar el motor de servicio, la carga de shards FITQ y la compatibilidad con `exact_block_float`.
- Verificacion de integridad en cadena de suministro de modelos: el comando `fitq verify .` y `fitq_manifest.json` permiten auditar cada tensor y su checksum antes de servir el modelo en produccion.
- Estudio de degradacion por precision: la distribucion de codigos (36,3% del peso en `fq2` y 25,8% en `fq2p5`) permite analizar que capas toleran 0,75–1,5 bpw y cuales requieren 8 bits, util para disenar esquemas de cuantizacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 137,71 GiB de pesos en GPU (137,39 GiB de texto + 0,32 GiB de vision), mas overhead de activaciones con cuantizacion A8 block-128 dinamica y cache KV no cuantificada; el total real supera los 140 GiB.
- GPU recomendadas: nodos multi-GPU con TP=2 (compatibilidad nativa TP=1 y TP=2); no se especifican modelos concretos en la informacion disponible.
- GPU de consumo: no cabe en ninguna GPU consumer individual (RTX 4090, 24 GB, queda muy lejos); requeriria al menos 6–7 GPU de 24 GB y no hay soporte declarado para ese reparto.
- Opciones de despliegue: exclusivamente CuteAFD (https://github.com/tpurtell/cuteafd) con FITQ v2.0.6 o superior. `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio directamente, segun la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2bpw (este) | 42.126.488.859 | no disponible | FITQ 2.0, 2,01 bpw; CuteAFD | MIT | 53 descargas, 2 likes |
| Ling-3.3-flash-FITQ2-4bpw (mismo autor) | no disponible | no disponible | FITQ 2.0, 4,01 bpw; CuteAFD | MIT | Repositorio hermano |
| inclusionAI/Ling-3.3-flash (base) | 42.126.488.859 | no disponible | Pesos originales; `transformers`/vLLM | MIT | Repositorio base |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de runtime: no carga en `transformers`, vLLM ni otros motores estandar; requiere CuteAFD y FITQ v2.0.6 o superior con la caracteristica `exact_block_float`. Las versiones anteriores de FITQ rechazan estos ficheros y obligan a usar la revision `b905f8354be8`, donde las puertas de atencion estan en BF16.
- Perdida de calidad por cuantizacion: 0,5% del peso esta a 0,75 bpw, 3,4% a 1 bpw y 19,8% por debajo de 2 bpw; el riesgo de degradacion en tareas sensibles a precision numerica (matematicas, codigo, recuperacion factual) es alto y no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la compresion agresiva de expertos enrutados tiende a aumentar la confusion en dominios poco representados.
- Sesgos conocidos: no disponibles; el modelo base no publica analisis de sesgo en la informacion proporcionada.
- Cobertura de idiomas: no declarada; no se puede asumir soporte de castellano sin evaluacion previa.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia MIT: permite uso comercial y modificacion, pero la licencia del modelo base debe respetarse igualmente; no hay restricciones adicionales declaradas por el cuantizador.
- Tamano en disco: 148,01 GB repartidos en 38 shards; requiere almacenamiento de al menos 160 GB libres y verificacion previa con `fitq verify .`.
- Madurez del proyecto: 53 descargas y 2 likes, creado el 27 de diciembre de 2026; no hay evidencia de uso en produccion ni de soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw
- Revision anterior (puertas de atencion en BF16): https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw/tree/b905f8354be8aada1c3989eeaea73f4137f017ef
- Repositorio hermano a 4,01 bpw: https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Kit de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Release FITQ v2.0.6: https://github.com/Morrowmake/fitq/releases/tag/v2.0.6
- Motor de servicio CuteAFD: https://github.com/tpurtell/cuteafd
