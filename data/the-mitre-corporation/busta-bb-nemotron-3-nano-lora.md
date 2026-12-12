# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA

## Resumen

BUSTA-BB-Nemotron-3-Nano es un adaptador LoRA entrenado por The MITRE Corporation sobre el modelo NVIDIA Nemotron-3-Nano-30B-A3B-BF16. Su tarea es el razonamiento sobre ejecución de codigo binario: dado el desensamblado de un basic block x86-64 y un estado de registro de salida deseado, el modelo predice los valores de los registros de entrada y etiqueta cada registro como conocible o no conocible. Forma parte de la familia BUSTA-BB, que incluye una variante paralela sobre Qwen3-1.7B.

El modelo aborda un problema clasico de ingenieria inversa y analisis de binarios: la imposibilidad de determinar de forma unica los valores de entrada a partir de un estado de salida, especialmente cuando multiples entradas producen la misma salida. A diferencia de la variante Qwen, esta version emplea un modelo base de tipo MoE de 30B parametros totales con 3B activos, lo que le permite alcanzar tasas de respuesta valida y cobertura muy superiores en la evaluacion del paper.

Es relevante ahora porque demuestra que el post-entrenamiento con GRPO sobre modelos de razonamiento grandes y eficientes en inferencia (MoE) puede aplicarse con exito a dominios de analisis de bajo nivel tradicionalmente resueltos con herramientas simbolicas o emulacion, y porque publica el adaptador y los pesos fusionados junto con el dataset de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NVIDIA Nemotron-3-Nano-30B-A3B) con adaptador LoRA |
| Parametros totales | 30B en el modelo base; adaptador LoRA de ~207 MB |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (el paper menciona Apache-2.0 para los fine-tunes; consultar terminos de NVIDIA para derivados) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos fusionados disponibles en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA Nemotron-3-Nano-30B-A3B-BF16, un modelo MoE con 30B parametros totales y 3B activos. El post-entrenamiento se realizo con Group Relative Policy Optimization (GRPO) combinado con low-rank adaptation (LoRA), es decir, se optimizo la politica del modelo mediante recompensas sobre predicciones de registros de entrada y etiquetas conocible/no conocible, actualizando solo los pesos de bajo rango.

Los datos de entrenamiento provienen de ejecuciones emuladas de basic blocks extraidos de binarios Windows Portable Executable (PE) del corpus Assemblage. El dataset distribuido contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validacion y 482 de test) de 31 binarios fuente con licencias permisivas. Los splits de entrenamiento, validacion y test son disjuntos por funcion fuente, lo que evita fuga de informacion entre conjuntos. La innovacion tecnica principal es el uso de GRPO para una tarea estructurada de prediccion de estado de registros con etiquetado de incertidumbre (conocible/no conocible), en lugar de un ajuste supervisado clasico.

## Capacidades

- Prediccion de valores de registros de entrada para un unico basic block x86-64 a partir de su desensamblado y de un estado de registro de salida deseado.
- Etiquetado de cada registro devuelto como conocible o no conocible, reconociendo casos en los que multiples valores de entrada son consistentes con la misma salida.
- Generacion de salida estructurada parseable (tasa de respuesta valida del 99,8% en la evaluacion del paper).
- Razonamiento sobre semantica de instrucciones x86-64 y flujo de datos dentro de un basic block.
- Capacidad de cobertura alta de los registros esperados (99,5% en la evaluacion).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de malware: dado el desensamblado de un basic block sospechoso y un estado de salida observado, el modelo propone los valores de entrada plausibles y marca cuales son indeterminables, ayudando al analista a acotar hipotesis sobre configuracion o claves.
- Ingenieria inversa de funciones de validacion: para un bloque que calcula un checksum o comparacion, el modelo puede inferir que valores de entrada producen la salida esperada y senalar registros no recuperables.
- Generacion de casos de prueba para emuladores: las predicciones de registros de entrada sirven como semillas para construir entradas que reproduzcan un estado de salida concreto en un emulador.
- Triaje automatizado en pipelines de analisis de binarios: integrado como paso de pre-analisis sobre bloques basicos extraidos de PE, prioriza que bloques merecen inspeccion manual segun la confianza de las predicciones.
- Investigacion en razonamiento de programas: sirve como banco de pruebas para estudiar como modelos MoE grandes aprenden semantica de bajo nivel mediante GRPO.
- Deteccion de ofuscacion: si el modelo etiqueta como no conocible un numero elevado de registros en un bloque, puede indicar transformaciones que rompen la trazabilidad de datos y justificar analisis adicional.
- Formacion y docencia en reversing: permite ilustrar de forma interactiva la relacion entre estado de entrada y salida en instrucciones x86-64.

## Benchmarks y rendimiento

Resultados del paper sobre 635 ejemplos retenidos del split de test. La tasa valida mide el porcentaje de salidas parseables; la cobertura, el porcentaje de registros esperados predichos; las tres ultimas columnas, la exactitud en valores conocibles, en etiquetas conocible/no conocible y en valores no conocibles.

| Modelo | Valida | Cobertura | Valor conocible | Etiquetas | Valor no conocible |
|---|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

## Requisitos de hardware

- El adaptador LoRA ocupa unos 207 MB; requiere cargar el modelo base Nemotron-3-Nano-30B-A3B en BF16, lo que implica del orden de 60 GB de VRAM solo para pesos (30B parametros a 2 bytes), mas overhead de activaciones y cache KV.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En GPUs de 24 GB no cabe el modelo base completo en BF16.
- En GPUs consumer (RTX 4090 de 24 GB) seria necesario cuantizar el modelo base, pero no se documentan cuantizaciones oficiales del adaptador ni del modelo fusionado en la informacion disponible.
- Opciones de despliegue: transformers con PEFT (documentado en la model card), o los pesos fusionados de `the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano`. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B parametros activos, la inferencia es mas barata que un denso de 30B, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valida / cobertura / valor conocible) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano | 30B MoE (3B activos) + LoRA | no disponible | 99,8% / 99,5% / 95,2% | nvidia-open-model-license | Adaptador y pesos fusionados en HF |
| BUSTA-BB-Qwen3-1.7B | 1,7B denso | no disponible | 94,1% / 89,4% / 85,3% | Apache-2.0 (paper) | Checkpoint en HF |
| Qwen3-1.7B (base) | 1,7B denso | no disponible | 97,2% / 77,8% / 73,2% | Apache-2.0 | HF |
| Nemotron-3-Nano (base) | 30B MoE (3B activos) | no disponible | 72,0% / 68,3% / 63,3% | nvidia-open-model-license | HF |

## Limitaciones y advertencias

- La evaluacion cubre unicamente basic blocks individuales de binarios PE de Windows; el rendimiento en otras arquitecturas, en ejecucion multi-bloque y en programas completos no se ha medido.
- El modelo puede omitir registros, devolver salida malformada o dar valores incorrectos; cada prediccion debe tratarse como candidata y verificarse de forma independiente cuando la correccion importe.
- La exactitud en valores de registros no conocibles es baja (11,8%), por lo que la prediccion de valores concretos en casos indeterminables no es fiable.
- Entrenado y evaluado solo en ingles; no se documenta soporte multilingue.
- La licencia nvidia-open-model-license impone condiciones para redistribuir derivados del modelo base; el paper menciona Apache-2.0 para los fine-tunes, pero debe consultarse el texto de NVIDIA antes de uso comercial.
- No se documentan sesgos especificos, pero el dataset se limita a 31 binarios fuente, lo que puede introducir sesgo hacia patrones de compilacion concretos.
- Riesgo de alucinacion en la generacion de valores de registros plausible pero incorrectos, especialmente en bloques con instrucciones poco representadas en entrenamiento.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA
- Pesos fusionados: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base NVIDIA Nemotron-3-Nano-30B-A3B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base Qwen3-1.7B (variante paralela): https://huggingface.co/Qwen/Qwen3-1.7B
- Paper BUSTA: https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
