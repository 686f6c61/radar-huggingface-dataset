# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de los pesos BF16 del modelo NVIDIA-Nemotron-3-Nano-4B, publicado por el usuario Xylolabs. El modelo base lo desarrolla NVIDIA y emplea la arquitectura `nemotron_h`, segun el identificador de arquitectura que aparece en los tags del repositorio. Esta version esta pensada especificamente para ejecucion en hardware Apple Silicon mediante la libreria MLX, lo que permite desplegar un modelo de 4B parametros en equipos Mac con memoria unificada.

La relevancia de esta ficha radica en que ofrece una ruta de cuantizacion con metricas de fidelidad publicadas frente a la referencia BF16: divergencia KL y acuerdo top-1 medidos sobre WikiText-2, un conjunto de chat y un conjunto held-out. El repositorio ocupa 2,3 GB y la cuantizacion de 4 bits reporta un tamano de 2,24 GB, con un acuerdo top-1 del 92,65% en WikiText-2 y del 93,30% en el conjunto de chat respecto al modelo original.

Se trata, por tanto, de una distribucion derivada (no de un modelo entrenado desde cero) cuyo valor esta en la portabilidad a Mac y en la trazabilidad de la perdida de precision. La licencia aplicable es la NVIDIA Nemotron Open Model License, heredada del modelo base, mientras que los ficheros de codigo de la arquitectura se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (segun tag del repo; detalles no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (esta version); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); Apache-2.0 (codigo de arquitectura) |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |
| Tamano del repo | 2,3 GB |
| Tamano de la cuantizacion 4-bit | 2,24 GB |
| Libreria | mlx |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit dfaf35de) |
| Tipo de pipeline | text-generation |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo: cuantiza a 4 bits los pesos BF16 del modelo base NVIDIA-Nemotron-3-Nano-4B. El autor indica que la conversion emplea un esquema de cuantizacion OBS/GPTQ sobre MLX. El tag de arquitectura es `nemotron_h`, y el repositorio incluye los ficheros `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo licencia Apache-2.0, lo que sugiere que la arquitectura requiere codigo personalizado (`custom_code`) para su carga. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la metodologia de evaluacion de la cuantizacion: el autor mide la divergencia KL y el acuerdo top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), ademas de una comprobacion de respuestas (7/7). Esto permite estimar la degradacion real introducida por el paso a 4 bits en lugar de asumirla.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base; no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 2,24 GB permiten ejecutar el modelo en equipos con memoria unificada mediante `mlx_lm.generate`, sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales: el modelo puede generar respuestas multi-turno en local para validar prompts y flujos antes de pasar a un despliegue mayor.
- Evaluacion de cuantizacion en pipelines propios: las metricas KL y top-1 publicadas sirven como referencia para comparar otras cuantizaciones del mismo modelo base.
- Generacion de texto en entornos con recursos limitados: al ocupar 2,24 GB, encaja en escenarios donde no cabe la version BF16 ni variantes de 8 bits.
- Desarrollo y pruebas offline: al ejecutarse con MLX en local, permite iterar sin depender de APIs externas ni de conectividad.
- Comparacion de variantes de precision: el autor publica tambien versiones de 6 y 8 bits, lo que facilita elegir el equilibrio entre tamano y fidelidad segun el caso.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |
| MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos de 4 bits ocupa 2,24 GB; la memoria necesaria para inferencia es superior por el estado de activaciones y cache, pero no se especifica en la informacion disponible.
- Hardware objetivo: Apple Silicon con MLX (memoria unificada). No se documentan GPU NVIDIA en esta publicacion.
- GPU consumer: no aplica directamente; el formato MLX esta orientado a Mac. No se confirma compatibilidad con CUDA.
- Despliegue: `mlx_lm.generate` (comando documentado por el autor). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan y no se garantizan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-4bit (esta) | 4B (no verificado) | no disponible | MLX safetensors 4-bit | Nemotron Open Model License | 2,24 GB, top-1 92,65% en WikiText-2 |
| Nemotron-3-Nano-4B-MLX-6bit (mismo autor) | 4B (no verificado) | no disponible | MLX 6-bit | Nemotron Open Model License | 3,23 GB, top-1 97,63% |
| Nemotron-3-Nano-4B-MLX-8bit (mismo autor) | 4B (no verificado) | no disponible | MLX 8-bit | Nemotron Open Model License | 4,22 GB, top-1 98,51% |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 4B (no verificado) | no disponible | BF16 | Nemotron Open Model License | Referencia sin cuantizar |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otras familias; la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: el acuerdo top-1 frente a BF16 es del 92,65% en WikiText-2, lo que implica una degradacion medible respecto al modelo original.
- Requiere codigo personalizado (`custom_code`) y la libreria MLX; no es un checkpoint estandar de transformers.
- Formato MLX orientado a Apple Silicon: no se confirma su uso en GPU NVIDIA ni en otros runtimes.
- Licencia NVIDIA Nemotron Open Model License: es una licencia "other" con terminos propios; conviene revisar las condiciones de uso comercial antes de produccion.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; son herencia del modelo base.
- Repositorio con pocas descargas (69) y sin likes: menor validacion comunitaria que el modelo original.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
