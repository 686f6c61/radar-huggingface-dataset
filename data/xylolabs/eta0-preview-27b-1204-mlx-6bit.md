# Xylolabs/ETA0-preview-27B-1204-MLX-6bit

## Resumen

ETA0-preview-27B-1204-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continua el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. Esta variante concreta aplica cuantizacion OBS/GPTQ sobre los pesos de lenguaje, manteniendo los 333 tensores de vision `qwen3_5_vision` en BF16 sin perdida.

El modelo resuelve tareas de image-text-to-text conversacional con soporte de tool calling, pensado para ejecucion en Apple Silicon (y, segun la model card, tambien en builds CUDA de MLX). Su relevancia actual radica en que ofrece un checkpoint de 27B con ventana de contexto declarada de 262.144 tokens en un paquete de 23,4 GB, con una fidelidad medida frente al BF16 de referencia de KL 0,001779 en WikiText-2 y 97,98% de top-1.

La ficha describe la variante cuantizada de Xylolabs; los datos de arquitectura y entrenamiento provienen del modelo base OpenMOSS-Team/ETA0-preview-27B-1204.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (configuracion de Qwen3.5), vision `qwen3_5_vision` |
| Parametros totales | 27B (segun nomenclatura del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ, libreria MLX); vision en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), cuantizado a 6 bits |
| Tamano del repo | 23,4 GB |
| Libreria | mlx (mlx-lm 0.32.2) |
| Pipeline | image-text-to-text |
| Modelo base | OpenMOSS-Team/ETA0-preview-27B-1204 |

## Arquitectura y entrenamiento

El modelo base emplea la clase `Qwen3_5ForConditionalGeneration`, con un componente de vision `qwen3_5_vision` de 27 capas (333 tensores) y un backbone de lenguaje derivado de Qwen3.8-27B a traves de ETA0-preview-27B. La configuracion registrada corresponde a Transformers 5.12.1 y declara un limite de contexto de 262.144 tokens.

El checkpoint 1204 es un entrenamiento de continuacion desde el step6000 de ETA0-preview-27B: 1.575 pasos adicionales con datos de tool calling en formato XML, dando como resultado el checkpoint `hf-step-0001575`. No se detallan la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF/DPO. La variante MLX-6bit aplica cuantizacion OBS/GPTQ a los pesos de lenguaje y preserva los tensores de vision en BF16; no se documenta ninguna innovacion adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento previo a la respuesta: el modelo "piensa antes de responder" (la model card advierte que sin `--max-tokens` mlx-lm corta a los 100 tokens).
- Tool calling / function calling, con entrenamiento especifico en formato XML.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Contexto largo declarado de hasta 262.144 tokens.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo vision con vision encoder en BF16 para evitar degradacion por cuantizacion.

## Casos de uso

- Agentes de codigo con tool calling XML: integrar el modelo en mlx-lm para que un agente invoque herramientas mediante llamadas en XML; la model card reporta "XML tool-call OK" para esta cuantizacion 6-bit.
- Asistentes conversacionales con imagenes: atender consultas sobre capturas, diagramas o documentos escaneados gracias al pipeline image-text-to-text y a los tensores de vision en BF16.
- Razonamiento aritmetico y problemas de varios pasos: el modelo piensa antes de responder, adecuado para tareas como calculo de duraciones o problemas encadenados; requiere ampliar `--max-tokens` por encima de 100.
- Procesamiento de documentos largos: resumen y preguntas sobre textos de hasta 262.144 tokens (siempre que memoria y runtime lo permitan).
- Ejecucion local en Apple Silicon: el formato MLX y el tamano de 23,4 GB permiten desplegar un modelo de 27B en equipos Mac con memoria unificada suficiente mediante mlx-lm 0.32.2.
- Prototipado de pipelines multimodales antes de pasar a BF16: la cuantizacion 6-bit conserva 97,98% de top-1 en WikiText-2 y 96,24% en Chat frente al BF16, reduciendo el peso respecto a los 29,7 GB de la version 8-bit.
- Evaluacion comparativa de cuantizaciones: usar la tabla de precision de Xylolabs (3, 4, 6 y 8 bits) para elegir el equilibrio memoria/fidelidad segun el hardware disponible.

## Benchmarks y rendimiento

Datos de la model card, medidos frente a la referencia BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 6-bit (este modelo) | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | XML tool-call OK |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | por debajo de 4,5 bits/peso; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | - |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | - |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso de 6 bits ocupa 23,419 GB; en MLX se requiere memoria unificada o VRAM por encima de ese tamano mas overhead de KV cache (mayor si se usa un contexto largo de hasta 262.144 tokens).
- GPU recomendadas: NVIDIA H200 (la model card indica que el comando de ejemplo con el archivo 3-bit se ejecuto en un H200 con MLX CUDA 0.33.0); para esta variante 6-bit no se reporta ejecucion concreta.
- Consumidor: no cabe en GPUs de 24 GB; si cabe en configuraciones con memoria unificada de 32 GB o mas en Apple Silicon (no confirmado en la informacion disponible).
- Opciones de despliegue: mlx-lm 0.32.2 (principal y documentada), build CUDA de MLX (reportado para la variante 3-bit). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (WikiText-2 top-1) | Licencia | Disponibilidad MLX |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-6bit | 27B | 262.144 | 97,98% | Apache-2.0 | Si |
| ETA0-preview-27B-1204-MLX-3bit | 27B | 262.144 | 89,34% | Apache-2.0 | Si |
| ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | 94,54% | Apache-2.0 | Si |
| ETA0-preview-27B-1204-MLX-8bit | 27B | 262.144 | 98,47% | Apache-2.0 | Si |
| OpenMOSS-Team/ETA0-preview-27B-1204 (BF16) | 27B | 262.144 | referencia | Apache-2.0 | No (safetensors HF) |

No se dispone de datos sobre otros modelos comparables fuera de la familia ETA0/Qwen.

## Limitaciones y advertencias

- Es un checkpoint de continuacion: la model card advierte que las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin una evaluacion propia.
- Idioma: no se han declarado idiomas soportados; no hay datos sobre calidad en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgos ni tasas de alucinacion.
- Contexto: el limite de 262.144 tokens es una definicion de configuracion, no una evaluacion de comportamiento en todas las longitudes; la capacidad real depende del runtime y la memoria.
- Cuantizacion: 6 bits introduce degradacion frente al BF16 (Chat KL 0,057 y top-1 96,24%); para mayor fidelidad hay que usar 8-bit (29,7 GB).
- Licencia Apache-2.0, sin restricciones especificas de uso comercial documentadas.
- No se indican requisitos minimos de runtime ni benchmarks de serving; la ejecucion depende de mlx-lm 0.32.2 y de builds de MLX, no de stacks convencionales.
- El recuento de parametros (27B) proviene del nombre y no esta verificado segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Modelo base (BF16): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo predecesor: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit, https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit, https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Benchmarks detallados: ./BENCHMARKS.md (dentro del repositorio HF)
