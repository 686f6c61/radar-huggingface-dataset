# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El paquete incluye 22 variantes de cuantizacion (desde BF16 hasta IQ2_XXS) e imatrix asociados, lo que permite desplegar el modelo en un rango amplio de hardware, desde GPUs de consumo hasta aceleradores de datacenter. El modelo conserva unicamente el decodificador de texto: prescinde de la torre de vision y del bloque MTP del modelo original.

El interes practico de esta publicacion reside en la granularidad de su tabla de precision: cada cuantizacion incluye metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir el punto de equilibrio tamano/precision con datos objetivos. Por ejemplo, Q4_K_M ocupa 1,34 GB con un KL de 0,008638 y un top-1 del 95,000 % en WikiText-2, mientras que Q2_K cae a un top-1 del 77,196 %.

La licencia Apache 2.0 del modelo base facilita el uso comercial, y el formato GGUF con soporte en llama.cpp b12343 o posterior lo hace compatible con herramientas como llama-server, Ollama o cualquier frontend que consuma la API compatible con OpenAI. La ficha del modelo no detalla la longitud de contexto del modelo base, aunque los ejemplos de ejecucion emplean 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Qwen3.5-2B, sin torre de vision ni bloque MTP) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun los ejemplos de ejecucion de la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer decoder-only de aproximadamente 1.880 millones de parametros. Esta publicacion es una cuantizacion del mismo: no se ha reentrenado ni ajustado el modelo, solo se han generado pesos GGUF en distintas precisiones. La model card indica explicitamente que la ejecucion en llama.cpp emplea unicamente el decodificador de texto, omitiendo la torre de vision y el bloque MTP (multi-token prediction) del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion de Xylolabs, que incluye ficheros imatrix para guiar la cuantizacion de baja precision (IQ4_XS, Q2_K, Q4_K_S, Q5_K_M, Q6_K, Q8_0, entre otros) y que publica metricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos de evaluacion (WikiText-2, chat y texto reservado).

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja` en llama-server).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no se detallan capacidades especificas en la model card de la cuantizacion).
- Ejecucion en CUDA, Metal y CPU mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servirlo detras de una API compatible con OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no disponible en esta cuantizacion, ya que se ha eliminado la torre de vision.
- Tool calling / function calling: no confirmado en la model card de esta publicacion.

## Casos de uso

- Despliegue en GPU de consumo: con Q4_K_M (1,34 GB) o Q5_K_M (1,45 GB) el modelo cabe holgadamente en una RTX 3060 de 12 GB o incluso en GPUs de 8 GB, dejando espacio para contexto y KV cache. Adecuado para prototipos locales de asistentes conversacionales.
- Inferencia en CPU: las variantes IQ2_XXS (0,77 GB) e IQ3_XXS (0,93 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp, con la penalizacion de precision que reflejan las tablas (top-1 del 71,966 % y 85,000 % respectivamente en WikiText-2).
- Servicio de chat con contexto largo: usando BF16 o Q8_0 en una RTX 4090 (24 GB) se puede servir con 32K tokens de contexto, suficiente para conversaciones multi-turno extensas o analisis de documentos medianos.
- Generacion de texto en pipelines por lotes: la variante Q8_0 (2,01 GB, top-1 del 98,201 % en WikiText-2) ofrece una precision casi identica a BF16 con la mitad de memoria, adecuada para tareas de clasificacion, resumen o extraccion donde la fidelidad importa.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 publicadas permiten a un equipo de investigacion seleccionar la cuantizacion optima para su restriccion de memoria sin necesidad de re-evaluar, usando los datos de WikiText-2, chat y texto reservado.
- Integracion en entornos edge o embebidos: los ficheros IQ2 e IQ3 por debajo de 1 GB posibilitan desplegar generacion de texto en dispositivos con memoria limitada, como mini-PCs o placas con GPU integrada.
- Backend compatible con OpenAI: el tag `endpoints_compatible` y el uso de `llama-server` permiten sustituir una API de pago por este modelo en herramientas que ya consuman el formato OpenAI, reduciendo costes en cargas de trabajo de baja complejidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16) sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL chat | top-1 chat | KL reservado | top-1 reservado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 98,201 % | 0,000898 | 98,137 % | 0,001221 | 97,804 % |
| Q6_K | 1,575 GB | 0,003011 | 96,922 % | 0,003031 | 96,931 % | 0,003675 | 96,775 % |
| Q5_K_M | 1,445 GB | 0,006592 | 95,520 % | 0,006462 | 95,559 % | 0,007618 | 95,343 % |
| Q5_K_S | 1,388 GB | 0,004772 | 95,990 % | 0,005403 | 96,098 % | 0,006703 | 95,990 % |
| Q4_K_M | 1,340 GB | 0,008638 | 95,000 % | 0,009760 | 94,814 % | 0,010763 | 94,382 % |
| Q4_K_S | 1,224 GB | 0,023815 | 91,853 % | 0,025069 | 92,098 % | 0,027339 | 91,265 % |
| Q4_0 | 1,218 GB | 0,021019 | 92,426 % | 0,024491 | 91,882 % | 0,028132 | 90,775 % |
| IQ4_NL | 1,217 GB | 0,016605 | 93,191 % | 0,019417 | 93,029 % | 0,022375 | 92,539 % |
| IQ4_XS | 1,173 GB | 0,030864 | 90,951 % | 0,030265 | 91,520 % | 0,037749 | 90,186 % |
| Q3_K_L | 1,169 GB | 0,047495 | 88,877 % | 0,054906 | 88,755 % | 0,065809 | 87,186 % |
| Q3_K_M | 1,111 GB | 0,040729 | 89,637 % | 0,048985 | 89,441 % | 0,057588 | 88,225 % |
| IQ3_M | 1,064 GB | 0,060800 | 87,637 % | 0,067752 | 87,627 % | 0,081518 | 85,539 % |
| IQ3_S | 1,055 GB | 0,066918 | 87,069 % | 0,072820 | 86,931 % | 0,088579 | 84,922 % |
| Q3_K_S | 1,034 GB | 0,065940 | 87,373 % | 0,079524 | 86,559 % | 0,089472 | 85,078 % |
| IQ3_XS | 1,031 GB | 0,075598 | 86,260 % | 0,084538 | 86,157 % | 0,099789 | 84,225 % |
| Q2_K | 1,005 GB | 0,219288 | 77,196 % | 0,224746 | 78,216 % | 0,266260 | 74,804 % |
| IQ3_XXS | 0,934 GB | 0,089848 | 85,000 % | 0,107044 | 84,324 % | 0,121834 | 83,059 % |
| IQ2_M | 0,863 GB | 0,154919 | 81,422 % | 0,192286 | 79,618 % | 0,213733 | 77,735 % |
| IQ2_S | 0,836 GB | 0,303472 | 73,525 % | 0,383500 | 71,873 % | 0,435679 | 69,147 % |
| IQ2_XS | 0,829 GB | 0,339047 | 72,480 % | 0,416853 | 70,569 % | 0,475441 | 67,412 % |
| IQ2_XXS | 0,772 GB | 0,344426 | 71,966 % | 0,450216 | 70,000 % | 0,497966 | 66,716 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 0,77 GB (IQ2_XXS) hasta 3,78 GB (BF16) solo para los pesos; hay que anadir la KV cache para el contexto configurado.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB) con BF16 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB); Mac Studio M5 Max (128 GB); GPU de datacenter de 141 GB; B200 (192 GB); Mac Studio M5 Ultra (256 GB); B300 (288 GB).
- GPU de consumo: si, cualquier GPU con 8 GB o mas puede ejecutar las cuantizaciones Q4 o Q5 con contexto moderado; las variantes IQ2/IQ3 caben en GPUs de 4-6 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp b12343 o posterior (obligatorio para cargar el conjunto completo de ficheros), llama-server con `--jinja`, y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc.).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoria. A continuacion se comparan caracteristicas estructurales con el modelo base y con otras cuantizaciones del mismo modelo:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | 1.881.825.088 | 32K | GGUF (22 cuantizaciones) | apache-2.0 | Solo decodificador de texto; incluye imatrix y tablas de KL/top-1 |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | safetensors | apache-2.0 | Modelo original con torre de vision y bloque MTP |
| Otras cuantizaciones GGUF de Qwen3.5-2B | 1.881.825.088 | no disponible | GGUF | apache-2.0 | No se dispone de datos de terceros en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion elimina la torre de vision y el bloque MTP del modelo original: no se puede usar para tareas multimodales ni se beneficia de la prediccion multi-token.
- Las cuantizaciones por debajo de Q4 pierden precision de forma notable: Q2_K baja a un top-1 del 77,196 % en WikiText-2 e IQ2_XXS al 71,966 %, lo que puede degradar tareas de razonamiento o codigo.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a un modelo de 1.880 millones de parametros; no se han publicado evaluaciones de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-2B por si existieran terminos adicionales no reflejados en esta cuantizacion.
- Requiere llama.cpp b12343 o posterior para cargar correctamente el conjunto completo de ficheros; versiones anteriores pueden no soportar la arquitectura.
- El repositorio ocupa 29,2 GB en total; conviene descargar solo la cuantizacion necesaria en lugar de clonar el repositorio completo.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
- Codigo de llama.cpp (rama b12343): https://github.com/ggml-org/llama.cpp/tree/b12343
- Implementacion de qwen35 en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
