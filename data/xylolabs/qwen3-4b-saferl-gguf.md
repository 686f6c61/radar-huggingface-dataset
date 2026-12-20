# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs para su uso con llama.cpp. Se trata de una familia de cuantizaciones calibradas con imatrix que cubre desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), pensadas para ejecutar un transformer denso de 4.022.468.096 parametros en hardware de consumo.

El modelo base es Qwen3-4B-SafeRL, una variante afinada con tecnicas de seguridad por refuerzo sobre la arquitectura Qwen3 de 4B. Al estar distribuido en GGUF, el modelo puede desplegarse en GPUs de 8 GB o superiores, Apple Silicon y CPUs, con soporte de hasta 32K de contexto segun la model card.

Su relevancia practica reside en la combinacion de un modelo de 4B con cuantizaciones de baja huella (Q4_K_M ocupa 2,50 GB con un 91,75 % de coincidencia top-1 respecto al BF16 de referencia) y una licencia Apache 2.0, lo que facilita su integracion en entornos de desarrollo y produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado a GGUF |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la model card |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-SafeRL es un transformer denso de 4.022.468.096 parametros perteneciente a la familia Qwen3. La variante SafeRL indica un afinado posterior orientado a seguridad mediante refuerzo, aunque la model card de esta publicacion no detalla la composicion del dataset, el numero de tokens de entrenamiento ni el pipeline exacto de RLHF o DPO aplicado.

La aportacion de esta publicacion de Xylolabs es exclusivamente la cuantizacion: se han generado 18 variantes GGUF calibradas con imatrix (matrices de importancia) a partir del checkpoint `1b95ccb8` del modelo base, con el objetivo de minimizar la divergencia KL respecto al GGUF de referencia en BF16. La model card reporta metricas de fidelidad (KL media y coincidencia top-1) sobre WikiText-2 y prosa reservada para cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional en un modelo de 4B parametros.
- Razonamiento y resolucion de tareas de seguir instrucciones, heredados de Qwen3.
- Capacidades multilingues del modelo base (no detalladas en la model card).
- Ejecucion local con llama.cpp mediante cuantizaciones de 1,06 GB a 4,28 GB.
- Compatibilidad con endpoints y despliegue en infraestructura propia.
- Soporte de contexto largo (hasta 32K segun la model card).
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales locales: con Q4_K_M (2,50 GB) el modelo cabe en cualquier GPU de 8 GB y ofrece un 91,75 % de coincidencia top-1 con el BF16, suficiente para chatbots de proposito general en estaciones de trabajo sin conexion.
- Generacion de texto en portatiles Apple Silicon: la model card indica compatibilidad con Macs de silicio de Apple hasta 32K de contexto usando Q8_0 (4,3 GB), lo que permite prototipado y pruebas en local sin GPU dedicada.
- Despliegue en entornos con memoria muy limitada: las variantes IQ1_S (1,06 GB) e IQ1_M (1,13 GB) permiten ejecutar el modelo en dispositivos con 2-4 GB de RAM, a costa de una fidelidad baja (24,10 % y 40,74 % de coincidencia top-1 respectivamente).
- Evaluacion de seguridad en aplicaciones: al derivar de Qwen3-4B-SafeRL, el modelo es adecuado para pruebas de filtrado de contenido y generacion controlada en pipelines de moderacion.
- Integracion en pipelines de llama.cpp: el formato GGUF y la disponibilidad de 18 niveles de cuantizacion permiten ajustar el compromiso entre calidad y latencia segun el hardware objetivo.
- Prototipado rapido con `llama-cli -hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M`, util para validar prompts y flujos antes de escalar a un modelo mayor.
- Fine-tuning o destilacion sobre un modelo de 4B con licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente metricas de fidelidad de cuantizacion frente al GGUF BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,765380 | 24,10 % | 4,410475 | 14,97 % |
| IQ1_M | 1,13 GB | 2,353876 | 40,74 % | 2,593967 | 32,42 % |
| IQ2_XXS | 1,25 GB | 1,368741 | 54,40 % | 1,489227 | 50,60 % |
| IQ2_XS | 1,35 GB | 0,846842 | 64,58 % | 0,907136 | 61,88 % |
| IQ2_S | 1,42 GB | 0,715388 | 67,15 % | 0,776633 | 64,58 % |
| IQ2_M | 1,51 GB | 0,559070 | 70,52 % | 0,576838 | 69,90 % |
| Q2_K | 1,67 GB | 0,435808 | 74,65 % | 0,465768 | 72,79 % |
| IQ3_XXS | 1,67 GB | 0,316589 | 78,16 % | 0,310687 | 77,64 % |
| IQ3_S | 1,90 GB | 0,167408 | 84,22 % | 0,161384 | 83,98 % |
| IQ3_M | 1,96 GB | 0,161624 | 84,22 % | 0,157055 | 84,12 % |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81 % | 0,157652 | 84,25 % |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56 % | 0,056032 | 90,75 % |
| IQ4_NL | 2,38 GB | 0,056921 | 90,70 % | 0,054298 | 91,12 % |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17 % | 0,053659 | 90,61 % |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75 % | 0,046023 | 90,77 % |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67 % | 0,017414 | 94,78 % |
| Q6_K | 3,31 GB | 0,005922 | 96,77 % | 0,007880 | 96,28 % |
| Q8_0 | 4,28 GB | 0,001609 | 98,18 % | 0,001653 | 98,11 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,1 GB con IQ1_S hasta ~4,3 GB con Q8_0, mas el overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100) segun la model card; en GPUs de 8 GB cabe Q8_0 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores; las variantes Q4_K_M (2,50 GB) y Q5_K_M (2,89 GB) son las opciones mas equilibradas.
- Apple Silicon: compatible segun la model card, con hasta 32K de contexto usando Q8_0 (4,3 GB).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye datos de rendimiento de benchmarks del modelo base ni de alternativas, por lo que la comparativa se limita a caracteristicas objetivas de la publicacion.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | 4.022.468.096 | Hasta 32K | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizacion imatrix del modelo base |
| Qwen/Qwen3-4B-SafeRL | 4.022.468.096 | No disponible | Pesos originales | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de Qwen3-4B | 4.022.468.096 | No disponible | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Qwen3 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; las cuantizaciones de baja precision (IQ1 y IQ2) incrementan la divergencia respecto al BF16 y pueden degradar la coherencia.
- Limitaciones de contexto o idioma: la model card no detalla los idiomas soportados; el contexto maximo reportado es de 32K, pero no se especifica si se mantiene en todas las cuantizaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cuantizaciones IQ1_S e IQ1_M tienen una fidelidad muy baja (24,10 % y 40,74 % de coincidencia top-1), por lo que no se recomiendan para tareas sensibles a la calidad; para produccion se sugiere Q4_K_M o superior.
- El modelo es una cuantizacion de terceros (Xylolabs) sobre el checkpoint `1b95ccb8` de Qwen/Qwen3-4B-SafeRL; la calidad final depende del modelo base y del proceso de calibracion imatrix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
