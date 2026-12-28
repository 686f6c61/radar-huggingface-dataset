# Neurint/MiniCPM5-2B-GGUF

## Resumen

Neurint/MiniCPM5-2B-GGUF es una cuantizacion en formato GGUF del modelo MiniCPM5-2B de OpenBMB, realizada por el usuario Neurint y orientada a la ejecucion en dispositivos de movilidad (telefonos Android y hardware de gama baja). El modelo original cuenta con 2.516.756.480 parametros y un pipeline de generacion de texto; la cuantizacion no modifica los pesos en cuanto a entrenamiento, solo reduce la precision mediante una matriz de importancia (imatrix).

La innovacion principal de esta variante frente a la cuantizacion estandar de OpenBMB es el uso de una importancia matriz calculada sobre 120 x 512 tokens de prosa, codigo y documentacion, que permite conservar mejor la calidad original con el mismo tamano de archivo (1,56 GB en Q4_K_M). En la evaluacion del autor (32 x 512 tokens), el modelo obtiene una perplejidad relativa de x1,041 y una divergencia KL de 0,058, frente a x1,054 y 0,068 de la version Q4_K_M de OpenBMB.

Es relevante ahora porque la cuantizacion con imatrix esta disponible en un unico archivo GGUF, compatible con llama.cpp y aplicaciones basadas en el, y porque ofrece una alternativa de libre uso (licencia Apache 2.0) para despliegue local en entornos con recursos muy limitados. El contexto y los idiomas dependen del modelo base, que solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base MiniCPM5-2B; no se detalla en la informacion disponible) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con matriz de importancia (imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `MiniCPM5-2B-imatrix-Q4_K_M.gguf`, SHA-256 `d0b2278f0c0bf94b4f87c6a25bdae4f6efbe528d951d58f38e6ea85106ff9e27`) |

## Arquitectura y entrenamiento

Este repositorio es una cuantizacion del modelo MiniCPM5-2B de OpenBMB mediante `llama-quantize`, a partir del archivo `MiniCPM5-2B-Q8_0.gguf` del autor original y con una matriz de importancia construida con 120 x 512 tokens de prosa, codigo y documentacion en ingles. No se ha realizado ningun entrenamiento adicional sobre el modelo; el objetivo unico es reducir el peso a 1,56 GB en Q4_K_M manteniendo la mayor calidad posible en comparacion con otras cuantizaciones del mismo tamano.

La metodologia de imatrix es la innovacion tecnica destacable de esta variante: la matriz se calcula sobre un corpus independiente del utilizado para la evaluacion, que consta de 32 x 512 tokens de prosa, codigo y documentacion. Los resultados reportados por el autor muestran una mejora marginal pero consistente frente a Q4_K_M de OpenBMB en perplejidad relativa, divergencia KL y acuerdo top-1. El autor advierte que la evaluacion es pequena y no cubre otros idiomas, contextos largos ni uso de herramientas. No se dispone de mas detalles sobre la arquitectura interna ni el proceso de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte multilingue limitado a ingles y chino.
- Uso de herramientas: no se documenta en la model card; el autor advierte que la evaluacion no cubre tool use.
- Razonamiento de varios pasos: no hay informacion disponible.
- Codigo: el corpus de calibracion y evaluacion incluye codigo, pero no se presentan benchmarks especificos de programacion.
- Ejecucion en dispositivos de movilidad (Android) y en aplicaciones basadas en llama.cpp.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles o no declaradas.

## Casos de uso

- Asistente de texto local en Android: mediante la aplicacion Nobody Asked, el modelo puede ejecutarse completamente en el dispositivo, sin conexion, aprovechando su tamano de 1,56 GB en Q4_K_M y su soporte para llama.cpp.
- Chat y generacion de texto en hardware con poca memoria: al estar cuantizado a 4 bits, cabe en telefonos y mini-PCs con 2 GB de RAM o VRAM disponible, lo que permite prototipado offline.
- Generacion de codigo en entornos de escritorio con recursos reducidos: aunque no hay benchmarks especificos, el corpus de calibracion incluye codigo y el modelo base esta orientado a tareas de texto general.
- Procesamiento por lotes en CPU sin GPU: llama.cpp con este GGUF permite ejecutar inferencia en CPU con hilos, util para batch de documentos cortos en ingles o chino.
- Aplicaciones educativas o de demostracion de inferencia local: el archivo unico y la licencia Apache 2.0 facilitan su distribucion y reutilizacion en proyectos personales o academicos.
- Integracion en pipelines de texto con requisitos de privacidad: al no requerir servidor externo, los datos no salen del dispositivo, lo que resulta adecuado para prototipos sensibles que solo necesitan generacion de texto basica.

## Benchmarks y rendimiento

| Modelo | Tamano | Perplejidad relativa | Divergencia KL | Acuerdo top-1 |
|---|---|---|---|---|
| OpenBMB Q4_K_M | 1,56 GB | x1,054 | 0,068 | 88,3 % |
| MiniCPM5-2B imatrix Q4_K_M (este repo) | 1,56 GB | x1,041 | 0,058 | 88,5 % |

Evaluacion sobre 32 x 512 tokens de prosa, codigo y documentacion (ingles). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2 GB para el archivo Q4_K_M (1,56 GB de pesos) mas la memoria de contexto y overhead del runtime.
- GPU recomendadas: no se especifican en la model card; al ser una cuantizacion para movilidad, el objetivo son telefonos Android y hardware de baja capacidad.
- Cabe en GPU consumer: si, en tarjetas con 2-4 GB de VRAM o en ejecucion sobre CPU; no hay validacion publicada para modelos concretos como RTX 4090 o A100.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Neurint/MiniCPM5-2B-GGUF:Q4_K_M`) y aplicaciones basadas en llama.cpp, como la app Android Nobody Asked.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurint/MiniCPM5-2B-GGUF (este repo) | 2.516.756.480 | No disponible | Perplejidad relativa x1,041; KL 0,058 | Apache 2.0 | GGUF en Hugging Face |
| openbmb/MiniCPM5-2B Q4_K_M | 2.516.756.480 | No disponible | Perplejidad relativa x1,054; KL 0,068 | Apache 2.0 | GGUF en Hugging Face |
| openbmb/MiniCPM5-2B Q8_0 | 2.516.756.480 | No disponible | Referencia (sin cuantizar a 4 bits) | Apache 2.0 | GGUF en Hugging Face |

No se dispone de informacion sobre otros modelos comparables de 2B en la busqueda realizada; las unicas comparativas disponibles son frente a las cuantizaciones del propio modelo base.

## Limitaciones y advertencias

- La evaluacion del autor es pequena (32 x 512 tokens) y solo cubre prosa, codigo y documentacion en ingles; no se han validado otros idiomas, contextos largos ni uso de herramientas.
- El modelo base solo declara ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y es probable que sea limitado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; al ser un modelo de 2B cuantizado a 4 bits, la precision factual no garantizada.
- No hay datos sobre longitud de contexto soportada en este repositorio; debe consultarse la model card del modelo base.
- La cuantizacion no ha sido realizada por el autor original (OpenBMB); el repositorio es un proyecto independiente y no cuenta con su respaldo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de la licencia; debe citarse al modelo base segun la pagina de OpenBMB.
- Caveat de produccion: al no haber benchmarks estandar ni mediciones de latencia, no se recomienda su uso en aplicaciones criticas sin evaluacion propia adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurint/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Citacion del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B#citation
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicacion Android Nobody Asked: https://github.com/NeurintAI/Nobody-Asked
