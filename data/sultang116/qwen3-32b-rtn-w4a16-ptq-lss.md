# Sultang116/Qwen3-32B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) del tipo RTN (round-to-nearest, sin calibracion) en formato weight-only W4A16: los pesos se almacenan en enteros de 4 bits con grupo de tamano 128 y simetria, mientras que las activaciones permanecen en bfloat16. El resultado es un repositorio de 19,2 GB que contiene 32.762.123.264 parametros y que se carga con vLLM mediante el kernel Marlin.

El modelo no es un lanzamiento de proposito general, sino una celda de un grid experimental controlado (coleccion PTQ-LSS) disenado para medir como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se construyeron con la misma receta, datos de calibracion y versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base.

Su relevancia es metodologica: ofrece un punto de referencia reproducible para estudiar el impacto de la cuantizacion en la fidelidad conductual de un modelo de 32B. La propia model card advierte de una degradacion notable de perplejidad (de 7,608 a 11,050 en WikiText-2, un +45,24 %), lo que lo hace poco adecuado para produccion y util sobre todo como objeto de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B); pesos cuantizados con compressed-tensors |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones bf16; lm_head en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`), un transformer decoder-only denso de aproximadamente 32,8 mil millones de parametros. Sobre esa base no se ha realizado ningun entrenamiento adicional: la unica transformacion es una cuantizacion post-entrenamiento de solo pesos.

La receta de cuantizacion es RTN (round-to-nearest) sin calibracion, aplicada con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Los pesos se cuantizan a enteros de 4 bits con estrategia de grupo de tamano 128, simetria activada y observer `memoryless_minmax`; la capa `lm_head` se excluye y se conserva en bfloat16. El checkpoint se ha verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. La model card incluye un fichero `recipe.yaml` con la receta exacta, metadatos de construccion en `agent30_build.json` y un fingerprint de integridad (`ckpt_sha`) junto con hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-32B.
- Razonamiento y matematicas: capacidades propias del modelo base, aunque degradadas por la cuantizacion (ver seccion de rendimiento).
- Generacion de codigo: capacidad heredada del base, no evaluada en este checkpoint.
- Tool calling y function calling: no documentado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: la model card no menciona etiquetas think ni modos de razonamiento extendido para este checkpoint.
- Vision y audio: no soportados (modelo de texto).
- Uso previsto declarado: exclusivamente investigacion en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de robustez frente a cuantizacion: comparar las salidas de este checkpoint con las del Qwen3-32B en bf16 sobre el mismo conjunto de prompts para medir la deriva conductual introducida por RTN W4A16. Es el uso para el que fue creado.
- Simulacion social controlada: emplear el modelo para generar respuestas sinteticas a encuestas en experimentos donde la cuantizacion es la variable independiente, aprovechando que la coleccion PTQ-LSS mantiene constantes receta y datos de calibracion.
- Prediccion de efectos de tratamiento: replicar tareas de estimacion de tratamiento en estudios de simulacion, comparando el sesgo del checkpoint cuantizado frente al base en bf16.
- Benchmarking de kernels de cuantizacion: validar el comportamiento del kernel Marlin de vLLM 0.25.0 con pesos int4 grupo 128 en una GPU concreta, midiendo throughput y latencia frente a bf16.
- Analisis de perplejidad y calibracion: usar el checkpoint como caso de estudio de la perdida de calidad (+45,24 % de PPL en WikiText-2) y correlacionarla con metricas de tarea en simulacion.
- Reproducibilidad de pipelines PTQ: servir de referencia para verificar que una receta RTN reproducible (con `recipe.yaml`, `agent30_build.json` y `SHA256SUMS`) produce artefactos identicos en distintas maquinas.
- Docencia e investigacion sobre cuantizacion: ilustrar en un curso o articulo el coste de calidad de la cuantizacion int4 sin calibracion frente a metodos con calibracion como GPTQ o AWQ.

## Benchmarks y rendimiento

La model card solo reporta perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (RTN W4A16) | 11,050 | +45,24 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,2 GB en disco; en vLLM con pesos int4 y cache KV en bf16, el modelo completo requiere del orden de 20-24 GB de VRAM para contexto corto, creciendo con la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para margen amplio de contexto; una RTX 4090 de 24 GB puede alojar los pesos pero deja poco espacio para cache KV en contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto limitado; en GPUs de 16 GB no cabe con holgura.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 32,8 B | int4 W4A16, grupo 128 | no disponible | 11,050 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32,8 B | ninguna (bf16) | no disponible en la informacion | 7,608 | Apache-2.0 | Hugging Face |
| Otros checkpoints PTQ-LSS (GPTQ/AWQ, 4 y 8 bits) | 32,8 B | GPTQ o AWQ, int4/int8 | no disponible | no disponible | Apache-2.0 | Coleccion PTQ-LSS en Hugging Face |

La comparacion directa con alternativas de la misma categoria (por ejemplo, otras cuantizaciones de Qwen3-32B publicadas por terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad significativa: la perplejidad aumenta un 45,24 % respecto al base en bf16, un coste alto atribuible a la ausencia de calibracion en RTN.
- Uso previsto restringido: es un checkpoint de investigacion para simulacion social; el autor declara explicitamente que no esta ajustado ni evaluado para otros usos.
- Riesgo de alucinacion: no cuantificado en la model card; previsiblemente mayor que en el modelo base por la perdida de fidelidad de los pesos.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-32B.
- Limitaciones de contexto e idioma: no documentadas para este checkpoint; dependen del modelo base.
- Licencia: Apache-2.0, permite uso comercial, pero el autor desaconseja usos distintos de la investigacion y no ofrece garantias.
- Compatibilidad de despliegue limitada: verificado solo con vLLM 0.25.0 y kernel Marlin; otros runtimes pueden no cargar el formato `pack-quantized`.
- Trazabilidad: conviene verificar el fingerprint `ckpt_sha` y los hashes de `SHA256SUMS` antes de usar el checkpoint en experimentos.
- Popularidad muy baja (30 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
