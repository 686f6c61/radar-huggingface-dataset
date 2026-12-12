# Tonic/halo-wf-materialized-fast

## Resumen

halo-wf-materialized-fast es un artefacto derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de una reconstruccion ("materialized") de un subconjunto de pesos: 24 bloques de pesos muestreados (256 valores float32 cada uno, cuantizados a 4 bits) fueron emitidos por un modelo generador de bits denominado F y posteriormente decodificados e insertados en los pesos del modelo base. El resto de los pesos permanece intacto respecto a Qwen3-4B-Instruct-2507.

El modelo se produce en el marco de la White Circle Halo Competition (track ft-hf, modelo de referencia Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. Su proposito es demostrar la viabilidad de reconstruir pesos funcionales a partir de una representacion comprimida emitida por otro modelo, evaluando la fidelidad de la reconstruccion mediante perplejidad y generacion de sanity check.

La relevancia es acotada: se trata de un experimento de weight-space dentro de una competicion, no de un modelo listo para produccion. La perplejidad del modelo materializado (1,10475) es practicamente identica a la del base (1,10459), y la generacion de sanity check pasa, pero las metricas de error relativo de reconstruccion reportadas son Infinity y el porcentaje de bloques dentro del 5% de error es 0,0. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.022 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Los bloques emitidos usan payloads cuantizados a 4 bits; los pesos materializados se almacenan en el checkpoint en safetensors (precision del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales. No hay entrenamiento desde cero ni fine-tuning convencional: el proceso consiste en tomar 24 bloques de pesos muestreados del modelo base, cada uno de 256 valores float32, que fueron emitidos por el modelo F como payloads cuantizados a 4 bits, y decodificarlos de vuelta a los pesos mediante el script `competition/daytona_materialize.py materialize` ejecutado en una Daytona RTX 4090. Las filas de origen estan en `ab_f_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`.

La innovacion tecnica es de weight-space: se evalua si un modelo generador de bits puede emitir una representacion comprimida de pesos que, al materializarse, reproduzca el comportamiento del modelo original. La variante es "with_scale". Los pesos no muestreados son los originales del base sin modificar. La evaluacion se realiza con `python -m competition.ws_ab` y comparacion de perplejidad en `Tonic/halo-ws-f-ab/materialize_wf_fast.json`. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO, ya que el modelo no se entrena en este repositorio.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base.
- Generacion de codigo, segun el modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este artefacto; depende del base.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este artefacto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado; el base Qwen3-4B-Instruct-2507 puede incluir etiquetas think, pero no se detalla aqui.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion en weight-space compression: el modelo sirve para estudiar si la emision de bits por parte de un modelo generador puede reconstruir pesos funcionales, comparando perplejidad y generacion de sanity check frente al base.
- Validacion de pipelines de materializacion: util para probar el script `competition/daytona_materialize.py` y el flujo de decodificacion de payloads 4-bit en entornos con GPU consumer como la RTX 4090.
- Reproducibilidad de experimentos de competicion: permite replicar la evaluacion `python -m competition.ws_ab` y comparar el JSON de perplejidad `materialize_wf_fast.json` con otras variantes del track ft-hf.
- Benchmarking de fidelidad de reconstruccion: adecuado para medir error relativo por bloque, porcentaje de bloques dentro del 5% y divergencia de perplejidad entre base y materializado.
- Estudio de robustez de cuantizacion 4-bit: al comparar los pesos emitidos con los originales, se puede analizar el impacto de la cuantizacion en bloques de 256 valores float32.
- Docencia y divulgacion sobre weight-space y compresion de modelos: caso concreto y reproducible para explicar la diferencia entre fine-tuning, destilacion y reconstruccion de pesos.
- Pruebas de integracion con transformers y text-generation-inference: al ser un checkpoint compatible con la libreria transformers y con endpoints, sirve para validar despliegues de artefactos derivados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad base (ppl_base) | 1,1045949571331886 |
| Perplejidad materializado (ppl_materialized) | 1,1047495742887588 |
| Bloques muestreados (n_blocks) | 24 |
| Error relativo medio (mean_rel_err) | Infinity |
| Error relativo maximo (max_rel_err) | Infinity |
| Porcentaje de bloques dentro del 5% (pass_5pct) | 0,0 |
| Sanity generation OK | true |
| Variante | with_scale |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 12-16 GB.
- VRAM estimada en cuantizacion 4-bit: alrededor de 2,5-3 GB para pesos, mas overhead; cabe en GPUs consumer de 8 GB.
- GPU recomendadas: RTX 4090 (usada en la materializacion), A100, H100 para despliegues de mayor throughput; RTX 3090/4080 validas para inferencia en cuantizacion.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en cuantizacion 4-bit; en fp16 requiere 12-16 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-wf-materialized-fast | 4.022.468.096 | no disponible | Apache 2.0 | Hugging Face (Tonic) | Artefacto de competicion, pesos parcialmente reconstruidos |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) | Modelo base original, pesos intactos |
| Otras variantes del track ft-hf | no disponible | no disponible | no disponible | no disponible | Resultados en `Tonic/halo-demo-v1` |

No se dispone de datos de rendimiento comparativo mas alla de la perplejidad frente al base.

## Limitaciones y advertencias

- Las metricas de reconstruccion reportan mean_rel_err y max_rel_err como Infinity y pass_5pct = 0,0, lo que indica que la reconstruccion de los bloques muestreados no es fiel en terminos de error relativo, pese a que la perplejidad global apenas cambia.
- El modelo solo modifica 24 bloques de pesos; el resto es el base sin tocar, por lo que su comportamiento es practicamente el del base y no debe interpretarse como un modelo nuevo.
- Riesgo de alucinacion: heredado del modelo base; no se han realizado evaluaciones especificas de factualidad en este artefacto.
- Sesgos: no evaluados en la informacion disponible; se heredan los del base Qwen3-4B-Instruct-2507.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue para este artefacto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de competicion sin evaluacion de produccion, no se recomienda su uso en entornos reales sin validacion adicional.
- La model card indica que los resultados de la competicion estan "in progress" y se actualizan automaticamente; los datos pueden cambiar.
- No hay informacion sobre contexto maximo, tool calling ni modo thinking especificos para este artefacto; deben consultarse en la model card del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de origen de las filas emitidas: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo y resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
- Resultados de perplejidad: https://huggingface.co/Tonic/halo-ws-f-ab/materialize_wf_fast.json
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a Tonic App, agua tonica y tonic water, sin relacion con este artefacto.
