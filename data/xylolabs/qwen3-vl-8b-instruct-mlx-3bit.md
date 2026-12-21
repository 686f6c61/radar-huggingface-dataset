# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba), convertida al formato MLX para su ejecucion en hardware Apple Silicon. Xylolabs publica esta version con un peso total de 4,32 GB en el repositorio, lo que permite desplegar un modelo vision-lenguaje de 8 mil millones de parametros en equipos con memoria unificada limitada (Mac con 16 GB o menos).

El modelo base Qwen3-VL-8B-Instruct es un transformer denso que acepta imagen y texto como entrada y genera texto, con una ventana de contexto nativa de 256K tokens expandible a 1M. La cuantizacion a 3 bits reduce el peso a menos de 4,5 bits por parametro, a costa de una degradacion medible frente a la referencia BF16: KL de 0,0859 en WikiText-2 y una tasa de acierto top-1 del 88,31 % en la evaluacion de chat.

Es relevante porque ofrece una alternativa de despliegue local en Mac para tareas de vision-lenguaje, OCR multilingue y comprension de video, con licencia Apache 2.0 y sin dependencia de GPU dedicada. El autor la orienta explicitamente a entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) denso, con Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 8B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativa, expandible a 1M |
| Tipos de cuantizacion | 3 bits (MLX), menos de 4,5 bits por peso |
| Idiomas soportados | No disponible (OCR en 32 idiomas segun la model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,3 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd01ed8) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal denso de la familia Qwen3-VL. La model card del base destaca tres innovaciones arquitectonicas: Interleaved-MRoPE, que asigna frecuencias completas sobre tiempo, ancho y altura para mejorar el razonamiento en video de largo horizonte; DeepStack, que fusiona caracteristicas de multiples niveles del ViT para afinar la alineacion imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision de segundo en video.

La model card del base menciona mejoras en percepcion visual, OCR en 32 idiomas (frente a 19 de la generacion anterior), comprension de video de horas de duracion y capacidades de agente visual sobre GUIs de PC y movil. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion de Xylolabs se realizo sobre el checkpoint BF16 del base y se evalua frente a esa referencia con metricas de divergencia KL y acuerdo top-1 en WikiText-2, chat y un conjunto held-out.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto como entrada).
- Comprension visual: percepcion espacial 2D y 3D, posiciones de objetos, puntos de vista y oclusiones.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque e inclinacion, con soporte de caracteres raros y jerga.
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Agente visual: reconoce elementos de GUI de PC y movil, entiende funciones e invoca herramientas.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Soporte de contexto largo (256K nativo, hasta 1M).
- Capacidades multilingues en texto segun el modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- No se confirma en la informacion disponible el soporte de tool calling, function calling ni modo thinking para esta version cuantizada.

## Casos de uso

- OCR de documentos en Mac: el modelo procesa imagenes de documentos con estructura compleja y extrae texto en 32 idiomas, aprovechando la robustez ante baja luz e inclinacion. Adecuado para digitalizacion local sin subir datos a la nube.
- Analisis de video de larga duracion: con contexto de 256K tokens y alineacion texto-marca temporal, permite localizar eventos con precision de segundo en grabaciones de horas, util en revision de material audiovisual o auditoria.
- Agente de automatizacion de GUI: el modelo reconoce elementos de interfaces de PC y movil e invoca herramientas, lo que permite construir agentes que operan aplicaciones en entornos controlados.
- Generacion de codigo frontend desde mockups: convierte imagenes o capturas en Draw.io, HTML, CSS o JavaScript, util para prototipado rapido en equipos de diseno y desarrollo.
- Razonamiento STEM asistido: analisis causal y respuestas matematicas basadas en evidencia sobre diagramas o figuras, aplicable en educacion y documentacion tecnica.
- Despliegue local en equipos con memoria limitada: con 4,32 GB de pesos y formato MLX, cabe en Mac con 16 GB de memoria unificada para prototipos, demos y entornos de desarrollo sin GPU dedicada.
- Clasificacion y descripcion de imagenes en pipelines de datos: etiquetado de productos, flora, fauna o landmarks gracias a la mejora de reconocimiento visual del base.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 4,32 GB | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |
| MLX 4-bit | 4,72 GB | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | no disponible |
| MLX 6-bit | 7,09 GB | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| MLX 8-bit | 8,70 GB | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion concreta. La model card del base incluye graficas de rendimiento multimodal y de texto puro, pero sin cifras textuales en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 4,32 GB de pesos en 3 bits; con overhead de ejecucion y cache KV para contexto largo, se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos extensos.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA/AMD.
- Cabe en consumer: si, en Mac con chip M1/M2/M3/M4 y 16 GB de memoria unificada o superior.
- Opciones de despliegue: `mlx_lm.generate` (libreria mlx-lm), y el flujo de Model Zoo de Xylolabs. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-MLX-3bit | 8B | 256K (hasta 1M) | MLX safetensors | Apache 2.0 | Top-1 88,31 % vs BF16 |
| Qwen3-VL-8B-Instruct-MLX-4bit | 8B | 256K (hasta 1M) | MLX safetensors | Apache 2.0 | Top-1 93,12 % vs BF16 |
| Qwen3-VL-8B-Instruct-MLX-6bit | 8B | 256K (hasta 1M) | MLX safetensors | Apache 2.0 | Top-1 97,72 % vs BF16 |
| Qwen3-VL-8B-Instruct (BF16) | 8B | 256K (hasta 1M) | safetensors | Apache 2.0 | Referencia (1,0) |

La comparativa natural es con las otras cuantizaciones del mismo modelo publicadas por Xylolabs: la 3-bit sacrifica aproximadamente 5 puntos de top-1 frente a la 4-bit a cambio de solo 0,4 GB menos de peso, por lo que su ventaja es marginal salvo en entornos muy ajustados de memoria. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad frente a BF16: KL de 0,0859 en WikiText-2 y top-1 del 88,31 %, con 6/7 en answer check. El propio autor la recomienda solo para uso con memoria limitada.
- La ganancia de tamano frente a la version 4-bit es de solo 0,4 GB (4,32 frente a 4,72 GB), con una perdida de calidad considerable; conviene evaluar si la 4-bit es preferible en la mayoria de casos.
- Riesgo de alucinacion inherente a modelos de lenguaje y vision-lenguaje, potencialmente amplificado por la cuantizacion agresiva.
- La informacion sobre idiomas soportados en texto no esta disponible; el OCR cubre 32 idiomas segun el base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Dependencia de MLX y Apple Silicon: no es portable a GPU NVIDIA sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del mismo.
- No se confirma soporte de tool calling ni modo thinking en esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
