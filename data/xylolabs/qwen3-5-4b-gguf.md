# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3.5-4B de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y está orientado a generación de texto conversacional, con soporte declarado para inglés y coreano. La cuantización permite ejecutar el modelo en hardware de consumo con requisitos de memoria que van desde 1,37 GB (IQ1_S) hasta 4,48 GB (Q8_0).

La relevancia de esta publicación radica en la disponibilidad de un abanico muy amplio de cuantizaciones (desde IQ1_S hasta Q8_0) con métricas de fidelidad frente a BF16 publicadas (divergencia KL y coincidencia top-1 sobre WikiText-2, chat y texto reservado), lo que permite elegir el compromiso entre tamaño y calidad con datos objetivos. Además, se incluyen ficheros `mmproj` (BF16 y Q8_0) para entrada multimodal mediante `llama-mtmd-cli`, aunque el modelo base se presenta como text-only en la model card.

El repositorio ocupa 42,4 GB en total y acumula 14.040 descargas. La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (segun la tabla de recomendaciones de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; ficheros mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros mmproj GGUF para multimodal |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: los ficheros GGUF se han generado con llama.cpp (build concreta enlazada en la model card) y se ha utilizado un fichero `imatrix` (`Qwen3.5-4B-Q4_K_M.imatrix.gguf`, 3,13 MB) para las cuantizaciones con importance matrix. La model card indica que el fichero del modelo excluye el módulo de predicción multi-token (multi-token prediction).

La innovación técnica destacable de esta publicación es la evaluación sistemática de fidelidad de cada cuantización frente a BF16 mediante divergencia KL y coincidencia top-1 sobre tres conjuntos (WikiText-2, chat y texto reservado). Los resultados muestran que hasta Q4_K_M la pérdida es muy contenida (KL de 0,009382 en WikiText-2, top-1 del 95,235%), mientras que por debajo de 4,5 bits por peso (marcadas con asterisco en la tabla de ficheros) la degradación se acelera notablemente: IQ1_S llega a KL de 1,777945 y top-1 del 45,255%.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Entrada multimodal (imágenes) mediante los ficheros `mmproj` y `llama-mtmd-cli`, aunque la model card describe el modelo como text-only para generación con llama.cpp.
- Contexto largo de hasta 256K tokens según la tabla de recomendaciones de hardware.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo de razonamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en local para inglés y coreano: con la cuantización Q4_K_M (2,9 GB) el modelo cabe en cualquier GPU de 8 GB o superior, permitiendo desplegar un chatbot multi-turno con contexto de hasta 256K tokens sin depender de APIs externas.
- Procesamiento de documentos largos en coreano o inglés: el contexto de 256K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos en una sola pasada.
- Despliegue en equipos con memoria muy limitada: las cuantizaciones IQ1_S (1,37 GB) e IQ1_M (1,43 GB) permiten ejecutar el modelo en dispositivos con 2-4 GB de RAM o VRAM, aceptando la pérdida de calidad documentada (top-1 del 45-55%).
- Aplicaciones de escritorio y edge computing: al ser un GGUF compatible con llama.cpp, puede integrarse en aplicaciones de escritorio, Raspberry Pi o portátiles sin GPU dedicada mediante cuantizaciones Q3 o Q4.
- Clasificación y etiquetado de texto en pipelines de datos: con Q5_K_M o Q6_K (top-1 superior al 95-97%) se obtiene una fidelidad cercana al modelo BF16 para tareas de anotación automática por lotes.
- Análisis de imágenes con entrada multimodal: usando `llama-mtmd-cli` con el fichero `mmproj-Qwen3.5-4B-Q8_0.gguf` (0,367 GB) se pueden procesar consultas sobre imágenes junto con texto, útil para descripción de capturas o extracción de información visual.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 para 18 cuantizaciones, lo que lo convierte en un recurso para investigar el impacto de la cuantización en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente publica métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,477 GB | 0,001686 | 98,216% | 0,000800 | 98,824% | 0,000962 | 98,510% |
| Q6_K | 3,461 GB | 0,004751 | 96,961% | 0,002641 | 97,626% | 0,003291 | 96,931% |
| Q5_K_M | 3,072 GB | 0,007748 | 95,833% | 0,005254 | 96,820% | 0,007111 | 95,559% |
| Q4_K_M | 2,910 GB | 0,009382 | 95,235% | 0,008959 | 95,451% | 0,010765 | 95,088% |
| Q4_K_S | 2,564 GB | 0,026336 | 92,358% | 0,021243 | 94,096% | 0,027676 | 91,863% |
| IQ4_NL | 2,579 GB | 0,030232 | 91,917% | 0,021520 | 93,990% | 0,030312 | 91,588% |
| IQ4_XS | 2,475 GB | 0,031460 | 91,721% | 0,022730 | 93,863% | 0,031726 | 91,324% |
| Q3_K_M | 2,262 GB | 0,089553 | 86,029% | 0,068945 | 89,348% | 0,097418 | 85,333% |
| IQ3_M | 2,169 GB | 0,087213 | 86,392% | 0,066213 | 89,507% | 0,095753 | 85,686% |
| IQ3_S | 2,146 GB | 0,090805 | 86,235% | 0,070314 | 89,433% | 0,099134 | 85,510% |
| IQ3_XXS | 1,911 GB | 0,144964 | 81,995% | 0,116354 | 86,084% | 0,162799 | 81,147% |
| Q2_K | 1,915 GB | 0,262799 | 76,475% | 0,224560 | 81,749% | 0,312546 | 74,382% |
| IQ2_M | 1,748 GB | 0,271671 | 76,172% | 0,232915 | 80,541% | 0,332556 | 73,500% |
| IQ2_S | 1,659 GB | 0,378203 | 71,980% | 0,334352 | 76,704% | 0,476525 | 69,010% |
| IQ2_XS | 1,637 GB | 0,418788 | 71,069% | 0,376769 | 75,898% | 0,535259 | 66,990% |
| IQ2_XXS | 1,520 GB | 0,516680 | 68,353% | 0,459494 | 73,778% | 0,632951 | 64,686% |
| IQ1_M | 1,433 GB | 1,163619 | 55,005% | 1,205659 | 58,368% | 1,646517 | 45,912% |
| IQ1_S | 1,366 GB | 1,777945 | 45,255% | 1,868294 | 48,066% | 2,449187 | 35,284% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,37 GB (IQ1_S) y 4,48 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto deseado (hasta 256K tokens).
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) y DGX Spark (128 GB unificada), todas con Q4_K_M y contexto de 256K.
- Cabe en GPU de consumo: sí; con cuantizaciones Q4_K_M o inferiores cabe en GPUs de 8 GB o incluso integradas con memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se mencionan explícitamente en la model card). El tag `endpoints_compatible` sugiere compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base Qwen3.5-4B ni de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo pertenece a la categoría de modelos de aproximadamente 4B parámetros en formato GGUF para llama.cpp; las alternativas de la misma categoría serían otras cuantizaciones GGUF de modelos de tamaño similar, pero no se aportan datos de benchmarks que permitan compararlas.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; al ser un modelo de 4B, el riesgo es relevante en tareas de conocimiento factual.
- Degradación severa en cuantizaciones bajas: por debajo de 4,5 bits por peso (IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K) la coincidencia top-1 cae por debajo del 82% y en IQ1_S hasta el 45%, lo que las hace inadecuadas para tareas que requieran precisión.
- La model card advierte de que los ficheros excluyen el módulo de predicción multi-token del modelo base, por lo que el comportamiento puede diferir del modelo original en ese aspecto.
- Requiere una build de llama.cpp igual o posterior a la enlazada en la model card; versiones anteriores pueden no cargar correctamente el modelo.
- La multimodalidad se ofrece mediante ficheros `mmproj` separados, pero la model card describe el modelo como text-only; conviene validar el comportamiento multimodal antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B debe verificarse por si tuviera condiciones adicionales no reflejadas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Organización Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
