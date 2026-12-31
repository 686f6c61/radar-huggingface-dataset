# numinousmuses/Inkling-2-Mini-8GB-GGUF

## Resumen

Inkling-2-Mini-8GB-GGUF es una cuantización GGUF del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario numinousmuses y pensada para ejecutarse en llama.cpp sin parches ni kernels personalizados. El archivo principal, `inkling-gptq-u1h4.gguf`, ocupa 7,92 GB y comprime un checkpoint original de 20,2 GB (19,5 GB de pesos más una cabeza MTP de 0,64 GB), lo que supone una reducción de aproximadamente 2,5 veces. El modelo base tiene 26.070.385.152 parámetros de pesos según los metadatos del Hub y es de tipo mixture-of-experts con 128 expertos por capa en 24 capas.

La relevancia de esta ficha está en su objetivo de optimización: mantener la fidelidad del modelo original en un presupuesto de 8 GB de VRAM. El autor reporta una divergencia KL media respecto al modelo BF16 de 0,101 en texto de wiki y 0,071 en conversación, y una puntuación media de tareas de 88,2 frente a 88,8 del modelo base. Con contexto de 32k el proceso de llama-server consume 9.320 MiB, por lo que cabe en una GPU de 12 GB con unos 2,9 GB de margen.

El interés práctico es doble: permite desplegar un MoE de 26.000 millones de parámetros en hardware de consumo o en un Mac de 16 GB, y ofrece una comparativa medida frente a cuantizaciones alternativas (Unsloth, TernaryNet, ISTA GSQ-RCO) en el mismo entorno de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con 128 expertos por capa y 24 capas; el modelo base incluye una cabeza MTP |
| Parametros totales | 26.070.385.152 parametros de pesos (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; el autor valida 32.768 tokens (`-c 32768`) |
| Tipos de cuantizacion | GPTQ sobre tensores de experto con cuantizacion u1h4, empaquetado en GGUF mediante `llama-quantize`; el repo tambien incluye una version previa gptq-v5q5 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`inkling-gptq-u1h4.gguf`), con tensores de layout descritos en `lay-u1.json` y `flags-u1.txt` |

Datos adicionales del repositorio: tamaño del repo 7,9 GB, sha256 de `inkling-gptq-u1h4.gguf` = `144486e234c691871641f4be71cf19dd980a6e0f438cf54132b15f4b07c30dab`. Los pesos del modelo base usan NVFP4 en 20 capas y MXFP8 en 4 capas para los expertos, con atención, embeddings y cabeza de salida en BF16.

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini, es un transformer de mezcla de expertos con 128 expertos por capa en 24 capas. El checkpoint se distribuye en 20,2 GB con los expertos cuantizados en NVFP4 (20 capas) y MXFP8 (4 capas), mientras que atención, embeddings y cabeza de salida permanecen en BF16. El repositorio también incorpora una cabeza MTP de 0,64 GB. La conversión a BF16 completa arroja 52,2 GB, cifra que el autor recalca que corresponde a los mismos pesos, no a un modelo distinto.

El proceso de cuantización aplicó GPTQ a cada tensor de experto y después llmaman-quantize estándar para escribir el GGUF. La calibración usó 1.408 secuencias y 918.000 tokens de texto del split de entrenamiento: 256 ventanas cada una de wiki, web, código y texto de políticas, más 384 conversaciones cortas completas generadas por el propio Inkling para prompts de entrenamiento. La matriz de importancia procede de un conjunto anterior de 352 secuencias. El autor calculó hessianas por experto ejecutando el modelo BF16 en transformers y acumulando H = XᵀX para cada uno de los 128 expertos en cada una de las 24 capas. No se describe uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento de tareas y evaluación de tipo agente: la suite "agéntica" del autor evalúa resolución de tareas con múltiples pasos.
- Generación y edición de código así como tareas de codificación agéntica (91 de 100 tareas resueltas en A100 SXM4 con esta cuantización).
- Procesamiento de textos largos hasta 32k tokens en la configuración probada, útil para recuperación y resumen sobre conversaciones o documentos extensos.
- Capacidad de mezcla de expertos con enrutamiento disperso, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo número de parámetros.
- Incluye cabeza MTP en el modelo base, aunque la información disponible no detalla si esta cuantización conserva su uso en llama.cpp.
- Multilingüismo: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto configurable de hasta 32.768 tokens, suficiente para mantener historial amplio y documentación de producto, con un consumo de 9.320 MiB en ese contexto.
- Codificación agéntica en entornos con presupuesto de GPU: el autor reporta 91 de 100 tareas resueltas en una A100 SXM4, por encima de las 89 de Unsloth UD-IQ2_XXS y 90 de la versión previa gptq-v5q5, así que sirve como agente que llama a herramientas y ejecuta múltiples pasos.
- Asistentes locales en portátiles con GPU de 12 GB: con 9.320 MiB en 32k, cabe en una tarjeta de 12.288 MiB con unos 2,9 GB libres para el sistema y otros procesos.
- Ejecución en Mac de 16 GB: el autor modela un consumo por debajo del límite de working set de Metal de 11,84 GiB (12.124 MiB) del M1 de 16 GB, lo que permite servir llama-server localmente (esta cifra está modelada desde CUDA y no medida).
- Evaluación de calidad de cuantizaciones: el repositorio y los datos KL publicados se pueden usar como referencia comparativa al decidir entre tamaños de 8 a 11,4 GB según el hardware disponible.
- Procesamiento por lotes de documentos con llama.cpp: al no requerir forks ni kernels específicos, se integra en pipelines existentes de llama-server con `-ngl 99 -fa on` y una sola ranura.
- Prototipado de modelos de razonamiento en investigación: el archivo `lay-u1.json` y el directorio `code/` documentan el layout de tensores y el código GPTQ, lo que facilita reproducir o modificar el esquema de cuantización.
- Chatbot on-premise con texto de política y documentación interna: la calibración incluyó 256 ventanas específicamente de texto de políticas, lo que reduce la degradación típica en ese dominio.

## Benchmarks y rendimiento

| Archivo | Tamaño | Wiki KL | Chat KL | Media tareas (2 ejecuciones) | Agéntico A100 SXM4 |
|---|---|---|---|---|---|
| Base (pesos originales, como BF16) | 20,2 GB enviado / 52,2 GB BF16 | 0 | 0 | 88,8 | 77 / 100 (28 timeouts) |
| **gptq-u1h4 (este repo)** | **7,92 GB** | **0,101** | **0,071** | **88,2** | **91 / 100** |
| Unsloth UD-IQ1_M | 8,02 GB | 0,113 | 0,097 | no ejecutado | no ejecutado |
| gptq-v5q5 (versión previa) | 8,01 GB | 0,127 | 0,086 | 88,0 | 90 / 100 |
| Unsloth UD-IQ2_XXS | 8,49 GB | 0,098 | 0,083 | 88,2 | 89 / 100 |
| TernaryNet T-Inkling2-Mini | 7,78 GB | 0,072 | 0,132 | 87,2 (una ejecución) | 82 / 100 |
| ISTA GSQ-RCO IQ2_S | 8,98 GB | 0,127 | 0,136 | 88,4 | no ejecutado |
| ISTA GSQ-RCO Q2_K_XL | 9,79 GB | 0,089 | 0,094 | 88,1 (una ejecución) | no ejecutado |
| ISTA GSQ-RCO IQ3_XXS | 10,61 GB | 0,060 | 0,071 | 89,1 | no ejecutado |
| ISTA GSQ-RCO IQ3_S | 11,43 GB | 0,044 | 0,050 | 88,5 (una ejecución) | no ejecutado |

| Archivo | VRAM 8k (MiB) | VRAM 32k (MiB) | Wiki KL / top-1 igual | Chat KL / top-1 igual | Ejecuciones de tarea | Media |
|---|---|---|---|---|---|---|
| gptq-u1h4 | 8.480 | 9.320 | 0,101 / 86,5% | 0,071 / 91,6% | 88,3; 88,2 | 88,2 |
| GSQ-RCO IQ2_S | 8.938 | 9.778 | 0,127 / 85,1% | 0,136 / 88,8% | 88,4; 88,3 | 88,4 |
| GSQ-RCO Q2_K_XL | 9.720 | 10.560 | 0,089 / 87,6% | 0,094 / 90,5% | 88,1 | 88,1 |
| GSQ-RCO IQ3_XXS | 10.416 | 11.256 | 0,060 / 89,7% | 0,071 / 91,6% | 89,0; 89,1 | 89,1 |
| GSQ-RCO IQ3_S | 11.196 | 12.036 | 0,044 / 91,6% | 0,050 / 92,8% | 88,5 | 88,5 |

Metodología declarada: motor llama.cpp b580dc1 (excepto el archivo de TernaryNet, que solo carga en su fork, release inkling-v1.2-c653d2e), mediciones del 24 y 28 de diciembre de 2026, tarjetas A100 80 GB (una PCIe y el resto SXM4). La KL es la divergencia media respecto a la distribución de siguiente token del modelo BF16. Memoria medida con `nvidia-smi` tras una generación de 512 tokens, una ranura y flash attention activado. No hay datos publicados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 8.480 MiB con contexto de 8k y 9.320 MiB con 32k (A100, llama-server, una ranura, flash attention).
- Cabe en GPU de 12 GB (12.288 MiB) con 2,9 GB de margen a 32k.
- Opción para Mac de 16 GB: por debajo del límite de working set de Metal de 11,84 GiB (12.124 MiB) del M1; cifra modelada, no medida.
- GPU recomendadas por el autor: A100 SXM4 80 GB (mediciones) y A100 PCIe 80 GB; no se han publicado mediciones en RTX 4090, H100 u otras.
- Despliegue: llama.cpp stock (`llama-server -m inkling-gptq-u1h4.gguf -c 32768 -ngl 99 -fa on`), descarga con `hf download numinousmuses/Inkling-2-Mini-8GB-GGUF inkling-gptq-u1h4.gguf --local-dir .`. Compatible con endpoints del Hub (`endpoints_compatible`).
- Latencia y throughput: no disponibles de forma numérica; el autor comenta que la copia BF16 decodifica lentamente en una A100, lo que provoca timeouts en la suite agéntica, mientras que esta cuantización no muestra ese problema.
- Comparativa de memoria: gptq-v5q5 consume 8.644 MiB a 8k y 9.484 MiB a 32k; Unsloth UD-IQ2_XXS consume 9.884 MiB a 32k.

## Comparativa con modelos similares

| Modelo / cuantizacion | Tamaño | Contexto validado | Fidelidad (KL) | Media tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gptq-u1h4 (este repo) | 7,92 GB | 32k | 0,101 wiki / 0,071 chat | 88,2 | Apache-2.0 | llama.cpp stock |
| Unsloth UD-IQ1_M | 8,02 GB | no disponible | 0,113 / 0,097 | no disponible | no disponible | llama.cpp stock (por contexto) |
| Unsloth UD-IQ2_XXS | 8,49 GB | 32k | 0,098 / 0,083 | 88,2 | no disponible | llama.cpp stock |
| TernaryNet T-Inkling2-Mini | 7,78 GB | no disponible | 0,072 / 0,132 | 87,2 | no disponible | fork propio (release inkling-v1.2-c653d2e) |
| ISTA GSQ-RCO IQ2_S | 8,98 GB | 32k | 0,127 / 0,136 | 88,4 | no disponible | llama.cpp stock |
| ISTA GSQ-RCO IQ3_XXS | 10,61 GB | 32k | 0,060 / 0,071 | 89,1 | no disponible | llama.cpp stock |

Conclusión del autor: frente a IQ1_M, mismo tamaño, mejora 10% en KL de wiki y 26% en chat; frente a IQ2_XXS es 0,57 GB menor, empata en media de tareas y mejora 14% en KL de chat, aunque empeora 3% en wiki; frente a IQ2_S es 1,06 GB menor con 20% menos de KL en wiki y 48% menos en chat. Frente a IQ3_XXS pierde 41% de KL en wiki y 0,9 puntos de tarea a cambio de 2,69 GB; el autor recomienda IQ3_XXS si se dispone de 12 GB.

## Limitaciones y advertencias

- La cuantización introduce una divergencia media KL de 0,101 (wiki) y 0,071 (chat) respecto al BF16; en el 86,5% (wiki) y el 91,6% (chat) de los casos mantiene el mismo token top-1.
- El benchmark "agéntico" se midió con tarjetas A100 SXM4; el modelo base en BF16 sufrió 28 timeouts por velocidad de decodificación, no por calidad, lo que hace que la comparación con la fila "base" no sea equivalente en condiciones.
- Los benchmarks se realizaron el 24 y 28 de diciembre de 2026 con una versión concreta de llama.cpp (b580dc1); cambios posteriores del motor pueden alterar resultados.
- La media de tareas separa poco entre cuantizaciones (88,1 a 89,1 en casi todos los archivos); el autor mismo indica que la KL es más discriminante que la media.
- La medición de memoria en Mac de 16 GB es una modelización a partir de datos CUDA y no está verificada empíricamente.
- Sesgos conocidos del modelo base: no disponibles.
- Limitaciones de idioma: no disponible la lista de idiomas soportados; la calibración es mayoritariamente en inglés (wiki, web, código y texto de políticas).
- Riesgo de alucinación: no hay evaluación publicada en esta ficha.
- El archivo de TernaryNet no carga en llama.cpp estándar y requiere su fork; los demás archivos, incluido el de este repo, sí funcionan en llama.cpp stock.
- Licencia Apache-2.0 en los metadatos del Hub; se recomienda verificar los términos del modelo base thinkingmachines/Inkling-2-Mini para uso comercial, ya que no se detallan en la información disponible.
- No se incluyen datos de formato de chat o plantilla de prompt en la model card, por lo que la integración conversacional debe verificarse con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/numinousmuses/Inkling-2-Mini-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Archivos complementarios del repo: `lay-u1.json`, `flags-u1.txt`, directorio `code/` (código GPTQ)
- Otros repos citados en la model card: Unsloth (archivos UD-IQ1_M y UD-IQ2_XXS de Inkling 2 Mini), ISTA-DASLab (GSQ-RCO GGUFs), TernaryNet (fork inkling-v1.2-c653d2e)
- Paper, blog o demo adicionales: no disponibles
