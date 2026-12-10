# Tonic/halo-ws-f-materialized-x

## Resumen

halo-ws-f-materialized-x es un modelo de lenguaje derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional: es un artefacto experimental generado en el marco de la White Circle Halo Competition (pista ft-hf), un certamen centrado en la manipulacion del espacio de pesos (weight-space). El modelo reconstruye el Qwen3-4B-Instruct-2507 completo a partir de 24 bloques de pesos muestreados (256 valores float32 cada uno, cuantizados a 4 bits) que fueron emitidos por un modelo generador de bits denominado F y posteriormente decodificados e insertados en los pesos base.

La relevancia de este modelo es fundamentalmente academica y de investigacion: demuestra un flujo de compresion y reconstruccion de pesos mediante un codificador generativo, con el objetivo de evaluar la fidelidad de la reconstruccion. El resto de pesos del modelo (la inmensa mayoria) son los originales sin modificar de Qwen3-4B-Instruct-2507. Por tanto, sus capacidades funcionales son esencialmente las del modelo base Qwen3-4B-Instruct-2507, con la salvedad de que 24 bloques concretos han sido sustituidos por versiones reconstruidas.

El modelo tiene 4.022.468.096 parametros, se distribuye en formato safetensors con la libreria transformers y licencia Apache 2.0. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks propios mas alla de las metricas internas de la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no confirmada en la informacion) |
| Tipos de cuantizacion | Pesos en safetensors; 24 bloques muestreados fueron cuantizados a 4 bits en el proceso de emision/reconstruccion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-4B-Instruct-2507. La innovacion no reside en la arquitectura ni en el entrenamiento clasico, sino en el procedimiento de materializacion de pesos: 24 bloques de pesos muestreados (cada uno de 256 valores float32) fueron emitidos por el modelo generador de bits F, cuantizados a 4 bits y posteriormente decodificados de vuelta a float32 e insertados en las posiciones correspondientes del modelo base. El resto de los pesos permanece intacto respecto a Qwen3-4B-Instruct-2507.

El proceso se ejecuto en una Daytona RTX 4090, con las filas fuente en el fichero `ab_f_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. La variante empleada es "with_scale". No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, mas alla de lo heredado del modelo base. Las metricas reportadas incluyen `n_blocks: 24`, `mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0`, `ppl_base: 1.1058688181888656`, `ppl_materialized: 1.1057313897303065` y `sanity_generation_ok: true`.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones propias del modelo base.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en este artefacto).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este artefacto; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 es una variante instruct; no se detalla en la model card).
- Vision o audio: no disponible.
- La evaluacion de cordura (`sanity_generation_ok: true`) indica que el modelo genera texto coherente tras la materializacion.

## Casos de uso

- Investigacion sobre compresion de pesos: el modelo sirve como banco de pruebas para evaluar la fidelidad de tecnicas de emision y reconstruccion de pesos mediante modelos generadores de bits, comparando la perplejidad base frente a la materializada.
- Reproduccion de experimentos de weight-space: util para replicar el pipeline de `competition/daytona_materialize.py` y validar el impacto de sustituir bloques de pesos en un transformer.
- Evaluacion de robustez ante perturbaciones de pesos: permite estudiar como afecta la sustitucion de 24 bloques a las capacidades del modelo base en tareas controladas.
- Generacion de texto general: al conservar la mayoria de pesos originales, puede emplearse como modelo conversacional de 4B parametros en entornos de prototipado.
- Docencia y formacion: ejemplo didactico de como se materializan pesos cuantizados a 4 bits y se reinsertan en un modelo transformer.
- Benchmarking de perplejidad: util para comparar curvas de perplejidad entre el modelo base y variantes materializadas en estudios de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son internas de la competicion:

| Metrica | Valor |
|---|---|
| n_blocks | 24 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| ppl_base | 1.1058688181888656 |
| ppl_materialized | 1.1057313897303065 |
| sanity_generation_ok | true |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB para pesos.
- GPU recomendadas: A100, H100 para despliegue en produccion; RTX 4090 para experimentacion (fue la GPU usada en la materializacion).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-materialized-x | 4.022 M | no disponible | Apache 2.0 | Hugging Face | Artefacto experimental de weight-space |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base del que deriva |
| Otros artefactos de la White Circle Halo Competition | no disponible | no disponible | no disponible | Hugging Face | Variantes de la misma competicion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- `mean_rel_err` y `max_rel_err` son infinitos y `pass_5pct` es 0.0, lo que indica que la reconstruccion de los 24 bloques no cumple el umbral de error relativo del 5 %; la fidelidad de la materializacion es baja en terminos de error relativo.
- A pesar de lo anterior, la perplejidad materializada (1.1057) es practicamente identica a la base (1.1059), lo que sugiere que los bloques sustituidos tienen un impacto minimo en la perplejidad global; no debe interpretarse como una validacion de calidad en tareas especificas.
- Modelo experimental sin validacion independiente en tareas de razonamiento, codigo o matematicas; las capacidades declaradas son las heredadas del modelo base, no verificadas en este artefacto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados no documentados.
- Longitud de contexto no confirmada en la informacion proporcionada.
- Uso comercial permitido por licencia Apache 2.0, pero el artefacto no esta pensado para produccion; su naturaleza experimental desaconseja su uso en sistemas criticos.
- Solo 24 bloques han sido modificados; el resto de pesos son los originales, por lo que el comportamiento es esencialmente el del modelo base con perturbaciones locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-x
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de filas fuente: https://huggingface.co/Tonic/halo-ws-f-ab
- Resultados de materializacion: https://huggingface.co/Tonic/halo-ws-f-ab/materialize_x.json
