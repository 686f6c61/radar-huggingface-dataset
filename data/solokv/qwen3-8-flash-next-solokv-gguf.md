# solokv/Qwen3.8-Flash-Next-SoloKV-GGUF

## Resumen

Qwen3.8-Flash-Next-SoloKV-GGUF es una distribucion GGUF del modelo base Qwen/Qwen3.8-Flash-Next publicada por el usuario solokv. Se trata de una cuantizacion UD-IQ4_XS de un modelo de arquitectura Mixture of Experts (MoE) con 125 mil millones de parametros totales y 5 mil millones activos por token, repartidos en 48 capas. La peculiaridad de esta distribucion es que integra en los propios tensores y metadatos del GGUF una compresion de la cache KV denominada SoloKV-INT4: doce capas de atencion se fusionan en una sola ranura KV compartida.

El problema que aborda es el coste de memoria y computo asociado a la cache KV en contextos muy largos. Segun la model card del autor, la configuracion SoloKV reduce la cache de atencion de aproximadamente 6,17 GiB (cache KV nativa de 12 capas a 256K de contexto) a unos 313 MiB, es decir, un factor nominal de 24x, sin necesidad de pasar flags adicionales al cargador: basta usar un binario de llama.cpp con soporte SoloKV. La transformacion es reversible mediante la variable de entorno SOLOKV_DISABLE=1, lo que permite comparar contra la linea base de 12 capas sobre el mismo archivo.

Es relevante para desarrolladores que despliegan modelos MoE de gran tamano con ventanas de contexto extremadamente largas (hasta 262144 tokens segun el ejemplo de arranque) en hardware con memoria limitada, como una unica GPU A100 de 40 GB. El repositorio ocupa 93,9 GB y se publica bajo la Qwen Community License 1.0 para los pesos base, con los tensores de proyeccion SoloKV bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 48 capas, 12 capas de atencion en configuracion SoloKV |
| Parametros totales | 125B (segun model card; alcance del recuento sin verificar) |
| Parametros activos | 5B (A5B) |
| Longitud de contexto | 262144 tokens (segun ejemplo de ejecucion con -c 262144) |
| Tipos de cuantizacion | UD-IQ4_XS (pesos); cache KV SoloKV en INT4 (Q4_0) y sidecar FP8 (Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (pesos base); Apache-2.0 (tensores SoloKV y sidecars) |
| Formato de pesos | GGUF, repartido en 4 ficheros (00001-of-00004) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next emplea una arquitectura Mixture of Experts con 125B de parametros totales, 5B activos y 48 capas. La distribucion GGUF de solokv deriva de la cuantizacion UD-IQ4_XS de Unsloth y anade la modificacion SoloKV: doce capas de atencion se combinan en una ranura KV compartida, con tensores de proyeccion calibrados embebidos en el propio GGUF y en los metadatos. Ademas de la cache integrada, el repositorio incluye sidecars independientes en solokv_caches/ (solokv_fp8.gguf y solokv_int4.gguf) para activar las variantes FP8 y INT4 por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO, ni se detalla si el modelo base incorpora decodificacion especulativa u otras innovaciones. La model card solo documenta la intervencion sobre la cache KV. En cuanto a la calibracion de SoloKV, el autor publica una tabla de benchmarks planificada pero, en la version disponible, las celdas de PPL de WikiText-2, GSM8K, HumanEval y NIAH 8K-256K aparecen sin valores.

## Capacidades

- Generacion de texto autoregresiva con contexto extremadamente largo, hasta 262144 tokens segun el ejemplo de lanzamiento.
- Modelo MoE con 5B de parametros activos: razonamiento y generacion con coste de computo por token reducido frente a un modelo denso de 125B.
- Soporte de cuantizacion GGUF para ejecucion en llama.cpp (llama-server y llama-cli).
- Activacion automatica de la cache KV SoloKV sin flags extra; modo de comparacion mediante SOLOKV_DISABLE=1.
- Variantes de cache KV configurables: INT4 (Q4_0) embebido y sidecars FP8 (Q8_0) e INT4 (Q4_0).
- Soporte de tool calling, agentes y razonamiento multiturno: no disponible en la informacion proporcionada.
- Capacidades multilingues y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de contexto largo en una sola GPU A100-40GB: el autor valida el modelo en A100-40GB con 256K de contexto, donde la cache KV SoloKV ocupa unos 313 MiB frente a los aproximadamente 6,17 GiB de la cache de 12 capas, lo que hace viable mantener el modelo cargado con ventana completa.
- Procesado de documentos extensos, informes tecnicos o bases de codigo: el contexto de 262144 tokens permite ingerir documentos completos sin troceado, y la reduccion de cache KV evita que esta consuma la mayor parte de la VRAM.
- Servicio de chat multicliente con llama-server: el ejemplo de la model card (llama-server con -ngl 99, --host 127.0.0.1, --port 8000) sirve de punto de partida para exposicion como API HTTP; la cache KV compartida reduce la huella por sesion en comparativa con la configuracion de 12 capas.
- Evaluacion reproducible de la compresion de cache: activando SOLOKV_DISABLE=1 se ejecuta la linea base de 12 capas sobre el mismo archivo GGUF, lo que permite comparar perplejidad y tareas de recuperacion sobre una misma infraestructura.
- Inferencia en entornos con presupuesto de memoria ajustado: la combinacion de cuantizacion UD-IQ4_XS del modelo base con cache KV SoloKV en INT4 minimiza la memoria total, adecuada para nodos de despliegue con GPUs de menor capacidad.
- Integracion en pipelines de datos y coding assistants locales: con 5B de parametros activos y formato GGUF, puede servir como modelo de generacion de codigo y texto en herramientas cliente que hablan con llama-server, siempre que el software tenga compilado el soporte SoloKV.
- Laboratorio de investigacion en compresion de estado KV: la publicacion DELOS en Zenodo y el repositorio SoloKV ofrecen un caso reproducible para medir el impacto de fusionar capas de atencion en una ranura compartida.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks planificada, ejecutada sobre A100-40GB, pero las celdas de resultados no contienen valores publicados: aparecen como "-" para WikiText-2 PPL, GSM8K, HumanEval y NIAH 8K-256K en las tres configuraciones (12 capas oficial, SoloKV-FP8 y SoloKV-INT4).

| Configuracion | Ratio KV nominal | WikiText-2 PPL | GSM8K Math | HumanEval Code | NIAH 8K-256K | Cache KV 256K |
|---|---|---|---|---|---|---|
| KV de 12 capas (UD-IQ4_XS) | baseline | - | -/60 (-%) | -/64 (-%) | -/- (-%) | - |
| SoloKV-FP8 (Q8_0) | solokv_fp8 | - | -/60 (-%) | -/64 (-%) | -/- (-%) | - |
| SoloKV-INT4 (Q4_0) | solokv_int4 | - | -/60 (-%) | -/64 (-%) | -/- (-%) | - |

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico verificable es el de la cache de atencion: unos 313 MiB con SoloKV-INT4 a 256K de contexto frente a aproximadamente 6,17 GiB con la cache nativa de 12 capas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma completa. El repositorio ocupa 93,9 GB en 4 ficheros GGUF (UD-IQ4_XS); el modelo base en cuantizacion IQ4_XS requiere una GPU con capacidad suficiente para los pesos cuantizados mas la cache KV y los buffers de activacion. El autor valida el despliegue en una A100-40GB.
- GPU recomendadas: A100-40GB segun la validacion del autor. Para el resto de modelos no se proporcionan datos de compatibilidad.
- Cache KV: aproximadamente 313 MiB con SoloKV-INT4 a 256K de contexto, frente a unos 6,17 GiB con la cache KV nativa de 12 capas.
- Opciones de despliegue: llama.cpp mediante llama-server o llama-cli con soporte SoloKV. La model card indica que no se necesitan flags adicionales para activar la cache compartida. No se mencionan vLLM, TGI ni Ollama.
- Llamada de referencia: llama-server -m Qwen3.8-Flash-Next-UD-IQ4_XS-SoloKV-INT4-00001-of-00004.gguf -c 262144 -ngl 99 --host 127.0.0.1 --port 8000
- Latencia y throughput estimados: no disponibles.
- Comportamiento en GPU de consumo (RTX 4090, etc.): no disponible; el dato de compatibilidad no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-SoloKV-GGUF (este) | 125B totales / 5B activos (MoE) | 262144 tokens | SoloKV-INT4, ~313 MiB a 256K (frente a ~6,17 GiB de 12 capas) | Qwen Community License 1.0 + Apache-2.0 (tensores SoloKV) | llama.cpp con SoloKV |
| Qwen3.8-Flash-Next (base) | 125B totales / 5B activos (MoE) | no disponible en la informacion | cache KV nativa de 12 capas | Qwen Community License 1.0 | GGUF, llama.cpp y otros |
| Qwen3.8-Flash-Next UD-IQ4_XS (Unsloth GGUF) | 125B totales / 5B activos (MoE) | no disponible en la informacion | cache KV nativa de 12 capas | Qwen Community License 1.0 | llama.cpp |
| Modelos comparables de otro tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de resultados de benchmarks que permitan comparar el rendimiento de esta distribucion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los datos de benchmarks de la model card no estan cumplimentados: no hay evidencia publicada en este repositorio de la perdida de calidad (PPL, GSM8K, HumanEval, NIAH) que introduce la fusion de 12 capas de atencion en una ranura KV compartida.
- El alcance del recuento de parametros esta marcado como no verificado; los 125B y 5B activos provienen de la model card del autor y no se han comprobado en el contexto de la informacion.
- El despliegue exige un build de llama.cpp con soporte SoloKV. Con binarios estandar el GGUF no activara la cache compartida; el autor indica que la carga automatica solo se produce con SoloKV-enabled llama-server o llama-cli.
- La transformacion SoloKV es intrusiva en la arquitectura de atencion (12 capas comparten una unica ranura KV), con el riesgo de degradacion en tareas que dependen de representaciones por capa, como recuperacion en contexto largo o razonamiento fino.
- La licencia Qwen Community License 1.0 impone condiciones de uso no revisadas en detalle en la informacion disponible; es necesario consultar LICENSE antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue mas alla de lo que indique la documentacion del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos de esta clase; no se han publicado evaluaciones de fidelidad ni tasas de alucinacion para esta cuantizacion.
- Peso de distribucion: 93,9 GB en 4 ficheros GGUF, lo que requiere almacenamiento y ancho de banda considerables para descarga y carga.
- La cuantizacion UD-IQ4_XS combinada con cache KV en INT4 introduce dos fuentes de perdida de precision; el sidecar FP8 puede usarse como alternativa si se prioriza la fidelidad de la cache sobre la memoria.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen3.8-Flash-Next-SoloKV-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio SoloKV: https://github.com/Alexios-M/SoloKV
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- Patrocinador: https://ifdian.net/a/1024M
