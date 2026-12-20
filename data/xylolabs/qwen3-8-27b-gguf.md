# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un modelo multimodal de tipo image-text-to-text con 26.895.998.464 parametros (aproximadamente 26,9 mil millones), lo que lo situa en la categoria de modelos de ~27B con capacidad de procesamiento de imagenes y texto.

La relevancia de esta publicacion radica en que ofrece 15 variantes de cuantizacion que van desde Q8_0 (29,047 GB) hasta IQ1_S (6,192 GB), acompanadas de una evaluacion detallada de divergencia KL frente a los pesos BF16 de referencia en WikiText-2, datos held-out y conversacion. Esto permite a desarrolladores e investigadores elegir el compromiso entre calidad y huella de memoria segun su hardware, incluyendo equipos consumer con VRAM limitada.

El repositorio ocupa 205,9 GB e incluye proyectores de vision (mmproj) para entrada de imagenes. La licencia es Apache 2.0 y el modelo esta etiquetado para los idiomas ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; multimodal image-text-to-text) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en Q8_0 y F16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que se trata de un modelo multimodal image-text-to-text con aproximadamente 26,9 mil millones de parametros, del cual Xylolabs ha realizado la conversion a GGUF y la cuantizacion. La model card menciona un bloque MTP (multi-token prediction) que se conserva en la mayoria de las cuantizaciones, pero que se omite en los archivos IQ1 e IQ2.

En cuanto al proceso de cuantizacion, la model card documenta el uso de imatrix (etiqueta `imatrix` en los tags del repositorio) y proporciona mediciones de divergencia KL frente a los pesos BF16 de referencia. No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Procesamiento de imagenes y texto (image-text-to-text) mediante proyectores de vision mmproj en Q8_0 (0,629 GB) o F16 (0,928 GB).
- Modo de razonamiento ("thinking") activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`; la model card menciona etiquetas think para el pase de razonamiento.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en equipos consumer con VRAM limitada: las variantes IQ2_S (8,423 GB), IQ1_M (6,729 GB) o Q3_K_M (13,142 GB) permiten ejecutar un modelo de ~27B en GPUs de 8-16 GB mediante llama.cpp, a costa de una mayor divergencia KL documentada.
- Inferencia en CPU o Apple Silicon: el formato GGUF con soporte Metal y CPU permite ejecutar el modelo en portatiles y estaciones sin GPU dedicada, usando cuantizaciones Q4_K_M (16,564 GB) o inferiores.
- Analisis de imagenes con descripcion textual: cargando el proyector mmproj junto al archivo de lenguaje en `llama-server`, el modelo puede procesar entradas de imagen y texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas visuales.
- Servidor de chat local: `llama-server` con `--jinja` y plantilla de chat permite exponer una API conversacional compatible con clientes OpenAI, util para prototipado de asistentes en ingles o coreano.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL (WikiText-2, held-out, chat) permiten a investigadores seleccionar la cuantizacion optima para su presupuesto de memoria y requisitos de calidad.
- Modo de respuesta directa sin razonamiento: desactivando `enable_thinking` se obtienen respuestas mas rapidas para aplicaciones donde la latencia prima sobre el razonamiento extendido.
- Integracion en pipelines de CI o entornos sin GPU: la ejecucion en CPU con cuantizaciones pequenas (IQ2_XXS, IQ1_S) permite tareas de generacion de texto en servidores sin acelerador, con la advertencia de calidad reducida.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente a los pesos BF16 de referencia (WikiText-2, held-out y chat), asi como un recuento de respuestas correctas a 33 preguntas directas y 7 de razonamiento (BF16 obtiene 33 + 7):

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | Chat KL | Respuestas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 0,001067 | 0,002304 | no disponible |
| Q6_K | 24,168 GB | 0,001277 | 0,002040 | 0,002421 | no disponible |
| Q5_K_M | 19,869 GB | 0,003144 | 0,006067 | 0,006818 | no disponible |
| Q4_K_M | 16,564 GB | 0,007451 | 0,018714 | 0,014151 | 33/33 + 7/7 |
| Q4_K_S | 15,342 GB | 0,011513 | 0,027577 | 0,017392 | no disponible |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 0,032699 | 0,032862 | no disponible |
| Q3_K_M | 13,142 GB | 0,024496 | 0,061258 | 0,035113 | no disponible |
| IQ3_M | 12,595 GB | 0,027598 | 0,066934 | 0,039330 | no disponible |
| IQ3_S | 12,041 GB | 0,034623 | 0,080145 | 0,049603 | no disponible |
| Q2_K | 9,949 GB | 0,083321 | 0,182746 | 0,106677 | no disponible |
| IQ2_S | 8,423 GB | 0,149495 | 0,265675 | 0,219568 | 33/33 + 7/7 |
| IQ2_XS | 7,626 GB | 0,208699 | 0,356363 | 0,341042 | 31/33 + 7/7 |
| IQ2_XXS | 7,206 GB | 0,252642 | 0,422744 | 0,416447 | 29/33 + 6/7 |
| IQ1_M | 6,729 GB | 0,347792 | 0,524734 | 0,459252 | 31/33 + 7/7 |
| IQ1_S | 6,192 GB | 0,507723 | 0,706863 | 0,752243 | 22/33 + 5/7 |

Notas de la model card: las cuantizaciones por debajo de 4,5 bpw estan destinadas a entornos con memoria limitada; los archivos IQ1 e IQ2 omiten el bloque MTP; en algunas filas el texto de calibracion solapa con el texto de prueba de chat, por lo que conviene comparar en WikiText-2 y held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,2 GB (IQ1_S) y 29 GB (Q8_0) solo para los pesos; hay que anadir el proyector de vision (0,629 GB en Q8_0 o 0,928 GB en F16) si se usa entrada de imagen, mas la memoria de la cache KV segun la longitud de contexto.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 32-40 GB o superiores (A100 40GB, H100, RTX A6000); para Q5_K_M o Q4_K_M, GPUs de 24 GB (RTX 4090, RTX 3090, A10G); para cuantizaciones IQ3 e inferiores, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 3060 12GB).
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q4_K_M o inferiores, y en GPUs de 8-12 GB con cuantizaciones IQ2/IQ1, con la perdida de calidad documentada en la tabla de KL.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-cli` y `llama-server`, con soporte CUDA, Metal y CPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La unica referencia interna es el propio modelo base en BF16 (33 + 7 respuestas correctas), frente al cual se miden las divergencias KL de cada cuantizacion. Alternativas de la misma categoria (modelos multimodales de ~27B en GGUF) no aparecen documentadas en la model card, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS-imat y todas las IQ3, IQ2 e IQ1) presentan divergencias KL elevadas (hasta 0,507 en WikiText-2 para IQ1_S) y perdida de respuestas correctas (IQ1_S: 22/33 + 5/7 frente a 33 + 7 del BF16); deben usarse solo en entornos con memoria muy limitada.
- Los archivos IQ1 e IQ2 omiten el bloque MTP, lo que puede afectar al comportamiento de decodificacion especulativa o multi-token.
- En algunas cuantizaciones (marcadas con daga en la model card) el texto de calibracion solapa con el texto de prueba de chat, por lo que las metricas de chat KL no son directamente comparables entre si.
- Idiomas soportados limitados a ingles y coreano; no hay evidencia de rendimiento en castellano.
- No se documentan datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso de licencia deben respetarse al redistribuir los pesos cuantizados.
- El modelo base es multimodal y requiere cargar el proyector mmproj para entrada de imagen; sin el, solo funciona como modelo de texto.
- La longitud de contexto no esta documentada; el ejemplo de la model card usa `-c 8192`, por lo que no debe asumirse una ventana mayor sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del proyecto Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL media: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/resolve/main/accuracy-top1-dark.png
