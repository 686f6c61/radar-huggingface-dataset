# RedHatAI/Qwen3.8-27B-speculator.dspark

## Resumen

RedHatAI/Qwen3.8-27B-speculator.dspark es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por Red Hat AI y disenado para acelerar la inferencia de Qwen/Qwen3.8-27B. No es un modelo de proposito general: su unica funcion es proponer hasta 8 tokens por paso de decodificacion, que el modelo verificador (Qwen3.8-27B) valida en paralelo. Implementa el algoritmo DSpark, una extension de DFlash que anade una cabeza de Markov para modelar dependencias intra-bloque y una cabeza de confianza para predecir la aceptacion por posicion.

Con 1.988.431.617 parametros y una arquitectura `DSparkDraftModel` de 5 capas estilo Qwen3, el borrador consume estados ocultos auxiliares de las capas 4, 12, 20, 28, 36, 44, 52 y 60 del modelo objetivo. Su relevancia actual radica en que permite reducir la latencia de generacion de un modelo de 27B sin degradar la calidad de salida, con tasas de aceptacion medias de 4,49 tokens por paso en contexto largo (hasta 1,1M de tokens) y ventajas de throughput frente a MTP (multi-token prediction) en escenarios de baja y media concurrencia.

El checkpoint se publica bajo licencia Apache 2.0, en formato safetensors y bfloat16, y se integra en vLLM mediante la configuracion `--speculative-config` con `method: dspark`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (5 capas estilo Qwen3, backbone de borrador) |
| Parametros totales | 1.988.431.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; el modelo objetivo admite NVFP4 e INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

Datos adicionales de la model card: tamano del repo 24,4 GB; vocabulario del borrador 248.320; mask token ID 248.077; longitud maxima de borrador 8 tokens; capas objetivo auxiliares 4, 12, 20, 28, 36, 44, 52 y 60; cabeza de Markov vanilla de rango 256; cabeza de confianza activada con caracteristicas de Markov.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de 5 capas que se apoya en los estados ocultos intermedios del verificador (Qwen3.8-27B, arquitectura `Qwen3_5ForConditionalGeneration`) extraidos de ocho capas repartidas a lo largo de la profundidad del modelo objetivo. Sobre esa representacion, DSpark anade dos componentes respecto a DFlash: una cabeza de Markov de rango 256 que modela las dependencias entre tokens dentro del bloque propuesto, y una cabeza de confianza que estima la probabilidad de aceptacion de cada posicion, lo que permite truncar el borrador de forma adaptativa. El borrador propone hasta 8 tokens por paso y el verificador los acepta o rechaza en una sola pasada.

El entrenamiento se realizo con la libreria Speculators (version `0.8.0.dev221`, commit `876e2b6`) y partio de un checkpoint DSpark anterior de Qwen3.8-27B (warm start). El dataset fue una version regenerada por Qwen3.8-27B de Open PerfectBlend, con 1.739.710 ejemplos de 8.192 tokens y split 99/1 train-validacion. La extraccion de estados ocultos uso cuatro replicas data-parallel de vLLM 0.29.0 (TP=1) y el entrenamiento cuatro rangos FSDP, todo sobre 8x NVIDIA H200. La funcion de perdida combino entropia cruzada (0,1) y distancia de variacion total (0,9), con optimizador Muon (lr 0,001, muon_lr 0,001), una epoca, `block_size: 8`, `sample_from_anchor: true` y hasta 1.024 anchors por secuencia. El checkpoint publicado corresponde al paso global 107.520, aproximadamente el 75% del plan de una epoca. La validacion se ejecuto en 1x NVIDIA H100.

## Capacidades

- Generacion de borradores especulativos de hasta 8 tokens por paso de decodificacion para Qwen3.8-27B.
- Modelado de dependencias intra-bloque mediante cabeza de Markov (rango 256).
- Prediccion de aceptacion por posicion mediante cabeza de confianza, habilitando truncado adaptativo del borrador.
- Aprovechamiento de estados ocultos de 8 capas del verificador (4, 12, 20, 28, 36, 44, 52, 60).
- Soporte de contexto largo: evaluado con exito hasta 1.114.783 tokens de prompt en MRCR 8-Needle.
- Integracion nativa con vLLM mediante `--speculative-config` y `method: dspark`.
- Compatibilidad con verificadores cuantizados (NVFP4 e INT4) de Qwen3.8-27B.
- No genera texto de forma autonoma ni ejecuta tareas de razonamiento, codigo o tool calling por si mismo: esas capacidades residen en el modelo verificador.

## Casos de uso

- Servicio de chat de baja latencia con Qwen3.8-27B: desplegar el borrador junto al verificador en vLLM reduce el tiempo por token en generacion autoregresiva; con tasas de aceptacion de 4,2 a 5,7 tokens por paso en dominios como QA o razonamiento matematico, se acelera la respuesta percibida sin cambiar la distribucion de salida del modelo objetivo.
- Generacion de codigo en produccion: en HumanEval el borrador alcanza una longitud media de aceptacion de 4,42 tokens, lo que acelera la generacion de codigo en asistentes IDE o pipelines de CI/CD que invocan a Qwen3.8-27B para autocompletado o generacion de tests.
- Razonamiento matematico de alto throughput: la mayor longitud de aceptacion (5,74 en math_reasoning) se traduce en el mayor ahorro de pasos de decodificacion, adecuado para servicios de resolucion de problemas matematicos o generacion de cadenas de razonamiento largas.
- Atencion al cliente automatizada con contexto largo: el borrador mantiene longitudes de aceptacion entre 4,0 y 4,8 tokens en prompts de 4K a 1M de tokens (MRCR 8-Needle), por lo que es apto para conversaciones multi-turno con historial extenso y documentos adjuntos.
- RAG sobre corpus extensos: con una aceptacion media de 4,81 en el dominio rag y 4,49 en contexto largo, acelera la generacion de respuestas fundamentadas en documentos recuperados de cientos de miles de tokens.
- Traduccion y resumen de documentos: aceptacion media de 4,55 en traduccion y 3,94 en resumen, util en pipelines de procesamiento documental por lotes donde el coste por token es critico.
- Agentes con tool calling: aunque la aceptacion en tool_call es la mas baja (3,76), sigue por encima de 1 token por paso y reduce la latencia de bucles agente-herramienta en los que el modelo objetivo emite llamadas estructuradas.
- Despliegue economico con verificador cuantizado: combinado con RedHatAI/Qwen3.8-27B-NVFP4 o INT4, permite servir un modelo de 27B acelerado en GPUs con menos memoria que un despliegue en bfloat16.

## Benchmarks y rendimiento

Tasas de aceptacion por posicion con verificador denso Qwen/Qwen3.8-27B en vLLM 0.29.0:

| Dataset | Longitud de aceptacion | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HumanEval | 4,42 | 82,5% | 65,4% | 51,4% | 40,9% | 33,0% | 27,0% | 22,7% | 19,5% |
| math_reasoning | 5,74 | 89,6% | 79,9% | 70,1% | 61,2% | 53,7% | 45,9% | 39,6% | 33,8% |
| qa | 4,22 | 79,0% | 62,0% | 49,1% | 39,1% | 31,3% | 25,2% | 19,9% | 15,9% |
| question | 3,80 | 78,0% | 58,2% | 43,0% | 31,9% | 24,1% | 18,6% | 14,6% | 11,6% |
| rag | 4,81 | 83,9% | 69,6% | 57,3% | 47,4% | 39,4% | 32,9% | 27,3% | 22,9% |
| summarization | 3,94 | 81,8% | 63,3% | 48,1% | 35,2% | 25,3% | 18,1% | 12,8% | 9,4% |
| tool_call | 3,76 | 77,9% | 57,6% | 42,4% | 31,4% | 23,6% | 18,0% | 14,1% | 11,2% |
| translation | 4,55 | 83,4% | 68,1% | 55,5% | 44,6% | 35,7% | 28,7% | 22,2% | 17,3% |
| writing | 3,77 | 77,7% | 57,6% | 42,6% | 31,7% | 23,9% | 18,4% | 14,4% | 11,4% |

Aceptacion en contexto largo (MRCR 8-Needle, 8 tokens especulativos):

| Longitud de prompt | Peticiones unicas | Longitud media de aceptacion |
|---|---:|---:|
| 4K-8K | 29 | 4,745 |
| 8K-16K | 24 | 4,041 |
| 16K-32K | 21 | 4,627 |
| 32K-65K | 25 | 4,484 |
| 65K-131K | 23 | 4,345 |
| 131K-262K | 26 | 4,843 |
| 262K-524K | 24 | 4,671 |
| 524K-1M | 38 | 4,400 |
| 1M+ | 14 | 4,297 |
| Overall | 224 | 4,492 |

Longitud maxima de prompt exitosa: 1.114.783 tokens. Frente a MTP (multi-token prediction) con los mismos 8 tokens especulativos, DSpark reporta mayor throughput y mejor interactividad en HumanEval, math reasoning y RAG; la ventaja es mayor en concurrencia baja y media (especialmente en math reasoning) y se mantiene positiva, aunque se estrecha, en concurrencia 128. No se publican cifras absolutas de throughput ni latencia en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 4 GB en bfloat16 (1.988.431.617 parametros x 2 bytes), mas el coste de los estados ocultos auxiliares de 8 capas del verificador.
- VRAM total del sistema: dominada por el verificador Qwen3.8-27B; en bfloat16 requiere del orden de 54 GB de pesos, por lo que se recomienda A100 80 GB, H100 80 GB o H200. Con verificadores cuantizados NVFP4 o INT4 el requisito baja sustancialmente.
- GPUs de entrenamiento y validacion documentadas: 8x NVIDIA H200 para entrenamiento (4 extraccion + 4 FSDP) y 1x NVIDIA H100 para validacion.
- GPU de consumo: no es viable servir el verificador de 27B en bfloat16 en una GPU de consumo; con cuantizacion agresiva del verificador podria plantearse en GPUs de 24 GB, aunque no hay datos publicados al respecto.
- Despliegue: vLLM 0.29.0 con `--speculative-config '{"model":"RedHatAI/Qwen3.8-27B-speculator.dspark","num_speculative_tokens":7,"method":"dspark"}'`; no se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo la comparativa relativa frente a MTP descrita en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| RedHatAI/Qwen3.8-27B-speculator.dspark | Borrador especulativo DSpark | 1,99B | 262.144 (configurado) | Apache 2.0 | Cabeza de Markov + cabeza de confianza; aceptacion media 4,49 en contexto largo |
| MTP (multi-token prediction) de Qwen3.8-27B | Borrador especulativo MTP | no disponible | no disponible | Apache 2.0 | Mismos 8 tokens especulativos; DSpark reporta mayor throughput, ventaja que se estrecha a concurrencia 128 |
| DFlash (version previa de DSpark) | Borrador especulativo | no disponible | no disponible | no disponible | DSpark lo extiende con cabeza de Markov y cabeza de confianza |

No se dispone de datos publicados de otros borradores especulativos comparables (por ejemplo, borradores EAGLE o Medusa) para Qwen3.8-27B en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: solo tiene sentido acoplado a Qwen/Qwen3.8-27B como verificador; no puede usarse para generar texto por si mismo.
- La aceptacion decae con la posicion dentro del bloque: en tool_call, writing y summarization la posicion 7 cae por debajo del 12%, por lo que el beneficio real depende del truncado adaptativo de la cabeza de confianza.
- La ventaja frente a MTP se reduce a concurrencia alta (128), por lo que en despliegues de muy alto throughput la ganancia puede ser marginal.
- El checkpoint corresponde al 75% del entrenamiento planificado (paso 107.520 de una epoca), no a un modelo completamente entrenado.
- El contexto configurado es de 262.144 tokens, aunque se han validado prompts de hasta 1.114.783 tokens en MRCR 8-Needle; no hay garantia de comportamiento equivalente fuera de la ventana configurada.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad del borrador; los sesgos del sistema recaen sobre el verificador.
- Requiere vLLM 0.29.0 o superior y la libreria Speculators; no hay soporte documentado en otros motores de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- El modelo usa `custom_code`, lo que implica ejecucion de codigo remoto al cargarlo; conviene auditar el repositorio antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dspark
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Verificador cuantizado NVFP4: https://huggingface.co/RedHatAI/Qwen3.8-27B-NVFP4
- Verificador cuantizado INT4: https://huggingface.co/RedHatAI/Qwen3.8-27B-INT4
- Libreria Speculators: https://github.com/vllm-project/speculators
- Commit de entrenamiento: https://github.com/vllm-project/speculators/commit/876e2b6f2ec84725a63fe5de25355c3c66537563
- Dataset Open PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
