# Xylolabs/gemma-4-26B-A4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. Se trata de una variante Mixture-of-Experts (MoE) multimodal de la familia Gemma 4, que procesa texto e imagen y genera texto, con soporte de razonamiento configurable y function calling nativo.

La relevancia de esta version concreta reside en el compromiso memoria/calidad: el repositorio ocupa 13,2 GB, frente a los 26,8 GB de la cuantizacion de 8 bits del mismo autor, lo que permite ejecutar un modelo MoE de la familia Gemma 4 en equipos con memoria unificada limitada. El autor documenta la degradacion de calidad frente a BF16 mediante divergencia KL y coincidencia top-1 en tres conjuntos de evaluacion.

La cuantizacion no es uniforme: aplica un mapa de precision por capas (8 bits en atencion y router, 6 bits en embeddings, 4 bits en las capas MLP de los extremos y 3 bits en el cuerpo central y los expertos), con el vision tower y las normalizaciones mantenidos en BF16/FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer; capas de atencion y router en 30 capas, 128 expertos por capa |
| Parametros totales | 26B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 4B (segun el sufijo A4B del nombre del modelo base) |
| Longitud de contexto | Hasta 256K tokens (familia Gemma 4, modelos medianos) |
| Tipos de cuantizacion | 3-bit affine con group_size=64 en el cuerpo MoE; mapa mixto 8/6/4/3 bits; BF16/FP32 en vision tower y normas |
| Idiomas soportados | Mas de 140 idiomas (familia Gemma 4); lista concreta no disponible en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Google DeepMind con 30 capas, atencion con proyecciones cuantizadas a 8 bits y un router con proyeccion a 8 bits, y 128 expertos por capa con mecanismo `switch_glu`. El vision tower se mantiene en BF16/FP32, lo que preserva la ruta de entrada de imagen. La familia Gemma 4 incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con ventana de contexto de 128K en los modelos pequenos y 256K en los medianos.

Esta publicacion concreta es una conversion y cuantizacion del checkpoint `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7d`) realizada por Xylolabs mediante cuantizacion con OBS (Optimal Brain Surgeon) y un mapa de precision por grupos de capas. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; la model card remite al informe tecnico de Gemma 4 para esos detalles.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal de texto e imagen con soporte de relacion de aspecto y resolucion variables.
- Soporte de video en la familia Gemma 4; audio nativo solo en los modelos E2B, E4B y 12B, no en el 26B A4B.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Function calling nativo para agentes autonomos.
- Soporte nativo del rol `system` en el prompt, lo que permite conversaciones mas estructuradas.
- Multilingue en mas de 140 idiomas.
- Capacidad de vision preservada a precision BF16/FP32 pese a la cuantizacion del resto del modelo.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto en un portatil con memoria unificada de 16-32 GB gracias a los 13,2 GB del repositorio, con la ruta de vision intacta en BF16/FP32.
- Atencion al cliente automatizada: la ventana de contexto de hasta 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos, usando el rol `system` nativo para fijar politicas.
- Generacion de codigo en produccion: el function calling nativo y las mejoras en benchmarks de codigo de Gemma 4 permiten integrarlo en pipelines de CI/CD como asistente de revision o generacion de parches.
- Agentes autonomos multi-paso: el razonamiento configurable (etiquetas think) y el soporte de tool calling lo hacen adecuado para tareas que requieren planificacion y ejecucion de herramientas encadenadas.
- Analisis de documentos con imagenes: la entrada image-text-to-text permite extraer informacion de capturas, diagramas o formularios junto con texto, manteniendo el vision tower en precision completa.
- Prototipado e investigacion en Apple Silicon: al estar en formato MLX y ser ejecutable con `mlx_lm.generate`, sirve para experimentar con un MoE de 26B en entornos sin GPU NVIDIA.
- Despliegue con restricciones de memoria: el propio autor indica que esta cuantizacion es para uso con memoria limitada, por debajo de 4,5 bits por peso.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL y coincidencia top-1 frente a BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto retenido:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 13,177 | 2,891399 | 51,30% | 2,380369 | 60,12% | 2,499309 | 56,50% | 7/7 |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |

La version de 3 bits muestra una degradacion sustancial frente a 8 bits: la coincidencia top-1 cae del 76,27% al 51,30% en WikiText-2 y del 82,75% al 60,12% en chat. La prueba de respuesta (answer check) se mantiene en 7/7 en todas las cuantizaciones, lo que sugiere que las tareas de respuesta corta resisten mejor que la fidelidad distribucional. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 13,2 GB de pesos, mas overhead de contexto KV; el autor situa esta cuantizacion en uso con memoria limitada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M-series); las metricas del autor se midieron en NVIDIA H200 con `mlx-lm`, pero el uso previsto es en Mac.
- Cabe en consumer GPU: en Apple Silicon con memoria unificada de 16 GB o superior; no se dispone de datos para GPU NVIDIA consumer con el stack MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-3bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it MLX 3-bit | 26B totales / 4B activos | Hasta 256K | MLX safetensors (13,2 GB) | Apache 2.0 | Hugging Face, 274 descargas |
| Xylolabs gemma-4-26B-A4B-it MLX 4-bit | 26B totales / 4B activos | Hasta 256K | MLX safetensors (14,5 GB) | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-26B-A4B-it MLX 8-bit | 26B totales / 4B activos | Hasta 256K | MLX safetensors (26,8 GB) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / 4B activos | Hasta 256K | safetensors | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, MoE abiertos de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad notable: la coincidencia top-1 frente a BF16 cae por debajo del 60% en WikiText-2 y el 61% en chat, con divergencia KL de 2,89 y 2,38 respectivamente; no es apta para tareas que exijan fidelidad alta al modelo original.
- El autor la etiqueta explicitamente como cuantizacion para uso con memoria limitada, por debajo de 4,5 bits por peso.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva en el cuerpo MoE y los expertos (3 bits).
- El formato MLX limita el despliegue a entornos Apple Silicon y `mlx-lm`; no hay pesos GGUF ni soporte documentado en vLLM o TGI.
- El recuento de parametros del repositorio no esta verificado; los datos de 26B/4B proceden del nombre del modelo base.
- La lista concreta de idiomas soportados no esta disponible en esta ficha, aunque la familia declara mas de 140.
- No hay datos publicados de sesgos, toxicidad ni evaluaciones de seguridad especificas para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la familia Gemma 4 enlazados en la model card por si existen condiciones adicionales de uso responsable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
