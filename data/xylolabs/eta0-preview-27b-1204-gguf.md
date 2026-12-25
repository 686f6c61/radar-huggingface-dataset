# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B sometido a un entrenamiento adicional de 1.575 pasos sobre datos de tool calling en XML respecto al checkpoint step6000 de ETA0-preview-27B. Con 26.895.998.464 parametros (unos 27B), arquitectura Qwen3_5ForConditionalGeneration y una ventana de contexto de 262.144 tokens, esta orientado a generacion de texto e imagen-texto con soporte de llamadas a herramientas.

La relevancia de esta publicacion es practica: el repositorio ofrece 11 variantes de cuantizacion GGUF con imatrix, desde IQ1_S (6,23 GB) hasta Q8_0 (28,60 GB), ademas de tres proyectores de vision (BF16, F16 y Q8_0) que permiten ejecutar el modelo multimodal en llama.cpp en hardware de consumo. La model card incluye mediciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 para cada cuantizacion, lo que permite elegir el compromiso tamano/precision con datos concretos.

El pipeline declarado es image-text-to-text y la licencia es Apache 2.0, heredada del modelo base. No se han publicado datos de idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado en el modelo base) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de vision BF16, F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision); el modelo base usa 18 shards en Safetensors BF16 |
| Modelo base | OpenMOSS-Team/ETA0-preview-27B-1204 (commit a97e9522d0a1) |
| Libreria | gguf (llama.cpp b13681 o posterior) |
| Tamano del repositorio | 166,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, pasa por ETA0-preview-27B (checkpoint step6000) y se somete a 1.575 pasos adicionales de entrenamiento con datos de tool calling en XML, dando lugar al checkpoint hf-step-0001575 que constituye ETA0-preview-27B-1204. La configuracion declara Qwen3_5ForConditionalGeneration con Transformers 5.12.1, un limite de contexto de 262.144 tokens y un export BF16 completo en 18 shards Safetensors junto con tokenizer, processor y chat template.

Sobre esa base, Xylolabs aplica conversion y cuantizacion GGUF con una matriz de importancia (imatrix-ETA0-preview-27B-1204.gguf) y publica proyectores de vision separados (mmproj-BF16.gguf, mmproj-F16.gguf y mmproj-Q8_0.gguf) para habilitar la entrada de imagenes en llama.cpp. La model card describe el proceso como "OBS/GPTQ quantized GGUF weights". No se detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO en ninguna de las etapas.

## Capacidades

- Generacion de texto conversacional con soporte de chat template propio.
- Comprension de imagen junto con texto (pipeline image-text-to-text) mediante los proyectores mmproj.
- Tool calling / function calling en formato XML, reforzado explicitamente en los 1.575 pasos de entrenamiento adicional.
- Razonamiento multiturno y conversaciones de contexto largo, hasta 262.144 tokens configurados.
- Compatibilidad con endpoints compatibles (tag endpoints_compatible en el Hub).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente multimodal en estacion de trabajo: con Q4_K_M (16,30 GB) y el proyector mmproj-Q8_0 se puede ejecutar en llama-server con `-c 32768` en una GPU de 24 GB, manteniendo un acuerdo top-1 del 95,45% en held-out frente a BF16.
- Atencion al cliente automatizada con imagenes: el modelo acepta capturas, documentos escaneados o fotos junto a texto y mantiene conversaciones multiturno gracias a la ventana de 262.144 tokens.
- Agentes con llamadas a herramientas: el entrenamiento especifico en tool calling XML lo hace adecuado para pipelines de agentes que invocan APIs y encadenan varios pasos, con la advertencia de que las cuantizaciones por debajo de 4,5 bits por peso solo estan recomendadas para entornos con memoria muy limitada.
- Procesamiento de documentacion tecnica de gran extension: la ventana de contexto permite cargar manuales completos o repositorios de documentacion junto con imagenes de diagramas y hacer preguntas sobre ellos.
- Asistente de codigo con contexto de repositorio: en combinacion con herramientas de lectura de ficheros, la ventana larga y el soporte de function calling permiten flujos de edicion asistida en local sin enviar codigo a la nube.
- Analisis de imagenes en entornos sin conexion: al ser pesos GGUF ejecutables en llama.cpp, se puede integrar en entornos aislados (sanidad, legal, industrial) donde no se permite salida a internet.
- Evaluacion e investigacion de cuantizaciones: el repositorio publica curvas de divergencia KL y acuerdo top-1 por variante, util para estudios de degradacion por cuantizacion en modelos multimodales de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 6,23 GB | 0,608048 | 66,55% | 0,882514 | 70,78% | 0,733624 | 66,25% | 6/7 |
| IQ2_XXS | 7,34 GB | 0,261421 | 77,32% | 0,778636 | 77,01% | 0,403874 | 75,25% | 6/7 |
| Q2_K | 9,68 GB | 0,084556 | 86,60% | 0,469434 | 84,91% | 0,164338 | 85,65% | 7/7 |
| IQ3_S | 12,00 GB | 0,041059 | 90,77% | 0,313068 | 88,80% | 0,074534 | 90,19% | 7/7 |
| Q3_K_M | 12,94 GB | 0,024408 | 93,10% | 0,248587 | 91,53% | 0,052269 | 91,85% | 7/7 |
| IQ4_XS | 14,07 GB | 0,016148 | 94,53% | 0,164535 | 93,27% | 0,032049 | 93,57% | 7/7 |
| Q4_K_S | 15,25 GB | 0,011103 | 95,40% | 0,132933 | 93,92% | 0,026052 | 94,71% | 7/7 |
| Q4_K_M | 16,30 GB | 0,007351 | 96,11% | 0,104730 | 94,85% | 0,016047 | 95,45% | 7/7 |
| Q5_K_M | 19,70 GB | 0,002962 | 97,36% | 0,074789 | 96,51% | 0,005244 | 97,35% | 7/7 |
| Q6_K | 21,77 GB | 0,001792 | 98,03% | 0,063705 | 97,17% | 0,002881 | 98,16% | 7/7 |
| Q8_0 | 28,60 GB | 0,000849 | 98,72% | 0,039970 | 97,75% | 0,000873 | 98,73% | 7/7 |

Segun la model card, todas las variantes hasta IQ3_S pasan la comprobacion de tool calling XML, marcada con asterisco como "below 4.5 bits per weight: for memory-limited use".

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache): de 6,23 GB en IQ1_S a 28,60 GB en Q8_0. Con Q4_K_M, el punto recomendado en el quickstart, son 16,30 GB mas el proyector de vision Q8_0.
- La KV cache para 32.768 tokens y 262.144 tokens anade memoria proporcional; el modelo base declara 262.144 tokens de limite, pero la capacidad real de servicio depende del runtime y de la memoria disponible.
- GPU de consumo: Q4_K_M cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) y las cuantizaciones Q2_K a IQ3_S permiten bajar a tarjetas de 12-16 GB. IQ1_S e IQ2_XXS estan pensadas para entornos con menos de 10 GB.
- GPU de centro de datos: A100 40/80 GB y H100 permiten Q8_0 con contexto largo; las cuantizaciones menores dejan margen amplio para KV cache.
- Opciones de despliegue: llama.cpp (llama-server, version b13681 o posterior) mediante `-hf`; los ficheros GGUF tambien son utilizables con otros runtimes compatibles con GGUF. vLLM y TGI no aparecen mencionados en la informacion disponible para esta distribucion.
- Latencia y throughput: no disponible.
- Repositorio: 166,4 GB en total, al incluir todas las variantes de cuantizacion y los proyectores de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-GGUF (esta ficha) | 26.895.998.464 | 262.144 | GGUF, 11 cuantizaciones + 3 mmproj | Apache 2.0 | Derivado de Qwen3.8-27B, entrenado en tool calling XML |
| OpenMOSS-Team/ETA0-preview-27B-1204 | ~27B | 262.144 | Safetensors BF16 (18 shards) | Apache 2.0 | Modelo base sin cuantizar, referencia de calidad |
| OpenMOSS-Team/ETA0-preview-27B | ~27B | no disponible | Safetensors | Apache 2.0 | Checkpoint step6000 previo, sin el entrenamiento adicional de tool calling |

No se dispone en la informacion proporcionada de resultados comparativos de calidad entre estas variantes ni frente a otros modelos multimodales de tamano equivalente.

## Limitaciones y advertencias

- Es una cuantizacion: las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, Q2_K, IQ3_S) degradan de forma notable la fidelidad, con KL en WikiText-2 de hasta 0,608 y acuerdo top-1 del 66,55% en IQ1_S; la model card las restringe a usos con memoria muy limitada.
- El modelo base es una continuacion de entrenamiento desde step6000; las evaluaciones del ETA0-preview-27B original no deben atribuirse a este checkpoint sin evaluar de nuevo.
- No se documenta el dataset de entrenamiento adicional, por lo que no se puede evaluar el riesgo de sobreajuste al formato de tool calling XML ni a los dominios cubiertos.
- Los 262.144 tokens de contexto son un limite de configuracion; la model card advierte que no constituye una evaluacion del comportamiento real a todas las longitudes.
- Sesgos conocidos, riesgo de alucinacion y comportamiento multilingue: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion; se recomienda conservar el fichero LICENSE y las notas de derivacion del modelo base.
- Requiere llama.cpp b13681 o posterior y la plantilla de chat y el processor originales para formatear correctamente las peticiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md incluido en el repositorio de Hugging Face
