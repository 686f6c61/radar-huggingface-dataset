# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. El modelo base pertenece a la familia Nemotron 3 de NVIDIA, una arquitectura hibrida orientada a generacion de texto y conversacion, y esta pensada para ejecutarse sobre hardware Apple Silicon mediante el framework MLX. El repositorio pesa 2,3 GB y contiene pesos safetensors cuantizados a 4 bits, incluida la capa de salida (lm_head).

El problema que resuelve esta version es el de permitir ejecutar un modelo de aproximadamente 4.000 millones de parametros en equipos con memoria unificada limitada (MacBook y Mac Studio), sin recurrir a GPU dedicadas. Xylolabs aplica una tecnica de cuantizacion propia (Full-Hessian Block-OBS combinada con GPTQ intra-bloque) y reporta metricas de fidelidad frente al modelo BF16 de referencia, con una divergencia KL de 0,0198 en WikiText-2 y un 92,65 % de coincidencia top-1.

La relevancia actual radica en que el ecosistema MLX permite desplegar modelos conversacionales en local con una huella de memoria reducida, y esta ficha documenta el compromiso entre tamano (2,24 GB) y perdida de calidad frente a las variantes de 6 y 8 bits del mismo autor. El modelo base se distribuye bajo la NVIDIA Nemotron Open Model License, con restricciones que se heredan en esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (tag `nemotron_h`; hibrida, segun nomenclatura del modelo base) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors (MLX, cuantizado a 4 bits) |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, identificado en los tags con la arquitectura `nemotron_h`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card de esta cuantizacion remite explicitamente a la model card del modelo base para esa informacion, que no se ha incluido en los datos disponibles.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque sobre los pesos BF16, incluyendo un refit de la capa `lm_head`. Las metricas se miden contra la referencia BF16 completa en GPU, con un control de auto-KL de 0,000000. El resultado es un fichero de 2,24 GB que conserva un 92,65 % de coincidencia top-1 en WikiText-2 y un 93,30 % en el conjunto de chat, con una verificacion de respuesta de 7 sobre 7.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y codigo: capacidades heredadas del modelo base Nemotron 3 Nano, si bien no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX, con pesos cuantizados a 4 bits.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno ejecutandose integramente en memoria unificada de un equipo Apple Silicon, sin conexion a servicios externos, gracias a su huella de 2,24 GB.
- Prototipado rapido de aplicaciones de texto en portatiles: un desarrollador puede cargar el modelo con MLX en un MacBook para iterar sobre prompts y flujos conversacionales antes de desplegar en infraestructura mayor.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que resulta adecuado para borradores y resumenes de documentos sensibles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a las variantes de 6 y 8 bits, lo que permite elegir el compromiso tamano/calidad segun la memoria disponible.
- Educacion e investigacion: sirve como caso de estudio de cuantizacion GPTQ/Block-OBS aplicada a un modelo de ~4B en el ecosistema MLX.
- Integracion en herramientas de escritorio para macOS: al usar MLX, puede embeberse en aplicaciones nativas que aprovechen la GPU unificada del chip Apple.
- Pruebas de regresion de calidad de cuantizacion: el fichero BENCHMARKS.md y los CSV adjuntos permiten reproducir las metricas de fidelidad en pipelines de evaluacion.

## Benchmarks y rendimiento

Metricas de fidelidad reportadas por el autor frente a la referencia BF16 completa en GPU (auto-KL de control 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,3 GB para los pesos en 4 bits; se recomienda reservar margen adicional para el contexto y el estado de la KV cache.
- Hardware recomendado: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; el framework MLX esta disenado para GPU Apple.
- Cabe en consumer GPU: si, en el sentido de que cabe en la memoria unificada de un Mac moderno; no esta pensado para GPU NVIDIA/AMD convencionales, ya que el formato es MLX.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | 3.973.556.832 | no disponible | 2,24 GB | nvidia-nemotron-open-model-license | Hugging Face (MLX) |
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | no disponible | no disponible | 3,23 GB | nvidia-nemotron-open-model-license | Hugging Face (MLX) |
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | no disponible | no disponible | 4,22 GB | nvidia-nemotron-open-model-license | Hugging Face (MLX) |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de fidelidad medible: KL de 0,0198 en WikiText-2 y 7,35 puntos porcentuales de caida en top-1 respecto al BF16, mayor que en las variantes de 6 y 8 bits.
- El modelo esta empaquetado en formato MLX, por lo que no es directamente utilizable en GPUs NVIDIA ni en runtimes como vLLM o llama.cpp sin conversion adicional.
- La licencia nvidia-nemotron-open-model-license impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos para esta cuantizacion concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Las metricas de fidelidad son autoinformadas por el autor y se miden contra el BF16 de referencia, no contra evaluaciones estandar de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
