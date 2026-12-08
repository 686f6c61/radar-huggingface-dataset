# PorsukR/P220-ThaiOCR-9B-W4A16

## Resumen

P220-ThaiOCR-9B-W4A16 es la variante cuantizada a INT4 (weight-only, GPTQ W4A16 en formato compressed-tensors) de P220-ThaiOCR-9B, un modelo de vision-lenguaje de 9.400 millones de parametros especializado en documentos tailandeses. Lo desarrolla Porsuk Rungarunsrisuk y parte de Qwen/Qwen3.5-9B (Apache-2.0), afinado con LoRA y fusionado posteriormente. Resuelve un problema muy concreto: la transcripcion y comprension de documentos en tailandes (texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos) sin reglas por plantilla, devolviendo texto plano, Markdown o tablas HTML y respondiendo preguntas sobre el documento.

La version v1.1 (24 de noviembre de 2026) reentrena los pesos con un dataset mejorado y una receta de entrenamiento actualizada. Segun la model card, mejora la tarea de manuscrito de ThaiOCRBench de 0,475 a 0,546 y la media de 13 tareas de 0,674 a 0,696, reduce el CER de manuscrito (iapp) del 24,4 % al 16,8 % y el CER de texto impreso (ocr_th) del 1,35 % al 0,72 %.

Esta variante W4A16 esta pensada para vLLM sobre GPUs NVIDIA Ampere: reduce el peso del repositorio a 9,1 GB frente al BF16 y mantiene la calidad de OCR tailandes gracias a una calibracion realizada sobre texto OCR tailandes. Es relevante ahora porque, segun el autor, supera a todos los modelos abiertos probados en ThaiOCRBench (incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B) y a GPT-6 Luna, y supera a GPT-6.1 Sol en la media de las cinco tareas de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B, tag `qwen3_5`), cuantizacion weight-only GPTQ W4A16 en formato compressed-tensors |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de servicio con `--max-model-len 32768`; no se documenta un maximo distinto) |
| Tipos de cuantizacion | Esta variante: INT4 weight-only (W4A16). La familia incluye BF16, FP8, NVFP4 y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors / GPTQ W4A16); el repositorio ocupa 9,1 GB |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-9B, un transformer denso de 9B parametros con torre de vision para entrada image-text-to-text. El ajuste se realizo con LoRA sobre el modelo base y los adaptadores se fusionaron en los pesos finales, de modo que la inferencia no requiere cargar adaptadores por separado. El modo de razonamiento (thinking) esta desactivado: el modelo se entreno y evaluo sin thinking y la plantilla de chat incluida lo desactiva por defecto.

Los datos de entrenamiento no se detallan en la informacion disponible (no se indica numero de tokens, composicion exacta del dataset ni si hubo RLHF o DPO). La model card si menciona que v1.1 se reentreno con un dataset mejorado y una receta actualizada, y que la cuantizacion se calibro especificamente para preservar la calidad de OCR tailandes: los ficheros GGUF de 4, 3 y 2 bits usan una imatrix construida con texto OCR tailandes, y W4A16 y NVFP4 se calibraron sobre el mismo texto. FP8 y GGUF Q8_0 no requieren calibracion. Cada fichero publicado se probo sobre los conjuntos de validacion completos.

## Capacidades

- Transcripcion OCR de texto impreso y manuscrito en tailandes, con salida en texto plano, Markdown o tablas HTML.
- Comprension de documentos: tablas, formularios, recibos, PDF gubernamentales y escaneos, sin reglas especificas por plantilla.
- Respuesta a preguntas sobre el contenido de un documento (informacion clave, clasificacion, graficos, diagramas).
- Conversion de pagina a JSON estructurado (bloques de texto, encabezados, tablas), segun el prompt de evaluacion descrito.
- Capacidad conversacional multi-turno (tag `conversational`).
- Soporte bilingue tailandes-ingles.
- No dispone de modo thinking (desactivado por diseno).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos gubernamentales tailandeses: el modelo transcribe PDF escaneados y devuelve bloques de texto, encabezados y tablas en JSON, lo que permite indexar el contenido en un buscador o base de datos documental sin definir plantillas por tipo de formulario.
- Extraccion de datos de recibos y facturas: dada una imagen del recibo, se pide la transcripcion completa y se parsea la salida para poblar un sistema de contabilidad; el modelo maneja tablas y numeros sin resumir ni omitir secciones si se usa el prompt recomendado.
- Procesamiento de manuscritos en entornos administrativos: con un CER del 16,8 % en el conjunto iapp, es util para pre-rellenar formularios manuscritos y dejar la revision final a un operador humano.
- Atencion al cliente sobre documentacion: al ser conversacional y bilingue, puede responder preguntas de un usuario sobre el contenido de un documento adjunto (por ejemplo, condiciones de una poliza o datos de un contrato).
- Digitalizacion de patrimonio cultural y prensa historica: la combinacion de OCR impreso (CER del 0,72 % en ocr_th) y manuscrito permite procesar colecciones heterogeneas con un solo modelo.
- Despliegue en infraestructura Ampere existente: al ser W4A16 en compressed-tensors, se sirve con vLLM en GPUs A100 o A10 sin necesidad de hardware Hopper o Blackwell, manteniendo la calidad de OCR calibrada para tailandes.
- Pipeline de ingestion documental con salida estructurada: la conversion pagina-a-JSON permite alimentar sistemas RAG o ETL que necesitan secciones y tablas separadas en lugar de texto corrido.

## Benchmarks y rendimiento

Resultados publicados en la model card para v1.1 (todos los modelos abiertos ejecutados en el mismo hardware y con el mismo codigo de puntuacion; GPT-6.1 Sol con thinking en bajo, el resto sin thinking):

| Benchmark / metrica | P220-ThaiOCR-9B v1.1 | Referencia |
|---|---|---|
| ThaiOCRBench, manuscrito | 0,546 (v1.0: 0,475) | — |
| ThaiOCRBench, media de 13 tareas | 0,696 (v1.0: 0,674) | — |
| ThaiOCRBench, media de transcripcion | 0,662 | GPT-6.1 Sol: 0,652 |
| CER manuscrito (iapp) | 16,8 % (v1.0: 24,4 %) | — |
| CER texto impreso (ocr_th) | 0,72 % (v1.0: 1,35 %) | — |

Afirmaciones cualitativas del autor recogidas en la model card: P220 supera a todos los modelos abiertos probados en ThaiOCRBench, incluidos Qwen3.6-35B-A3B y OpenThai 2.0 27B, y a GPT-6 Luna; tambien supera a GPT-6.1 Sol en manuscrito, reconocimiento de texto, parsing de tablas, parsing de graficos e infografias, en los recortes de openthaigpt y en los tres conjuntos de documentos gubernamentales tailandeses. El fichero GGUF Q2_K (3,9 GB) presenta menor CER que P110-ThaiOCR-4B en BF16 y que la mayoria de modelos probados, incluido GPT-6 Luna. No se proporcionan en la informacion disponible los valores numericos completos por tarea de ThaiOCRBench ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio W4A16 ocupa 9,1 GB; con cache KV para 32.768 tokens de contexto conviene reservar del orden de 16-24 GB en funcion del lote y de la longitud real de las secuencias.
- GPUs recomendadas: NVIDIA Ampere (A100, A10, RTX 3090) para esta variante W4A16; Ada/Hopper (L40S, H100) con la variante FP8; Blackwell con NVFP4.
- GPU de consumo: la variante GGUF Q4_K_M es la adecuada para equipos de consumo; Q3_K_M y Q2_K para menos memoria. El Q2_K ocupa 3,9 GB.
- Despliegue: vLLM (`vllm serve PorsukR/P220-ThaiOCR-9B-W4A16 --max-model-len 32768`, probado con vLLM 0.29.0 y transformers 5.17.0); llama.cpp u Ollama con los ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota practica: el autor recomienda `max_tokens=4096` y `temperature=0`, con `enable_thinking: False` en `chat_template_kwargs`, para evitar repeticiones desbocadas en paginas muy densas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| P220-ThaiOCR-9B-W4A16 | 9,4B | 32.768 | Apache-2.0 | Mejor media de transcripcion en ThaiOCRBench que GPT-6.1 Sol (0,662 vs 0,652) segun el autor |
| Qwen3.5-9B (modelo base) | 9B | no disponible | Apache-2.0 | Modelo generalista sin fine-tuning especifico de OCR tailandes |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | no disponible | Superado por P220 en ThaiOCRBench segun el autor |
| OpenThai 2.0 27B | 27B | no disponible | no disponible | Superado por P220 en ThaiOCRBench segun el autor |
| Typhoon OCR 7B | 7B | no disponible | no disponible | Entrenado para su propio prompt fijo; sus filas CER usan prompt y muestreo oficiales |
| P110-ThaiOCR-4B | 4B | no disponible | no disponible | Generacion anterior del mismo autor; superado incluso por el GGUF Q2_K de P220 |

## Limitaciones y advertencias

- Solo cubre tailandes e ingles; el rendimiento en otros idiomas no esta documentado.
- El modo thinking esta desactivado por diseno; no debe esperarse razonamiento extendido.
- Riesgo de repeticiones desbocadas en paginas muy densas si no se limita `max_tokens` (el autor sugiere 4096).
- El CER de manuscrito, aunque mejorado, sigue en el 16,8 %: no es apto para transcripcion automatica sin revision en contextos de alta exigencia.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de los conjuntos tailandeses citados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento, no detallados.
- Los benchmarks comparativos con GPT-6.1 Sol y GPT-6 Luna proceden del propio autor; no hay replicacion independiente en la informacion disponible.
- En la evaluacion de ThaiOCRBench, 15 de los 2.808 items fueron filtrados por la API de Luna y puntuados como 0, lo que afecta a la comparacion con ese modelo.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-W4A16
- Modelo base BF16: https://huggingface.co/PorsukR/P220-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-FP8
- Variante NVFP4: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P220-ThaiOCR-9B-GGUF
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.5-9B
- ThaiOCRBench: https://huggingface.co/datasets/ (referencia incompleta en la informacion disponible; el enlace aparece truncado en la model card)
