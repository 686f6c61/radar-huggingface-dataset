# Trecto/Qwen4-35B-A3B-BCQ-M

## Resumen

Qwen4-35B-A3B-BCQ-M es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B realizada por el usuario Trecto, publicada en Hugging Face el 17 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 20.480.458.752 parametros totales de pesos en el Hub y 3B de parametros activos segun la nomenclatura A3B del nombre, cuantizado en el formato propietario BCQ (v3) mediante la herramienta bcq-quant del mismo autor.

La relevancia de esta variante radica en que no es una cuantizacion generica tipo GGUF: es un empaquetado optimizado para ejecutarse integramente en la GPU de una placa AMD BC-250 (RADV GFX1013, 40 CUs), con pesos residentes en memoria unificada (UMA) de aproximadamente 12,43 GiB. La version BCQ-M es la variante de tamano medio de la familia BCQ, con expertos enrutados a 2,836 bpw, y se posiciona como la opcion de mayor calidad para contextos de hasta unos 64K tokens, frente a la variante BCQ-S orientada a contextos largos.

El modelo conserva las capacidades del Qwen4-35B-A3B original: generacion de texto, razonamiento, codigo, matematicas, tool calling y soporte multilingue en ocho idiomas declarados (ingles, chino, portugues, espanol, japones, coreano, ruso y arabe). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion/GDN, hyper-connection y router; cuantizacion BCQ v3 (XCOAL para expertos) |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 131K tokens evaluados (rendimiento degradado por encima de ~64K); configuracion de ejemplo con `-c 65536` |
| Tipos de cuantizacion | BCQ v3: expertos enrutados a 2,836 bpw (escala de ladder pv2/pv25/pv3/nf4b), trunk `q8r`/`q6r`, head bucketed (`q8r` caliente + `nf4b` frio), PLE en q4 o Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (safetensors por capa + manifiesto `bcq.json`), no GGUF estandar; runtime PreonStar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. La cuantizacion BCQ-M mantiene la estructura del trunk (atencion, GDN, hyper-connection y router) con codecs `q8r`/`q6r`, y presupuesta hasta 12,43 GiB para los expertos enrutados, cuantizados a 2,836 bpw con codigos XCOAL, escalas de grupo u8 y super-escalas de fila f16. Los expertos se distribuyen en 40 ficheros `experts_00..39.safetensors`, uno por capa.

El proceso de construccion reutiliza el pipeline y la calibracion de la version v3.0 (corpus cal4a, pesos de enrutamiento domain-max con `--lam 0.60 --alpha 0.70`, ladder `pv2,pv25,pv3,nf4b`, escalas de experto u8 y GPTQ con `--bs 2`), elevando el presupuesto de bits por peso a `--bpw 2.836164`, el mayor que mantiene el tamano empaquetado por debajo de 12,5 GiB. El trunk tiene los mismos codecs que v3.0, pero las matrices GDN difieren porque GPTQ ve las salidas de los nuevos expertos, y las filas del router se almacenan en un orden de experto distinto (mismos valores). Se intento anadir 36 filas de un segundo conjunto de calibracion al mismo tamano y se descarto (KL del asistente 0,0537 frente a 0,0531, con intervalo de confianza que incluye cero).

La innovacion principal es el formato BCQ y su runtime PreonStar, disenados para ejecutar el modelo sobre la GPU de una AMD BC-250 con memoria unificada, incluyendo un head bucketed (72.700 filas calientes en `q8r` y 175.620 frias en `nf4b`), tablas PLE n-gram en host mmap y un head MTP opcional para decodificacion especulativa.

## Capacidades

- Generacion de texto en ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar).
- Razonamiento y matematicas: evaluado en el dominio `math` con 14.916 tokens y PPL 1,837 (BCQ-M) frente a 1,846 del BF16.
- Codigo y tareas agenticas: dominio `agentic_code` con 10.013 tokens, KL 0,0474 y top-1 93,01 %.
- Tool calling / function calling: dominio `tools` con 5.389 tokens, KL 0,0252 y top-1 97,12 %; pass@1 de 1,0 en 5 tareas de tool.
- Razonamiento multi-paso y agentes: pass@1 de 1,0 en 6 tareas QA, 5 de codigo y 5 de herramientas.
- Decodificacion especulativa mediante head MTP opcional (`mtp.safetensors`, 259,6 MiB) con `--mtp-draft 5`.
- Contexto largo: soporta hasta 131K tokens llenos, aunque con solo 218 MiB de UMA libre y mas fallos de page-cache en las tablas PLE.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Ejecucion local en AMD BC-250: el modelo esta empaquetado para caber en los 12,43 GiB de pesos residentes en GPU de una BC-250, con el runtime PreonStar y el servidor `p36-server`, lo que permite inferencia local sin GPU dedicada de gama alta.
- Asistente de codigo en pipelines de CI/CD: el dominio `agentic_code` mantiene top-1 93,01 % y KL 0,0474 frente al BF16, y el modelo soporta tool calling, por lo que puede integrarse en flujos de revision y generacion de codigo con llamadas a herramientas.
- Agentes multi-paso con herramientas: pass@1 de 1,0 en las 5 tareas de herramientas y 6 de QA evaluadas, adecuado para orquestacion de agentes que encadenan llamadas a APIs.
- Atencion al cliente multilingue: ocho idiomas declarados y contexto de hasta 64K tokens recomendado, suficiente para conversaciones multi-turno con historial extenso.
- Razonamiento matematico asistido: el dominio `math` es el de mayor volumen de evaluacion (14.916 tokens) y mantiene PPL 1,837, ligeramente por debajo del BF16 (1,846).
- Procesamiento de documentos largos: con la variante BCQ-S o con BCQ-M en contextos de hasta ~64K, el modelo puede resumir o extraer informacion de documentos extensos; para 131K se recomienda BCQ-S por margen de memoria.
- Despliegue en entornos con memoria unificada: al usar tablas PLE en host mmap (`ple_ngram.bin` de 10,13 GiB en q4 o `ple_ngram_q8_0.gguf` de 20,27 GiB en Q8_0), el modelo puede operar en placas con UMA y poca VRAM dedicada.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una AMD BC-250 (RADV GFX1013, 40 CUs) el 17 de diciembre de 2026, con runtime PreonStar `b329f43` y evaluador `p36-perplexity` en `629b09c`. La comparativa es entre BCQ-M y BCQ-S (v3.0), no frente a otros modelos externos.

| Metrica | BCQ-S (v3.0) | BCQ-M |
|---|---:|---:|
| Expertos enrutados (bpw) | 2,670 | 2,836 |
| Pesos residentes en GPU | 11,81 GiB | 12,43 GiB |
| KL del asistente (eval6, p36) | 0,0631 | 0,0539 |
| Top-1 / top-5 del asistente | 92,91 % / 99,76 % | 93,55 % / 99,80 % |
| KL / top-1 en seis dominios | 0,3022 / 86,98 % | 0,2775 / 87,73 % |
| WikiText-2 PPL (BF16: 6,543) | 6,783 | 6,696 |
| pass@1 (6 QA, 5 codigo, 5 tools) | 1,0 / 1,0 | 1,0 / 1,0 |
| Decode, MTP off, 2K (mediana de 3) | 100,9 t/s | 100,1 t/s |
| Decode, MTP d5, media 2K/4K/6K/8K | 132,3 t/s | 132,0 t/s |
| Contexto 131K lleno: prefill / decode | 875,8 / 78,1 t/s | 851,8 / 70,9 t/s |
| UMA libre a 2K / 32K / 131K | 1.834 / 1.503 / 758 MiB | 1.222 / 874 / 218 MiB |

Desglose por dominio de BCQ-M (tokens del turno del asistente, runtime `p36`, profesor BF16, top-4096):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,453 | 0,0252 | 97,12 % | 99,98 % |
| agentic_code | 10.013 | 2,382 | 2,431 | 0,0474 | 93,01 % | 99,68 % |
| math | 14.916 | 1,846 | 1,837 | 0,0607 | 95,20 % | 99,85 % |
| chat | 17.080 | 3,048 | 3,054 | 0,0608 | 91,29 % | 99,78 % |
| Todos los tokens del asistente | 47.398 | 2,268 | 2,279 | 0,0539 | 93,55 % | 99,80 % |

En el evaluador torch (sin cuantizacion KV del runtime), el KL del asistente pasa de 0,0619 a 0,0531. No se midio en esta build la comprobacion del head en siete idiomas (los bytes del head son identicos a v3.0, donde dio KL 0,0021 frente al head completo) ni la calidad en idiomas distintos del ingles de los nuevos expertos.

## Requisitos de hardware

- VRAM/UMA estimada: 12,43 GiB de pesos residentes en GPU (13.351.920.920 bytes) para BCQ-M; a eso se suman las tablas PLE en host mmap (10,13 GiB en q4 o 20,27 GiB en Q8_0) y la cache KV (`q8_0` K / `q4_0` V).
- GPU objetivo principal: AMD BC-250 con RADV GFX1013 y 40 CUs, con governor activo.
- Memoria UMA libre medida: 1.222 MiB a 2K, 874 MiB a 32K y 218 MiB a 131K en BCQ-M.
- GPU recomendadas: no se documentan otras GPU en la informacion disponible; el runtime PreonStar esta orientado a la BC-250.
- Cabe en GPU consumer: no disponible (no se documenta compatibilidad con RTX 4090 ni similares).
- Opciones de despliegue: PreonStar (`p36-server`) con `--mtp-draft 5 --mtp-margin 1.0`; no es un GGUF estandar, por lo que no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: decode de 100,1 t/s con MTP off a 2K y 132,0 t/s con MTP d5 (media de 2K/4K/6K/8K); con 131K lleno, prefill de 851,8 t/s y decode de 70,9 t/s.

## Comparativa con modelos similares

La unica comparativa publicada en la informacion disponible es frente a la variante BCQ-S del mismo modelo base. No se han publicado comparativas con modelos externos.

| Modelo | Parametros | Contexto | Calidad (KL eval6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ-M (este) | 20,48B totales / 3B activos | hasta 131K (recomendado ~64K) | 0,0539 | Apache 2.0 | Hugging Face, runtime PreonStar |
| Qwen4-35B-A3B-BCQ-S (v3.0) | 20,48B totales / 3B activos | hasta 131K | 0,0631 | Apache 2.0 | Hugging Face, runtime PreonStar |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | referencia BF16 (WikiText-2 PPL 6,543) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Formato no estandar: los pesos estan en BCQ v3, no en GGUF ni safetensors convencional; requieren el runtime PreonStar (commit `4882b3d` o posterior para el head bucketed, `9c7d94e` o posterior para la tabla PLE Q8_0).
- Hardware muy especifico: los datos de rendimiento y memoria solo estan medidos en una AMD BC-250; no hay garantia de funcionamiento en otras GPU.
- Contexto largo: a 131K tokens llenos solo quedan 218 MiB de UMA libre y aumentan los fallos de page-cache en las tablas PLE; el autor recomienda BCQ-S para contextos largos y BCQ-M solo hasta ~64K.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la cuantizacion introduce una divergencia medible frente al BF16 (KL 0,0539 en tokens del asistente, WikiText-2 PPL 6,696 frente a 6,543).
- Idiomas: la calidad multilingue de los nuevos expertos no se ha medido; la unica comprobacion multilingue citada es la del head en siete idiomas, no realizada en esta build.
- Licencia: Apache 2.0 permite uso comercial, pero el formato y el runtime son proyectos del mismo autor y su soporte a largo plazo no esta garantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado en el Hub.
- El nombre del modelo indica 35B-A3B mientras que los metadatos del Hub reportan 20.480.458.752 parametros de pesos; la discrepancia no se explica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BCQ-S (v3.0): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
- Documentacion de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
