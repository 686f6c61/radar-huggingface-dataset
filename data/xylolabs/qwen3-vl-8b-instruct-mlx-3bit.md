# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit es una distribucion cuantizada a 3 bits en formato MLX del modelo Qwen3-VL-8B-Instruct, desarrollado por Qwen (Alibaba). El modelo original es un modelo vision-lenguaje de la serie Qwen3-VL orientado a tareas image-text-to-text, y esta version concreta ha sido convertida y cuantizada por Xylolabs para su ejecucion en Apple Silicon mediante ml-explore/mlx-lm.

La relevancia practica de esta ficha radica en que reduce un modelo multimodal de 8B parametros a un repositorio de 4.3 GB con pesos safetensors en formato MLX de 3 bits, permitiendo inferencia local en equipos Apple con memoria unificada limitada. Segun la model card, la cuantizacion mantiene una concordancia top-1 frente a la referencia BF16 del 88,31% en WikiText-2, 88,67% en Chat y 88,39% en held-out, con una divergencia KL media en torno a 0,065-0,086.

El modelo base incorpora arquitectura con Interleaved-MRoPE, DeepStack para fusionar caracteristicas multi-nivel del ViT y alineacion texto-timestamp para video. El contexto nativo declarado en la model card es de 256K tokens, ampliable a 1M. La licencia es Apache 2.0, lo que facilita uso comercial, aunque conviene verificar las condiciones de la distribucion derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje) con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp; empaquetado en formato MLX |
| Parametros totales | No disponible (la model card indica 8B en el nombre del checkpoint; no se publica desglose verificado en la informacion proporcionada) |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 256K nativos, ampliable a 1M segun la model card del modelo base |
| Tipos de cuantizacion | 3 bits por peso en formato MLX (el autor publica tambien variantes de 4, 6 y 8 bits) |
| Idiomas soportados | Texto: no disponible en la informacion proporcionada; OCR: 32 idiomas segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 4.3 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd01ed8) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Esta version es una reconciliacion cuantizada del modelo original Qwen3-VL-8B-Instruct. La arquitectura del modelo base combina un backbone de lenguaje con un codificador visual ViT y un mecanismo de fusion multimodal. La model card destaca tres cambios tecnicos respecto a generaciones anteriores: Interleaved-MRoPE, que distribuye la asignacion frecuencial sobre tiempo, ancho y altura para mejorar el razonamiento en videos largos; DeepStack, que fusiona caracteristicas de varios niveles del ViT para afinar el detalle y la alineacion imagen-texto; y alineacion texto-timestamp, que sustituye a T-RoPE para localizar eventos con precision temporal.

La cuantizacion a 3 bits realizada por Xylolabs parte de los pesos originales en BF16 y se evalua frente a dicha referencia mediante divergencia KL en WikiText-2, en un conjunto de conversacion y en un conjunto held-out, junto con un "answer check" cualitativo (6/7 en la variante de 3 bits). La informacion proporcionada no incluye detalles sobre el volumen de tokens de entrenamiento del modelo base, composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card del modelo base recomienda instalar Transformers desde el repositorio principal (`pip install git+https://github.com/huggingface/transformers`) porque la version 4.57.0 no estaba publicada en el momento de la redaccion.

## Capacidades

- Generacion de texto y conversacion multi-turno con pipeline image-text-to-text.
- Percepcion visual e imagen-a-texto: descripcion, OCR y extraccion de informacion de imagenes.
- OCR mejorado en 32 idiomas segun la model card del modelo base, con soporte para baja iluminacion, desenfoque, inclinacion, caracteres raros y jerga.
- Agente visual: reconocimiento de elementos de interface en PC y moviles, comprension de funciones e invocacion de herramientas (segun la model card del modelo base).
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos (segun la model card del modelo base).
- Percepcion espacial 2D y 3D, grounding de objetos y razonamiento espacial.
- Comprension de video con contexto largo (256K nativo, hasta 1M declarado) e indexacion temporal a nivel de segundo.
- Razonamiento multimodal en ciencias basicas y matematicas con analisis causal.
- No se detalla en la informacion proporcionada si esta cuantizacion conserva tool calling o function calling en la misma medida que el modelo base.
- No se detalla soporte de audio.

## Casos de uso

- Procesado local de documentos escaneados con OCR en Apple Silicon: el modelo puede recibir imagenes de paginas y devolver texto estructurado, aprovechando el OCR en 32 idiomas y su robustez ante desenfoque e inclinacion; el tamano de 4.3 GB hace viable ejecutarlo en portatiles con memoria unificada de 8-16 GB.
- Analisis de capturas de interfaz para generar codigo: dadas capturas de una UI, el modelo puede producir HTML, CSS y JavaScript o archivos Draw.io, segun las capacidades declaradas del modelo base para codigo visual.
- Automatizacion de agentes GUI: la model card del modelo base documenta la capacidad de reconocer elementos y comprender funciones en interfaces de PC y moviles, lo que permite prototipar agentes que ejecutan tareas sobre interfaces, siempre que el entorno de ejecucion disponga de las herramientas necesarias.
- Asistentes de accesibilidad y descripcion de imagen en escritorio: el modelo puede describir imagenes o localizar objetos en coordenadas, util en aplicaciones de escritorio Mac que requieran esta funcionalidad sin enviar datos a la nube.
- Analisis de video corto y medio local: con contexto de 256K y alineacion texto-timestamp, es posible indexar eventos y responder preguntas sobre fragmentos concretos de un video, aunque el coste computacional en equipos consumer debe validarse.
- Clasificacion y extraccion en pipelines de ingesta documental: integrado en un flujo automatizado, el modelo puede extraer campos de facturas, recibos o etiquetas y devolver JSON, aprovechando el pipeline image-text-to-text.
- Evaluacion comparativa de cuantizaciones en desarrollo: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1 frente a BF16, lo que permite elegir la cuantizacion adecuada segun el presupuesto de memoria.

## Benchmarks y rendimiento

Segun la model card del autor, las metricas de fidelidad de la cuantizacion frente a la referencia BF16 son las siguientes (WikiText-2 KL, top-1, Chat KL, top-1, Held-out KL, top-1, answer check):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 4.32 GB | 0.085923 | 88.31% | 0.075547 | 88.67% | 0.065867 | 88.39% | 6/7 |
| Xylolabs MLX 4-bit | 4.72 GB | 0.024397 | 93.12% | 0.023631 | 93.02% | 0.019273 | 93.75% | no disponible |
| Xylolabs MLX 6-bit | 7.09 GB | 0.002354 | 97.72% | 0.002118 | 97.98% | 0.001506 | 98.06% | 7/7 |
| Xylolabs MLX 8-bit | 8.70 GB | 0.001815 | 98.00% | 0.001494 | 98.39% | 0.001720 | 98.16% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, DocVQA, etc.) en la informacion proporcionada para esta cuantizacion. La model card del modelo base incluye figuras de rendimiento multimodal y de texto puro, pero sin valores numericos tabulados en la informacion disponible. El autor advierte que la variante de 3 bits esta por debajo de 4.5 bits por peso y que esta pensada para uso con memoria limitada.

## Requisitos de hardware

- El formato MLX esta disenado para Apple Silicon (M1/M2/M3/M4 y derivados Pro, Max y Ultra).
- El repositorio ocupa 4.3 GB. Con la cuantizacion a 3 bits, la inferencia requiere cargar los pesos en memoria unificada; ademas del peso de los propios pesos hay que sumar la cache KV, que crece con la longitud de contexto y con el numero de imagenes procesadas.
- Con contexto corto y una sola imagen, cabe en equipos Apple con 8-16 GB de memoria unificada; con contextos largos (decenas o cientos de miles de tokens) haran falta configuraciones con 32 GB o mas, Max o Ultra.
- No esta prevista su ejecucion en GPU NVIDIA mediante este repositorio; para GPU NVIDIA habria que usar el modelo base o una cuantizacion GGUF/AWQ/GPTQ equivalente.
- Opciones de despliegue: `mlx_lm.generate` segun la model card (`mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit --prompt "Hello"`) y la guia del autor publicada en Model Zoo. No se indican en la informacion proporcionada adaptadores para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput no disponibles; dependen de la generacion de chip (M-series), el ancho de banda de memoria, la longitud de contexto y si se procesan imagenes o video.
- La model card del modelo base recomienda instalar Transformers desde el repositorio principal para cargar el modelo sin cuantizar; el uso de esta variante MLX requiere, en cambio, la libreria `mlx` y `mlx-lm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit (esta ficha) | 8B (nombre del checkpoint; no verificado) | 256K, ampliable a 1M | 3-bit MLX | 4.32 GB | Apache 2.0 | Hugging Face, ejecucion via MLX |
| Xylolabs MLX 4-bit del mismo modelo base | idem | idem | 4-bit MLX | 4.72 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8-bit del mismo modelo base | idem | idem | 8-bit MLX | 8.70 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B | 256K, ampliable a 1M | BF16 | no disponible en la informacion | Apache 2.0 | Hugging Face, Transformers |

Frente a la variante de 8 bits, la de 3 bits reduce el tamano de 8,70 GB a 4,32 GB pero la concordancia top-1 baja de aproximadamente 98% a 88% y la KL aumenta dos ordenes de magnitud. Frente a la de 4 bits, la de 3 bits ahorra solo 0,40 GB a cambio de perder unos 5 puntos de top-1 y triplicar la KL, por lo que su interes se concentra en entornos con un margen de memoria muy ajustado. No se dispone en la informacion proporcionada de comparativas contra modelos de otros fabricantes (por ejemplo, Llama-3.2-Vision, Pixtral o InternVL) para este checkpoint concreto.

## Limitaciones y advertencias

- Cuantizacion agresiva: 3 bits por peso por debajo de 4,5 bits, lo que degrada la fidelidad frente a BF16 de forma significativa; el propio autor la recomienda unicamente para uso con memoria limitada.
- El "answer check" de la variante es 6/7, inferior al 7/7 de la variante de 6 bits.
- Sesgos: no se documenta en la informacion proporcionada ningun analisis de sesgos del modelo base ni de esta cuantizacion.
- Riesgo de alucinacion en vision-lenguaje: inherente a los modelos multimodales; la cuantizacion a 3 bits puede agravarlo, especialmente en OCR de caracteres raros o documentos con baja calidad.
- Limitaciones de idioma: la model card del modelo base no detalla la lista completa de idiomas de texto; el OCR cubre 32 idiomas, pero no se enumeran en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar el archivo LICENSE del repositorio y los avisos de la model card (la seccion original de Qwen3-VL se reproduce "verbatim").
- Dependencia de Apple Silicon: el formato MLX no es portable a GPU NVIDIA ni a CPU generica sin conversion.
- Version de Transformers: la model card del modelo base indica que la version 4.57.0 aun no estaba publicada en el momento de la redaccion, por lo que el modelo base exige instalar Transformers desde el repositorio principal.
- La etiqueta `region:us` y el recuento de parametros no estan verificados; el tamano del repo (4.3 GB) es el unico dato de peso confirmado.
- No se documenta el comportamiento con tool calling o function calling en esta cuantizacion; verificar antes de integrarlo en agentes que dependan de esa funcionalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Diagrama de arquitectura Qwen3-VL: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Figura de rendimiento multimodal: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_vl_instruct.jpg
- Figura de rendimiento de texto puro: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_text_instruct.jpg
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Referencia arXiv 2505.09388: https://arxiv.org/abs/2505.09388
- Referencia arXiv 2502.13923: https://arxiv.org/abs/2502.13923
- Referencia arXiv 2409.12191: https://arxiv.org/abs/2409.12191
- Referencia arXiv 2308.12966: https://arxiv.org/abs/2308.12966
