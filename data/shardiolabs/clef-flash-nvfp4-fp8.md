# shardiolabs/clef-flash-NVFP4-FP8

## Resumen

`shardiolabs/clef-flash-NVFP4-FP8` es una conversión cuantizada mixta NVFP4/FP8 del modelo `Cloudflare/clef-flash`, un modelo de decisión basado en Qwen3.5-9B (hibrido, con estado Mamba, segun las referencias del autor a "Mamba state"). A diferencia de un LLM generativo convencional, el modelo devuelve probabilidades tipadas de respuesta en lugar de texto generado, lo que lo orienta a tareas de clasificación y decisión estructurada.

La conversión la publica el usuario `shardiolabs` bajo el nombre interno "Keystone r1" y combina capas en NVFP4 (31 familias de capas del transformer) con capas en FP8 (33 familias), restaurando a FP8 todas las familias sensibles detectadas en simulación diagnóstica. El objetivo declarado de alcanzar un 99 % de acuerdo con BF16 en el conjunto held-out no se cumplió: la versión publicada alcanza un 98,224 % de acuerdo en el top-1 frente a BF16, frente al 97,696 % del checkpoint NVFP4 publicado que sustituye.

Es relevante porque documenta de forma inusualmente transparente el proceso de cuantización (calibración con 18 peticiones sintéticas, selección de layout con 41 peticiones, evaluación en 2.192 peticiones / 5.294 preguntas), incluyendo métricas de deriva (KL y TV) y latencias medidas, algo poco habitual en checkpoints cuantizados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con estado Mamba (segun referencias del autor); modelo de decision con cabecera conjunta tipada |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (pool de contexto configurado en SGLang 0.5.22 en las mediciones del autor) |
| Tipos de cuantizacion | Mixta NVFP4 + FP8 (compressed-tensors); 31 familias de capas en NVFP4 y 33 en FP8; `joint_head.safetensors` y `lm_head.weight` en BF16 byte-identico |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de `Cloudflare/clef-flash` y Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (compressed-tensors), exportado con exportador propio; libreria `sglang` |

## Arquitectura y entrenamiento

El modelo base es `Cloudflare/clef-flash`, fijado en la revision `17f0b0ad64efb65d273590632833508766b2aae6`, descrito por el autor como un modelo de decision Qwen3.5-9B. La model card menciona estado Mamba en BF16 durante la inferencia, lo que apunta a una arquitectura hibrida con capas recurrentes de estado (SSM) combinadas con atencion. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion se realizo con ModelOpt 0.47.0 para calibracion y redondeo, y un exportador propio para generar safetensors en formato compressed-tensors, porque el loader FP8 aprobado de ModelOpt acepta escalas por tensor y no por canal. La calibracion emplea 18 peticiones sinteticas de decision generadas de forma independiente; el ajuste de escalas y la seleccion de layout usan un conjunto diagnostico separado de 41 peticiones / 104 preguntas, y el conjunto held-out de 2.192 peticiones / 5.294 preguntas queda excluido de calibracion y seleccion. Los experimentos de sensibilidad y seleccion de layout usan simulacion QDQ con aritmetica BF16; las metricas finales de acuerdo y latencia se obtienen con el loader estandar sin modificar de SGLang. Las parejas de proyecciones fusionadas en NVFP4 comparten sus escalas de activacion y de peso globales.

## Capacidades

- Devuelve probabilidades tipadas de respuesta (decision estructurada), no texto generado.
- Clasificacion y seleccion entre opciones dentro de un conjunto de preguntas por peticion.
- Procesamiento de entradas de hasta ~16k tokens (medido hasta 16.188 tokens reales en el conjunto de latencia).
- Inferencia en un unico dispositivo con SGLang 0.5.22, con KV cache en FP8 E4M3 y estado Mamba en BF16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles; el autor indica explicitamente que los cohortes de texto finitos no cualifican imagenes ni video.

## Casos de uso

- Enrutado y clasificacion de peticiones en pipelines de decision: el modelo devuelve probabilidades tipadas por respuesta, lo que permite umbralizar o aplicar una politica de abstención en lugar de parsear texto libre generado.
- Moderacion y etiquetado automatico de contenido: para cada elemento se formula un conjunto de preguntas con opciones fijas y se usa la distribucion de probabilidades como senal de confianza, con la ventaja de que la salida es directamente consumible por codigo.
- Evaluacion de calidad de respuestas en sistemas de IA: dado un par pregunta-respuesta, el modelo puede puntuar categorias discretas (correcta, parcial, incorrecta) en un formato tipado.
- Clasificacion de documentos largos (hasta ~16k tokens): las latencias medidas (p50 de 1.794 ms a 8k tokens y 3.935 ms a ~16k en GB10) permiten procesar documentos completos en una sola pasada sin troceado.
- Filtrado previo en pipelines de recuperacion (RAG): decidir si un fragmento recuperado es relevante para una consulta antes de pasarlo a un LLM generativo, reduciendo coste y latencia aguas abajo.
- Sistemas de decision de bajo coste en produccion: al ser un modelo de ~9B cuantizado a NVFP4/FP8, el coste por inferencia es menor que el de un LLM generativo de tamano similar, adecuado para volumen alto de decisiones simples.
- Investigacion sobre cuantizacion: el checkpoint y sus artefactos de auditoria sirven como referencia reproducible para estudiar el impacto de NVFP4 frente a FP8 en modelos hibridos con estado Mamba.

## Benchmarks y rendimiento

El autor publica metricas de acuerdo con BF16 (top-1 sobre 5.294 preguntas held-out) y deriva de distribucion en GB10 con SGLang 0.5.22:

| Build (GB10, SGLang 0.5.22) | Top-1 coincidente / 5.294 | Acuerdo (Wilson 95 %) | KL medio | TV medio |
|---|---:|---|---:|---:|
| FP8 publicado | 5.208 | 98,376 % (97,998–98,683 %) | 0,00164187 | 0,0116312 |
| Keystone FP8 r1 (no publicado) | 5.218 | 98,564 % (98,207–98,851 %) | 0,00172332 | 0,0119396 |
| NVFP4 publicado | 5.172 | 97,696 % (97,255–98,066 %) | 0,00344258 | 0,0179021 |
| Keystone mixed r1 (este checkpoint) | 5.200 | 98,224 % (97,832–98,547 %) | 0,00242694 | 0,0150904 |

Latencias medidas (p50 / p95 en milisegundos por peticion, una pregunta, tres rondas con 100 peticiones cronometradas por punto):

| Nominal 200 | Nominal 2k | Nominal 8k | Cerca de 16k |
|---|---|---|---|
| 49,35 / 50,75 | 277,21 / 286,74 | 1.794,37 / 1.827,83 | 3.934,74 / 3.985,80 |

Los medianos reales de tokens fueron 204 (rango 200–210), 2.043 (1.938–2.142), 8.186 (7.841–8.496) y 16.188 (15.569–16.377). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo medido por el autor: un NVIDIA GB10 con 128 GB de memoria unificada. El autor advierte explicitamente que esto no cualifica una GPU de 16 GB.
- VRAM estimada para inferencia: no disponible (el autor indica que el pico de memoria GPU no se midio porque NVML no soporta la consulta en esa maquina; el tamano del paquete es de 10.649.663.746 bytes, que no equivale a memoria en tiempo de ejecucion).
- GPU recomendadas: no disponible; solo se ha validado en GB10.
- Cabe en GPU de consumo: no disponible; no hay validacion en RTX 4090 ni similares.
- Opciones de despliegue: SGLang 0.5.22 con loader estandar (configuracion usada: pool de contexto de 16.384, una peticion concurrente, KV en FP8 E4M3, estado Mamba en BF16, fraccion de memoria estatica 0,50). No hay datos de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50/p95 por peticion de 49,35/50,75 ms a ~200 tokens, 277,21/286,74 ms a ~2k, 1.794,37/1.827,83 ms a ~8k y 3.934,74/3.985,80 ms a ~16k, con una unica peticion en vuelo. No se publica throughput agregado ni concurrencia.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Acuerdo top-1 con BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `shardiolabs/clef-flash-NVFP4-FP8` (este) | Cuantizacion mixta NVFP4/FP8 | no disponible | 16.384 | 98,224 % | Apache-2.0 | Publicado |
| `kurcontko/clef-flash-FP8-Dynamic@7b43c2d` | Cuantizacion FP8 del mismo base | no disponible | no disponible | 98,376 % | Apache-2.0 | Publicado |
| `alpha-x-ai/clef-flash-NVFP4@e676d8e6` | Cuantizacion NVFP4 del mismo base | no disponible | no disponible | 97,696 % | Apache-2.0 | Publicado |
| `Cloudflare/clef-flash` | Modelo base en BF16 | descrito como Qwen3.5-9B | no disponible | referencia | Apache-2.0 | Publicado |

El checkpoint mixto mejora el acuerdo y la deriva frente al NVFP4 publicado con un 3,46 % mas de bytes de paquete, pero no alcanza la deriva del FP8 publicado ni el objetivo del 99 %. La variante Keystone FP8 r1, con mejor acuerdo en GB10 (98,564 %), no se publico porque en el mismo portatil su acuerdo cae a 98,357 % frente al 98,451 % del FP8 publicado y su margen de memoria muestreado es de solo 23,1875 MiB.

## Limitaciones y advertencias

- El objetivo del 99 % de acuerdo con BF16 no se cumplio; el autor lo declara explicitamente y advierte que el acuerdo no equivale a precision frente a etiquetas de referencia ni a equivalencia estadistica.
- El checkpoint solo se ha validado en un GB10 con 128 GB de memoria unificada; no hay evidencia para GPU de 16 GB, otras arquitecturas, concurrencia ni capacidades fuera de texto.
- Los cohortes de evaluacion son de texto y finitos; no cualifican imagenes, video ni otras modalidades.
- La cuantizacion mixta tiene mayor deriva KL/TV que el FP8 publicado (0,002427 frente a 0,001642 de KL medio).
- La latencia con entradas largas de la variante FP8 r1 empeora frente a BF16 segun el autor; no se detalla el comportamiento equivalente del checkpoint mixto.
- Los textos de las peticiones de evaluacion no se redistribuyen, lo que limita la reproduccion exacta de las mediciones.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Al ser una cuantizacion de un modelo de decision, no debe esperarse generacion de texto, tool calling ni razonamiento multi-paso; esas capacidades figuran como no disponibles.
- La licencia Apache-2.0 se hereda del modelo base y la cuantizacion no sustituye sus terminos; el checkpoint conserva el fichero LICENSE original.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/shardiolabs/clef-flash-NVFP4-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Revision fijada del modelo base: https://huggingface.co/Cloudflare/clef-flash/blob/17f0b0ad64efb65d273590632833508766b2aae6/README.md
- Checkpoint FP8 de referencia: https://huggingface.co/kurcontko/clef-flash-FP8-Dynamic
- Checkpoint NVFP4 de referencia: https://huggingface.co/alpha-x-ai/clef-flash-NVFP4
- Modelo Qwen3.5-9B citado como origen de la licencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Artefactos de auditoria y comparacion: rutas relativas citadas en la model card (`../../../comparisons/clef-flash-builds-gb10/`), no disponibles como URL directa en la informacion proporcionada.
