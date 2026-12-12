# Tonic/halo-wf-materialized-v2

## Resumen

halo-wf-materialized-v2 es un artefacto derivado de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario Tonic en Hugging Face. No se trata de un fine-tuning convencional ni de un modelo entrenado de forma independiente: es una reconstruccion funcional en la que 24 bloques de pesos muestreados del modelo base (cada uno de 256 valores float32, transportados como payloads cuantizados a 4 bits) fueron emitidos por un modelo generador de bits denominado F y posteriormente decodificados e insertados de vuelta en la matriz de pesos original. El resto de los pesos permanece intacto respecto al modelo base.

El modelo se produce en el marco de la White Circle Halo Competition (pista ft-hf, modelo de referencia Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. La relevancia tecnica es acotada: sirve como demostracion de reconstruccion en el espacio de pesos (weight-space) y como artefacto de evaluacion para comparar la perplejidad del modelo base frente al materializado, no como un modelo de proposito general listo para produccion.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros (segun safetensors), con licencia Apache 2.0 y un repositorio de 8,1 GB. No se dispone de informacion sobre idiomas soportados declarados por el autor ni de resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el artefacto transporta 24 bloques de pesos como payloads cuantizados a 4 bits; el checkpoint publicado esta en safetensors sin cuantizacion declarada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. La intervencion realizada no modifica la topologia: se seleccionan 24 bloques de pesos de 256 valores float32 cada uno, un modelo generador de bits (F) emite los payloads correspondientes, estos se cuantizan a 4 bits y se decodifican de vuelta a float32 para sobrescribir los valores originales en la matriz de pesos. El resto de los pesos son los del modelo base sin tocar.

No se describe en la informacion disponible un proceso de entrenamiento adicional, RLHF, DPO ni composicion de dataset. La variante declarada es "with_scale" y el proceso de materializacion se ejecuto con `competition/daytona_materialize.py materialize` sobre una GPU RTX 4090 en Daytona, tomando como origen las filas de `ab_f_v2_v2_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. La evaluacion asociada compara perplejidad base frente a materializada mediante `python -m competition.ws_ab`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y generacion de codigo en la medida en que lo soporte el modelo base (no se detalla en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: el artefacto demuestra reconstruccion de pesos en el espacio de pesos (weight-space) a partir de bits emitidos por un modelo generador; la sanity generation se declara correcta (`sanity_generation_ok: true`).

## Casos de uso

- Investigacion en reconstruccion de pesos: usar el artefacto para reproducir el pipeline de materializacion (`daytona_materialize.py`) y estudiar la fidelidad de la reconstruccion a partir de payloads de 4 bits.
- Evaluacion de perplejidad comparada: comparar `ppl_base` (1,1091946638496304) frente a `ppl_materialized` (1,1093964548472879) para cuantificar el impacto de la intervencion en la distribucion de salida.
- Docencia y divulgacion sobre weight-space: ilustrar como pequenas modificaciones en bloques de pesos afectan (o no) al comportamiento generativo de un modelo de 4B.
- Base para experimentos de cuantizacion: reutilizar los payloads de 4 bits como caso de estudio de cuantizacion y decodificacion en un transformer denso.
- Referencia en competiciones de modelos: servir como artefacto de comparacion en la pista ft-hf de la White Circle Halo Competition.
- Pruebas de integracion con transformers: validar pipelines de carga y generacion con modelos derivados de Qwen3-4B-Instruct-2507 en entornos de investigacion.

## Benchmarks y rendimiento

La model card reporta metricas internas de la competicion, no benchmarks estandar:

| Metrica | Valor |
|---|---|
| n_blocks | 10 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| ppl_base | 1,1091946638496304 |
| ppl_materialized | 1,1093964548472879 |
| sanity_generation_ok | true |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores de error relativo infinito y `pass_5pct` de 0,0 indican que la reconstruccion no supera el umbral de tolerancia del 5 % en la comparacion bloque a bloque, pese a que la generacion de sanity funciona.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 8 GB para los 4.022 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3,5 GB (estimaciones a partir del numero de parametros, no verificadas para este artefacto).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (la propia model card indica que la materializacion se ejecuto en una RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan declarados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-wf-materialized-v2 | 4.022.468.096 | no disponible | ppl_materialized 1,1093964548472879; sanity OK; pass_5pct 0,0 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 millones | no disponible | ppl_base 1,1091946638496304 | Apache 2.0 | Hugging Face |
| Alternativas de 4B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es frente al modelo base, que muestra una perplejidad practicamente identica (diferencia de aproximadamente 0,0002) pese a los errores relativos infinitos en la comparacion bloque a bloque.

## Limitaciones y advertencias

- El artefacto no supera el criterio de tolerancia de la competicion: `mean_rel_err` y `max_rel_err` son infinitos y `pass_5pct` es 0,0, lo que indica que la reconstruccion de los bloques muestreados no es fiel dentro del 5 %.
- No es un modelo entrenado para produccion: es una reconstruccion funcional de un modelo base con 24 bloques de pesos sustituidos; su comportamiento fuera de la sanity generation no esta caracterizado.
- No se declaran idiomas soportados ni evaluaciones multilingues.
- No hay datos publicados de sesgos, alucinacion o robustez para este artefacto concreto.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3-4B-Instruct-2507.
- La model card indica que los resultados de la competicion se actualizan automaticamente y que el entrenamiento/evaluacion estaba en curso en el momento de la publicacion (2026-12-12 10:33 UTC); las metricas pueden cambiar.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de origen de los bits emitidos: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo de resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
