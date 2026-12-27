# PorsukR/P220X-ThaiOCR-9B-W4A16

## Resumen

P220X-ThaiOCR-9B-W4A16 es la variante cuantizada a INT4 weight-only (W4A16) de P220X-ThaiOCR-9B, un modelo vision-language de 9.000 millones de parametros especializado en OCR de documentos tailandeses. Lo desarrolla Porsuk Rungarunsrisuk y parte del modelo base Qwen/Qwen3.5-9B (Apache-2.0). Convierte imagenes de paginas escaneadas, PDF, formularios, recibos y manuscritos en texto plano, Markdown o tablas HTML, y responde preguntas sobre el contenido del documento sin necesidad de reglas o plantillas por tipo de documento.

El modelo cubre tanto texto impreso como manuscrito en tailandes e ingles, y se presenta como una mejora sustancial respecto al anterior P220-ThaiOCR-9B (mismo tamano de 9B): segun la model card, reduce un 66 % los errores de caracter en manuscrito, un 61 % en texto impreso y un 61 % en el conjunto de pruebas de openthaigpt, con una mejora del 5 % en el promedio de ThaiOCRBench. En el benchmark ThaiOCRBench, el modelo en BF16 obtiene 0,733 frente a 0,738 de GPT-6.1 Sol, por encima de Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2.

Esta variante W4A16 esta pensada para servidores con GPU NVIDIA Ampere mediante vLLM, con pesos en formato compressed-tensors y calibracion realizada sobre texto de OCR en tailandes. Resulta relevante porque ofrece la precision de un modelo de 9B con un tamaño de repositorio de 9,1 GB, lo que facilita el despliegue en infraestructura de inferencia con presupuesto de VRAM ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.5-9B, tag `qwen3_5`) |
| Parametros totales | 9B (el alcance del recuento de parametros no ha sido verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de servicio de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | INT4 weight-only (W4A16 / GPTQ), formato compressed-tensors; calibrado sobre texto de OCR en tailandes |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 9,1 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer vision-language con capacidad de entrada imagen y texto y salida de texto. Sobre esa base se aplica un procedimiento denominado "Read -> Reject -> Reward": ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, un paso de UL (unlikelihood) contra lecturas erroneas de tipo "near-miss", y posterior aprendizaje por refuerzo con GRPO, con fusion final de los adaptadores. No se indica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Los pesos W4A16 se generaron a partir de los pesos BF16 con calibracion enfocada en calidad de OCR en tailandes. La model card indica que el modelo fue entrenado y evaluado sin modo de razonamiento (thinking desactivado), y que la plantilla de chat incluida desactiva las etiquetas think por defecto. Se han probado las versiones con vLLM 0.33.0 y transformers 5.17.0.

## Capacidades

- Transcripcion OCR de texto impreso en tailandes e ingles.
- Lectura de texto manuscrito en tailandes.
- Extraccion de estructura de documento: tablas en Markdown o HTML, formularios, recibos, PDF gubernamentales y escaneos.
- Comprension de documentos con preguntas sobre informacion clave, clasificacion, graficos y diagramas.
- Respuesta conversacional multi-turno sobre el documento (pipeline image-text-to-text con salida de texto).
- Generacion de salida en texto plano, Markdown o JSON por bloques (texto, encabezados, tablas).
- Compatible con la API de OpenAI mediante vLLM (`endpoints_compatible`).
- Sin modo de razonamiento activado por defecto.

## Casos de uso

- Digitalizacion masiva de archivo administrativo tailandes: procesar lotes de PDF y escaneos gubernamentales convirtiendolos a texto o JSON estructurado con bloques, encabezados y tablas, usando la ventana de 32.768 tokens para paginas densas sin fragmentar.
- Reconocimiento de manuscritos en formularios: extraer campos escritos a mano (CER del 5,73 % en BF16 y 6,13 % en GGUF Q4_K_M segun la model card), adecuado para censos, encuestas y registros hospitalarios en tailandes.
- Procesamiento de recibos y facturas para contabilidad: extraer lineas, importes y totales a tablas HTML/Markdown que alimentan sistemas ERP, con el prompt de transcripcion completa para evitar resumenes.
- Automatizacion de atencion al ciudadano: responder preguntas sobre el contenido de un documento subido (clasificacion, datos clave) en una conversacion multi-turno mediante la API compatible con OpenAI.
- Extraccion de tablas de informes tecnicos y graficos: obtener la estructura tabular y describir diagramas, util para pipelines de analitica que necesitan datos tabulares en formato procesable.
- Despliegue en servidores con GPU Ampere: servir el modelo en vLLM con W4A16 para reducir el consumo de VRAM frente a BF16 manteniendo calidad de OCR, con una latencia y throughput no publicados que habria que medir en el hardware objetivo.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, salvo indicacion):

| Metrica | Resultado |
|---|---|
| ThaiOCRBench (13 tareas, agregado) | 0,733 (GPT-6.1 Sol: 0,738) |
| CER manuscrito (BF16) | 5,73 % (GPT-6.1 Sol: 9,76 %) |
| CER texto impreso (BF16) | 0,28 % (GPT-6.1 Sol: 0,31 %) |
| CER manuscrito (GGUF Q4_K_M, 6,7 GB) | 6,13 % |
| CER texto impreso (GGUF Q4_K_M) | 0,33 % |
| Mejora frente a P220-ThaiOCR-9B | -66 % errores en manuscrito, -61 % en impreso, -61 % en openthaigpt, +5 % en ThaiOCRBench |

No se incluyen en la informacion disponible los resultados detallados de las 13 tareas de ThaiOCRBench ni la tabla comparativa completa (Qwen3.5-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2, GPT-6 Luna) mas alla de lo indicado en el texto de la model card, que afirma que el modelo supera a todos los modelos abiertos probados y a GPT-6.1 Sol en 4 de las 5 tareas de transcripcion y en los 6 conjuntos de CER.

## Requisitos de hardware

- VRAM estimada: no publicada de forma especifica para esta variante W4A16. Con pesos INT4 de 9B mas activaciones y cache KV, el tamaño de repositorio es de 9,1 GB. Como referencia, el modelo BF16 se lista con unos 19,3 GB de VRAM en LLM Explorer.
- GPU recomendadas: NVIDIA Ampere para esta variante W4A16 (segun la guia del autor); la guia tambien indica FP8 para Ada/Hopper, NVFP4 para Blackwell y GGUF para CPU, Mac u Ollama.
- Cabe en GPU de consumo: el autor recomienda la variante GGUF Q4_K_M (6,7 GB) para CPU, Mac u Ollama; para esta variante W4A16 no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM (`vllm serve PorsukR/P220X-ThaiOCR-9B-W4A16 --max-model-len 32768`), transformers 5.17.0, API compatible con OpenAI; existe endpoint en FriendliAI.
- Latencia y throughput: no disponibles. El autor indica que las pruebas se hicieron con vLLM 0.33.0 y transformers 5.17.0, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ThaiOCRBench / CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P220X-ThaiOCR-9B-W4A16 | 9B (INT4 W4A16) | 32.768 | 0,733 (BF16); CER manuscrito 5,73 % (BF16) | Apache-2.0 | Hugging Face, vLLM |
| GPT-6.1 Sol (cerrado) | no disponible | no disponible | 0,738; CER 9,76 % manuscrito / 0,31 % impreso | Propietaria | API |
| Qwen3.5-9B (modelo base) | 9B | no disponible | inferior en OCR tailandes segun la model card | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | total no disponible (MoE, 3B activos segun nombre) | no disponible | por debajo de P220X segun la model card | no disponible en la informacion | Hugging Face |
| OpenThai 2.0 27B | 27B | no disponible | por debajo de P220X segun la model card | no disponible en la informacion | no disponible en la informacion |
| Typhoon OCR 2 | 2B (Typhoon OCR 2) / 7B (Typhoon OCR) | no disponible | por debajo de P220X segun la model card | no disponible en la informacion | no disponible en la informacion |

Las cifras de modelos cerrados se obtuvieron mediante su API con las mismas imagenes, prompts y codigo de puntuacion; GPT-6.1 Sol se ejecuto con razonamiento en nivel bajo y el resto con razonamiento desactivado, segun la model card.

## Limitaciones y advertencias

- El modelo esta especializado en tailandes e ingles; el rendimiento en otros idiomas no esta documentado.
- Solo se evalua sin modo de razonamiento; los pesos y la plantilla de chat asumen thinking desactivado, por lo que activarlo podria degradar el resultado.
- Las metricas de precision se aportan en BF16; para esta variante W4A16 el autor no publica las cifras completas de las pruebas de cuantizacion, aunque indica que todas las versiones se probaron en los conjuntos de test completos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Como cualquier modelo generativo puede alucinar contenido no presente en el documento; se recomienda temperatura 0 y el prompt de transcripcion literal para tareas de extraccion, sin resumen ni interpretacion.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de numero sin verificar.
- No se publican datos de sesgos, latencia, throughput ni del numero de tokens de entrenamiento.
- En ThaiOCRBench, 15 de los 2.808 elementos fueron filtrados por la API de GPT-6 Luna y puntuados con 0; no afecta directamente a P220X pero condiciona la comparativa.

## Enlaces

- Hugging Face (W4A16): https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-W4A16
- Modelo base BF16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-FP8
- Variante NVFP4: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-GGUF
- Coleccion P220-ThaiOCR: https://huggingface.co/collections/PorsukR/p220-thaiocr
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Endpoint FriendliAI: https://friendli.ai/models/PorsukR/P220X-ThaiOCR-9B-W4A16
- Ficha en LLM Explorer: https://llm-explorer.com/model/PorsukR%2FP220X-ThaiOCR-9B,2SnymKG7L2eH0OuqsG3DrU
- Estadisticas en OpenModelStats: https://openmodelstats.com/models/porsukr/p220-thaiocr-9b-gguf
