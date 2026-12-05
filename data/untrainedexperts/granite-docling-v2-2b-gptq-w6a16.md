# UntrainedExperts/granite-docling-v2-2b-GPTQ-W6A16

## Resumen

Granite Docling V2 2B es un modelo vision-lenguaje especializado en el parseo y la conversion de documentos a un formato estructurado denominado DocLang. Lo desarrolla IBM dentro de la familia Granite y esta disenado para tareas de reconocimiento optico de caracteres (OCR), extraccion de layout, tablas y formulas matematicas a partir de imagenes de paginas. Esta ficha concreta, publicada por UntrainedExperts, es una cuantizacion GPTQ de 6 bits (W6A16) del modelo original en BF16, pensada para servir con vLLM en GPUs de gama consumer y profesional.

El modelo base combina un codificador visual SigLIP2 de 27 capas con un decodificador de texto de 24 capas, sumando 2.409.500.144 parametros totales. La cuantizacion solo afecta a las capas lineales del decodificador de texto, que pasan a pesos int6 simetricos con grupo de 128; el codificador visual, el conector, los embeddings, la cabeza de salida y las cabezas MTP de decodificacion especulativa se mantienen en BF16. El checkpoint resultante ocupa 3,03 GB frente a los 5,37 GB del original.

Su relevancia actual radica en que reduce el peso en memoria y el tamano del checkpoint sin degradar de forma medible la calidad: en OmniDocBench v1.6 (1.651 paginas) la puntuacion global pasa de 88,66 a 88,57, una diferencia de 0,09 puntos con intervalo de confianza del 95 % que incluye el cero. Esta disponible bajo licencia Apache 2.0 y se integra con el ecosistema transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador SigLIP2 (27 capas) + decodificador de texto transformer (24 capas) con cabezas MTP |
| Parametros totales | 2.409.500.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768` en la configuracion de referencia) |
| Tipos de cuantizacion | GPTQ int6 (W6A16) en el decodificador de texto; BF16 en vision encoder, conector, embeddings, lm_head y cabezas MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`), en dos ficheros: `model_backbone.safetensors` y `model_mtp.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un modelo vision-lenguaje de tipo image-text-to-text. El codificador visual es SigLIP2 de 27 capas, seguido de un conector que proyecta las representaciones visuales al espacio del decodificador de texto. El decodificador tiene 24 capas transformer y genera la salida en DocLang, un formato estructurado propio del ecosistema Docling que despues puede convertirse a Markdown, HTML o JSON con docling-core. El modelo incorpora ademas cabezas MTP (multi-token prediction) de tres capas (`mtp.layers.0–2`) que se usan exclusivamente para decodificacion especulativa en vLLM.

Esta version es una cuantizacion GPTQ del modelo original `ibm-granite/granite-docling-v2-2b`, realizada con llm-compressor 0.15.1a20261106 mediante `GPTQModifier(scheme="W6A16", targets="Linear", dampening_frac=0.01, actorder="static")` y compressed-tensors 0.20.2a sobre transformers 5.26.0. El pipeline es secuencial: el decodificador se calibra capa a capa, de modo que cada capa ve las activaciones de las capas ya cuantizadas anteriores. La calibracion uso 256 imagenes de pagina del split de entrenamiento de DocLayNet v1.2 (revision `0daf931`), repartidas uniformemente entre sus seis categorias (43 informes financieros, 43 licitaciones publicas, 43 leyes y regulaciones, 43 manuales, 42 patentes y 42 articulos cientificos), cada una emparejada con la salida DocLang del modelo BF16 como turno del asistente. La cuantizacion tardo 148 s (176 s en total) en una RTX PRO 6000 Blackwell. En vLLM las capas lineales se ejecutan con `HummingLinearKernel`, ya que los kernels Marlin de vLLM no soportan enteros de 6 bits.

## Capacidades

- Conversion de imagenes de documentos a DocLang, el formato estructurado del ecosistema Docling.
- OCR y extraccion de texto con preservacion del orden de lectura.
- Reconocimiento de estructura de layout: secciones, parrafos y jerarquia del documento.
- Extraccion de tablas con evaluacion especifica de calidad (TEDS).
- Reconocimiento de formulas matematicas (evaluado con CDM).
- Conversion posterior de la salida DocLang a Markdown, HTML o JSON mediante docling-core.
- Decodificacion especulativa mediante cabezas MTP para acelerar la inferencia en vLLM.
- Procesamiento de una imagen por prompt en la configuracion de referencia (`--limit-mm-per-prompt '{"image": 1}'`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio o thinking mode: no disponible.

## Casos de uso

- Digitalizacion masiva de informes financieros: el modelo convierte paginas escaneadas de estados financieros en DocLang estructurado, preservando tablas y orden de lectura, y despues se transforma a JSON para ingesta en bases de datos. La ventana de 32.768 tokens permite procesar paginas densas sin truncar.
- Procesamiento de licitaciones y contratos publicos: extraccion de clausulas, tablas de importes y estructura de pliegos. El calibrado del modelo incluyo 43 paginas de licitaciones publicas de DocLayNet, por lo que el dominio esta representado en el proceso de cuantizacion.
- Conversion de normativa y legislacion a formato estructurado: las 43 paginas de leyes y regulaciones usadas en calibracion respaldan este escenario; la salida DocLang se convierte a Markdown para publicacion web o a JSON para sistemas de consulta legal.
- Extraccion de tablas de manuales tecnicos: el modelo obtiene 79,35 de TEDS en tablas (BF16), y la version int6 mantiene la puntuacion dentro del ruido estadistico, lo que lo hace apto para pipelines de documentacion tecnica.
- Procesamiento de articulos cientificos y patentes: reconocimiento de formulas (CDM 92,21 en BF16) y de estructura de secciones, util para indexacion academica y busqueda sobre literatura cientifica.
- Despliegue en infraestructura de gama consumer: con 3,03 GiB de pesos en memoria y ajustando `--gpu-memory-utilization 0.75`, el modelo sirve en una RTX 4090 de 24 GB manteniendo una cache KV de 233k tokens, lo que permite digitalizar documentos en estaciones de trabajo sin GPU de datacenter.
- Servicio de API compatible con OpenAI: el despliegue con `vllm serve` y `--api-server-count 8` permite exponer el modelo como endpoint HTTP para integrarlo en aplicaciones de gestion documental existentes.

## Benchmarks y rendimiento

Resultados en OmniDocBench v1.6, las 1.651 paginas completas, con el scorer end-to-end oficial. Overall = ((1 − distancia de edicion de texto) + TEDS de tablas + CDM de formulas) / 3 × 100. Mayor es mejor en todas las columnas. Entre corchetes, intervalo de confianza del 95 % de la diferencia pareada frente a BF16.

| Modelo | Overall | Texto (1 − dist. edicion) | CDM formulas | TEDS tablas | Orden de lectura (1 − dist. edicion) |
|---|---:|---:|---:|---:|---:|
| BF16 (original) | 88,66 | 94,43 | 92,21 | 79,35 | 85,12 |
| FP8 (modelo hermano) | 88,39 (−0,27 [−0,78, +0,22]) | 94,20 (−0,23 [−0,61, +0,12]) | 91 (dato truncado en la model card) | no disponible | no disponible |
| int6 (este modelo) | 88,57 (−0,09 [−0,46, +0,30]) | no disponible | no disponible | no disponible | no disponible |

Segun la model card, en las 1.651 paginas todos los intervalos de confianza del 95 % de la diferencia pareada incluyen el cero y todas las estimaciones puntuales quedan a menos de 0,3 puntos de BF16. La model card solo publica la fila completa de BF16 y la columna Overall de los modelos cuantizados; el resto de metricas por modelo cuantizado no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- Peso en memoria en vLLM: 3,03 GiB de pesos (frente a 4,69 GiB en BF16 y 3,33 GiB en FP8).
- Checkpoint en disco: 3,03 GB (frente a 5,37 GB en BF16).
- Cabe en GPU consumer: probado en una RTX 4090 de 24 GB con `--gpu-memory-utilization 0.75`, manteniendo una cache KV de 233k tokens y sirviendo todas las paginas sin errores.
- En GPUs de 24 GB es necesario bajar `--gpu-memory-utilization` a 0.75: con el valor por defecto de 0.9, el perfilado de memoria de vLLM subestima el pico de activaciones del codificador visual y el servidor se queda sin memoria bajo carga.
- GPUs profesionales: la cuantizacion se genero en una RTX PRO 6000 Blackwell; los kernels se han verificado en sm_120 y sm_89.
- Despliegue: exclusivamente vLLM probado (imagen `vllm/vllm-openai:nightly-x86_64`, vLLM 0.35.0rc1.dev208, transformers 5.25.1) con `--model-impl transformers`. La carga en transformers via compressed-tensors deberia funcionar pero no se ha verificado para este modelo.
- Decodificacion especulativa: configurar `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; las cabezas MTP se cargan en BF16 como un drafter separado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniDocBench v1.6 Overall | Peso en memoria (vLLM) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Granite Docling V2 2B BF16 (original) | 2,41 B | 32.768 | 88,66 | 4,69 GiB | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite Docling V2 2B FP8 (hermano) | 2,41 B | 32.768 | 88,39 | 3,33 GiB | Apache 2.0 | Hugging Face (UntrainedExperts) |
| Granite Docling V2 2B GPTQ int6 (este modelo) | 2,41 B | 32.768 | 88,57 | 3,03 GiB | Apache 2.0 | Hugging Face (UntrainedExperts) |

Frente a otras familias de modelos de parseo de documentos (por ejemplo, los modelos especializados de Mistral o los basados en Qwen-VL), no se dispone de resultados comparables en la informacion proporcionada, ya que la model card solo compara con las variantes del propio modelo base.

## Limitaciones y advertencias

- Solo se ha probado el despliegue en vLLM; la carga en transformers a traves de compressed-tensors no esta verificada para este checkpoint.
- Los kernels Marlin de vLLM no soportan enteros de 6 bits; la inferencia depende de `HummingLinearKernel`, verificado en sm_120 y sm_89 pero no en otras arquitecturas.
- En GPUs de 24 GB es imprescindible reducir `--gpu-memory-utilization` a 0.75 para evitar OOM bajo carga; el valor por defecto de 0.9 provoca fallos.
- La lista `ignore` de `config.json` incluye entradas para las capas del drafter MTP (`model.layers.{0,1,2}.eh_proj` y `re:^model\.layers\.[0-2]\..*`); si se modifican manualmente estas entradas, vLLM intentara cargar los pesos MTP en BF16 como cuantizados y la decodificacion se ralentiza hasta tres veces (observado en el modelo FP8 hermano).
- La calibracion se hizo con DocLayNet v1.2, un dataset distinto del de evaluacion (OmniDocBench); el rendimiento en dominios no representados en esas seis categorias (informes financieros, licitaciones, leyes, manuales, patentes y articulos cientificos) no esta caracterizado.
- La model card no publica las metricas desagregadas (texto, formulas, tablas, orden de lectura) del modelo int6, solo la puntuacion global; no es posible verificar la degradacion por metrica.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del modelo.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni robustez frente a documentos degradados o manuscritos.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `ibm-granite/granite-docling-v2-2b`, que conviene revisar antes de desplegar en produccion.
- El modelo esta especializado en parseo documental; no es adecuado como modelo generalista de conversacion, razonamiento o generacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UntrainedExperts/granite-docling-v2-2b-GPTQ-W6A16
- Modelo base (IBM): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo hermano FP8: https://huggingface.co/UntrainedExperts/granite-docling-v2-2b-FP8
- Dataset de calibracion DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Paper referenciado en los tags (arxiv:2611.37727): https://arxiv.org/abs/2611.37727
- Documentacion de docling-core (conversion de DocLang): no disponible como enlace directo en la informacion proporcionada
- Repositorio de Docling: no disponible como enlace directo en la informacion proporcionada
