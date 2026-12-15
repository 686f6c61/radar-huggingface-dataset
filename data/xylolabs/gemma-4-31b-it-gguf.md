# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Gemma 4 31B IT GGUF es la conversión a formato GGUF y la cuantización del modelo multimodal google/gemma-4-31B-it, realizada por Xylolabs. Está pensado para ejecutarse con llama.cpp en CUDA, Metal o CPU, y cubre la tarea image-text-to-text (entrada de imagen y texto, salida de texto). El modelo base tiene 30.697.345.596 parámetros (~30,7 B) y la cuantización fue calibrada con un fichero imatrix propio.

El repositorio ofrece un abanico amplio de cuantizaciones, desde Q8_0 (32,6 GB) hasta IQ1_S (7,2 GB), además de los ficheros mmproj necesarios para el proyector multimodal (F16 y Q8_0). La model card publica métricas de fidelidad frente a la pasada BF16 del modelo original en chat en inglés y coreano: divergencia KL media y acuerdo top-1 por cuantización.

Es relevante ahora porque permite desplegar un modelo de 31B con capacidad visual en hardware de consumo (por ejemplo, RTX 4090 con Q3_K_M a 32K de contexto) y en GPUs de centro de datos con contexto de hasta 256K usando Q8_0, todo bajo licencia Apache 2.0 y con soporte directo en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; pesos convertidos a GGUF para llama.cpp) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (32K en 24 GB, 64K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS (imatrix), IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj F16 y Q8_0 para la parte visual |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o cabezas) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí consta es que el repositorio es una conversión a GGUF del modelo google/gemma-4-31B-it, con cuantizaciones generadas por Xylolabs y calibración mediante un fichero imatrix (gemma-4-31B-it.imatrix, 27,52 MB), lo que indica uso de cuantización con importancia para las variantes IQ y para IQ4_XS-imat.

La model card indica que los ficheros requieren llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y que el pipeline es image-text-to-text, con ficheros mmproj separados para el codificador visual. También menciona que se puede desactivar el modo de razonamiento pasando `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica que el modelo base soporta etiquetas think en su plantilla de chat.

## Capacidades

- Generación de texto conversacional (pipeline conversational) en inglés y coreano.
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante los ficheros mmproj.
- Modo de razonamiento activable o desactivable a través de la plantilla de chat (etiquetas think).
- Ejecución local con llama.cpp en CUDA, Metal y CPU.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como servidor (llama-server).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni otros idiomas distintos de inglés y coreano.

## Casos de uso

- Asistente conversacional local en inglés o coreano: con Q5_K_M o Q8_0 en una GPU de 32 GB o más, el modelo puede mantener diálogos multi-turno con contexto de 32K a 256K según el hardware, sin depender de APIs externas.
- Análisis de imágenes en estación de trabajo: usando los ficheros mmproj (F16 o Q8_0) junto con una cuantización Q4_K_M o Q5_K_M, se puede describir, resumir o extraer información de capturas, diagramas o documentos escaneados en local.
- Despliegue en servidor con llama-server: el tag endpoints_compatible y las flags documentadas (`--jinja`, `-c`, `-ngl`) permiten exponer el modelo como servicio HTTP para integrarlo en aplicaciones internas.
- Evaluación de cuantizaciones para producción: las métricas de KL y top-1 publicadas permiten elegir el compromiso entre tamaño (7,2 GB en IQ1_S) y fidelidad (97,36% top-1 en Q8_0) según la VRAM disponible.
- Ejecución en Apple Silicon: con Mac Studio M5 Max/Ultra (128-512 GB unificados) se puede cargar Q8_0 con contexto de 256K usando Metal.
- Prototipado en GPU de consumo: en RTX 4090/3090 (24 GB) con Q3_K_M (15,3 GB) se obtiene un modelo multimodal de 31B con 32K de contexto, útil para pruebas de concepto y desarrollo.
- Razonamiento con modo thinking controlable: desactivando el modo de razonamiento se obtienen respuestas directas de menor latencia; activándolo se puede usar para tareas que requieran pasos intermedios.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cada cuantización frente a la pasada BF16 del modelo original en Transformers (chat en inglés y coreano):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Q2_K | 11,916 GB | 0,4023 | 71,12% |
| IQ3_M | 14,424 GB | 0,1230 | 83,13% |
| Q3_K_M | 15,287 GB | 0,1086 | 83,72% |
| IQ4_XS-imat | 16,736 GB | 0,0493 | 88,24% |
| Q5_K_M | 21,846 GB | 0,0116 | 94,02% |
| Q6_K | 25,201 GB | 0,0048 | 95,78% |
| Q8_0 | 32,636 GB | 0,0015 | 97,36% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros); las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al modelo BF16.

## Requisitos de hardware

- VRAM estimada: desde ~7,2 GB (IQ1_S) hasta ~32,6 GB (Q8_0) solo para los pesos; hay que sumar el fichero mmproj (0,81 GB en Q8_0 o 1,20 GB en F16) si se usa la entrada de imagen, más el espacio para la caché KV según el contexto.
- GPU recomendadas según la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q3_K_M (15,3 GB), contexto 32K.
  - RTX 5090 (32 GB): Q5_K_M (21,8 GB), contexto 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 (32,6 GB), contexto 64K.
  - H100 (80 GB): Q8_0, contexto 256K.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0, contexto 256K.
  - DGX Spark (128 GB unificados): Q8_0, contexto 256K.
  - Mac Studio M5 Max (128 GB unificados): Q8_0, contexto 256K.
  - GPU de centro de datos de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0, contexto 256K.
- Cabe en GPU de consumo: sí, con cuantizaciones Q3_K_M o inferiores en 24 GB; Q4_K_M (18,3 GB) y Q5_K_M (21,8 GB) también entran en 24 GB si se reduce el contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en CUDA, Metal o CPU, con el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-GGUF | ~30,7 B | hasta 256K segun hardware | GGUF | Apache 2.0 | Cuantizaciones de 7,2 GB a 32,6 GB; multimodal con mmproj |
| google/gemma-4-31B-it | ~30,7 B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base original en Transformers; referencia de fidelidad |
| Otras cuantizaciones GGUF de gemma-4-31B-it | ~30,7 B | segun hardware | GGUF | Apache 2.0 | No se dispone de datos concretos en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de la misma categoría; la única comparación documentada es la fidelidad de cada cuantización respecto al BF16 del modelo base.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o alucinación en la información disponible.
- Cuantizaciones agresivas: los ficheros por debajo de 4,5 bpw (IQ1_S, IQ1_M, IQ2_*, IQ3_*) están pensados para entornos con memoria limitada y pierden fidelidad de forma notable (Q2_K: 71,12% top-1; IQ1_S: 7,2 GB, sin métricas publicadas).
- Ficheros marcados como "pending": varias cuantizaciones (Q4_K_M, Q4_K_S, IQ4_NL, IQ2_XXS, IQ1_S, IQ1_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS) aparecen como pendientes en la model card, por lo que su disponibilidad o validación puede no estar completa.
- Dependencia de versión: se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no cargar correctamente los ficheros.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE incluido y las condiciones del modelo base google/gemma-4-31B-it.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Contexto: el contexto máximo efectivo depende de la VRAM disponible; superar el contexto recomendado por hardware puede provocar errores de memoria o degradación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
