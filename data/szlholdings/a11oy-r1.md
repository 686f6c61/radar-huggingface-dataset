# SZLHOLDINGS/a11oy-r1

## Resumen

Llamk'aq r1 (repo `SZLHOLDINGS/a11oy-r1`) es un adaptador PEFT de tipo LoRA publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer de 0,8 mil millones de parametros. El adaptador esta pensado para generacion de texto conversacional y se distribuye bajo licencia Apache 2.0. El nombre de visualizacion, Llamk'aq, proviene del quechua y significa "trabajador"; segun la model card es solo una etiqueta de presentacion propuesta en el registro de nombres de Chakana, sin efecto sobre el identificador del repositorio.

El modelo no aporta una arquitectura nueva: hereda por completo la del base Qwen3.5-0.8B y anade un conjunto de pesos de adaptacion entrenados mediante SFT sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft`. Segun las recepciones de entrenamiento incluidas en el repositorio, el ajuste se realizo durante 120 pasos sobre 73 filas, con una perdida de entrenamiento final de 0,9317. Se trata, por tanto, de un ajuste muy pequeno orientado a un dominio concreto ("doctrine") mas que a un modelo generalista.

Su relevancia practica es limitada pero acotada: sirve como ejemplo de adaptador ligero desplegable sobre un modelo de menos de mil millones de parametros, apto para entornos con recursos muy restringidos y como base para experimentos de fine-tuning reproducible. El repositorio incluye recibos de entrenamiento y una evaluacion de humo (`smoke-eval-r1.json`) que, segun la propia model card, no declara puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) con adaptador PEFT/LoRA |
| Parametros totales | 0,8B (modelo base); numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base `unsloth/Qwen3.5-0.8B` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) acoplado a `unsloth/Qwen3.5-0.8B`, un transformer decoder-only de 0,8B de parametros. No se introduce ninguna innovacion arquitectonica propia: la atencion, la tokenizacion y la ventana de contexto son las del modelo base. El repositorio no detalla el rango, el alpha ni los modulos objetivo del adaptador.

El entrenamiento se documento mediante recibos verificables en el propio repo (`adapter-unsloth/training_receipt.json`, schema `szl.training_receipt.v2`). Los datos registrados son: modelo base `Qwen/Qwen3.5-0.8B` en la revision `2fc06364715b967f1860aea9cf38778875588b17`, dataset `SZLHOLDINGS/szl-1-doctrine-sft` en la revision `091bf9a5df693649d129974e20af2014e78a4e1e`, 73 filas, 120 pasos y una perdida de entrenamiento de 0,9317. No se indica el numero de tokens procesados, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la tecnica de ajuste (Unsloth aparece en el nombre del recibo, lo que sugiere uso de esa libreria, pero no se confirma en el texto).

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del base Qwen3.5-0.8B.
- Ajuste de dominio orientado a la "doctrina" del dataset `szl-1-doctrine-sft`, cuyo contenido no se describe.
- Razonamiento, codigo y matematicas: capacidades del base, no verificadas para el adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en entornos con VRAM muy limitada: al apoyarse en un base de 0,8B, el adaptador puede cargarse en GPU consumer de gama baja o incluso en CPU, lo que permite iterar sobre respuestas conversacionales sin infraestructura dedicada.
- Experimentos reproducibles de fine-tuning: el repositorio incluye recibos de entrenamiento con revisiones de modelo y dataset, lo que facilita replicar el ajuste y auditar que datos se usaron, algo util en investigacion sobre trazabilidad de adaptadores.
- Aplicaciones de dominio cerrado basadas en la "doctrina" de SZL: el adaptador fue entrenado sobre un dataset especifico de 73 filas, por lo que su uso natural es responder consultas dentro de ese corpus acotado, no como modelo generalista.
- Despliegue en edge o dispositivos con poca memoria: el adaptador en safetensors pesa muy poco y puede combinarse con el base cuantizado (por ejemplo, en GGUF de 4 bits) para inferencia local en portatiles.
- Evaluacion comparativa de adaptadores PEFT: sirve como caso de estudio para medir el efecto de 120 pasos de SFT sobre un base pequeno frente al modelo sin ajustar.
- Integracion en pipelines de generacion de texto con `transformers` y `peft`: al seguir la interfaz estandar de PEFT, puede cargarse con `PeftModel.from_pretrained` sobre el base y usarse en scripts de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `evaluations/smoke-eval-r1.json`, descrito en la model card como "MEASURED outputs, no scores claimed", es decir, salidas de una evaluacion de humo sin puntuaciones declaradas. No hay datos de MMLU, HumanEval, GSM8K ni de ningun otro benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un base de 0,8B, en fp16 rondaria 1,6 GB de pesos mas overhead de activaciones; en cuantizacion de 4 bits podria bajar de 1 GB. El adaptador en si ocupa unos pocos MB. Estas cifras son estimaciones basadas en el tamano del base, no datos publicados en la ficha.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en GPUs integradas o en CPU con llama.cpp.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, y en CPU con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (ruta nativa del adaptador); para cuantizacion, fusionar el adaptador con el base y exportar a GGUF para llama.cpp u Ollama. vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZLHOLDINGS/a11oy-r1 (Llamk'aq r1) | 0,8B base + adaptador PEFT | no disponible | Apache 2.0 | Adaptador SFT sobre Qwen3.5-0.8B, 73 filas, 120 pasos |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 (segun el base) | Modelo generalista sin el ajuste de dominio |
| unsloth/Qwen3.5-0.8B | 0,8B | no disponible | Apache 2.0 (segun el base) | Version del base distribuida por Unsloth, usada como referencia en el repo |

La comparativa se limita al propio base y a su variante de Unsloth, ya que no se dispone de datos de rendimiento del adaptador frente a otros modelos de la misma categoria. No hay benchmarks publicados que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset de ajuste tiene solo 73 filas y su composicion no se documenta, lo que impide evaluar sesgos.
- Riesgo de alucinacion: alto en un modelo de 0,8B sin evaluacion publicada; el ajuste de 120 pasos no corrige las limitaciones factuales del base.
- Limitaciones de contexto o idioma: el campo de idiomas del repositorio esta vacio y la longitud de contexto no se indica; no hay garantia de soporte multilingue mas alla del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del base `unsloth/Qwen3.5-0.8B`, cuyos terminos deben verificarse por separado antes de produccion.
- Caveats para produccion: el modelo es un adaptador PEFT, no un modelo autonomo; requiere cargar el base. La evaluacion incluida es una prueba de humo sin puntuaciones. El repositorio tiene 258 descargas y 0 likes, y la propia model card lo situa en el puesto 55 de 57 modelos de la organizacion por descargas, lo que sugiere un uso muy limitado y poca validacion externa.
- El nombre de visualizacion "Llamk'aq" es solo una etiqueta propuesta en un registro de nombres y no implica ninguna certificacion ni estado de publicacion (la propia card marca `publication_eligible: UNKNOWN`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r1
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/adapter-unsloth/training_receipt.json
- Evaluacion de humo: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/evaluations/smoke-eval-r1.json
- Dataset de ajuste: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
