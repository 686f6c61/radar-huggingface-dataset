# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. No es un modelo entrenado desde cero, sino una conversion de pesos orientada a la inferencia eficiente en hardware Apple Silicon mediante la libreria MLX. El modelo subyacente, desarrollado por NVIDIA, pertenece a la familia Nemotron 3 en su variante "Nano" de 4B parametros, con arquitectura Nemotron H (hibrida) segun los archivos de codigo incluidos en el repositorio.

El interes de esta publicacion es practico: ofrece pesos cuantizados con metricas de fidelidad respecto al modelo BF16 de referencia, incluyendo divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas. El repositorio ocupa 3,2 GB y se distribuye bajo la NVIDIA Nemotron Open Model License.

Esta ficha describe tanto el modelo base como la cuantizacion, ya que la model card del repositorio remite explicitamente a la model card de NVIDIA para los detalles del modelo original. Muchos de los datos de entrenamiento y capacidades del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida; segun los archivos configuration_nemotron_h.py y modeling_nemotron_h.py) |
| Parametros totales | 4B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 4 bits y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX), 3,23 GB |

## Arquitectura y entrenamiento

La cuantizacion se basa en el modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit dfaf35de). Los archivos de modelado (configuration_nemotron_h.py y modeling_nemotron_h.py) indican que el modelo base emplea la arquitectura Nemotron H, que la nomenclatura habitual de NVIDIA describe como una arquitectura hibrida, aunque la informacion proporcionada no detalla la composicion exacta de sus capas (atencion, estado o mezcla de ambas).

El proceso de cuantizacion aplicado por Xylolabs es OBS/GPTQ sobre MLX, con pesos de 6 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. Tampoco se documentan innovaciones de decodificacion o atencion mas alla de lo que implican los propios archivos de modelado.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y el modelo esta etiquetado como conversational.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 3,23 GB permiten ejecutar el modelo en equipos con memoria unificada moderada usando mlx_lm.generate, sin necesidad de GPU dedicada.
- Prototipado rapido de asistentes conversacionales: al estar etiquetado como conversational y disponer de una comprobacion de respuestas (7/7), es adecuado para validar flujos de chat en local antes de escalar a produccion.
- Desarrollo de aplicaciones offline con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten al desarrollador elegir entre las variantes de 4, 6 y 8 bits segun el equilibrio calidad/memoria que necesite.
- Educacion e investigacion: un modelo de 4B cuantizado facilita experimentos de ajuste fino ligero o de evaluacion de prompts en hardware de consumo.
- Integracion en pipelines de generacion de texto por lotes: la reduccion de tamano frente a BF16 (3,23 GB frente a los pesos completos) disminuye los requisitos de memoria en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta ficha) | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |
| MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 3,23 GB; en MLX la inferencia requiere al menos esa cantidad de memoria unificada, mas overhead de contexto y runtime.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? El tamano es compatible con GPUs de consumo con 8 GB o mas de memoria, aunque el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: mlx_lm (comando mlx_lm.generate documentado); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-6bit (este) | 4B (nominal) | no disponible | MLX safetensors, 3,23 GB | NVIDIA Nemotron Open Model License | Cuantizacion 6 bits de Xylolabs |
| Nemotron-3-Nano-4B-MLX-4bit | 4B (nominal) | no disponible | MLX safetensors, 2,24 GB | NVIDIA Nemotron Open Model License | Menor tamano, mayor perdida de fidelidad (KL 0,0198) |
| Nemotron-3-Nano-4B-MLX-8bit | 4B (nominal) | no disponible | MLX safetensors, 4,22 GB | NVIDIA Nemotron Open Model License | Mayor fidelidad (KL 0,00068), mayor tamano |

No se dispone de datos de modelos de otros autores para una comparativa mas amplia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16: la KL de 0,001836 y el acuerdo top-1 del 97,63% en WikiText-2 implican divergencias en la distribucion de salida.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo base en la informacion disponible.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estandar; conviene revisar sus terminos antes de un uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon con la libreria MLX; no es directamente portable a vLLM, TGI o llama.cpp sin conversion.
- El modelo base es de 4B parametros, por lo que su capacidad de razonamiento y conocimiento es inferior a la de modelos de mayor tamano.
- Los datos de parametros no estan verificados y no deben usarse para inferir VRAM de forma automatica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
