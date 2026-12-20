# PorsukR/P120-ThaiOCR-4B-W4A16

## Resumen

P120-ThaiOCR-4B-W4A16 es la variante cuantizada en INT4 weight-only (W4A16, formato compressed-tensors con GPTQ) del modelo P120-ThaiOCR-4B, un modelo vision-lenguaje de 4.000 millones de parametros desarrollado por Porsuk Rungarunsrisuk para OCR y comprension de documentos tailandeses. Parte del modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0) y esta especializado en texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos, con salida en texto plano, Markdown o tablas HTML, y capacidad de responder preguntas sobre el documento sin reglas por plantilla.

La relevancia de esta variante concreta es que reduce el peso del modelo (el repo ocupa 4,0 GB, y la variante GGUF Q4_K_M equivalente se situa en 3,4 GB) manteniendo la precision en tareas de OCR en tailandes, lo que permite desplegarlo en GPU Ampere con vLLM y en hardware mas modesto mediante las variantes GGUF. El autor reporta que el modelo supera en tareas globales de OCR a modelos abiertos de mayor tamano como P220-ThaiOCR-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2, y que en cinco tareas de transcripcion su media supera a GPT-6.1 Sol.

El modelo esta entrenado y evaluado sin modo thinking (el chat template incluido lo desactiva por defecto) y soporta tailandes e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3.5-4B (tag `qwen3_5`); detalles internos de la arquitectura no disponibles |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 (INT4 weight-only, GPTQ, compressed-tensors); el proyecto ofrece ademas BF16, FP8, NVFP4 y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); variantes GGUF disponibles en otro repo |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje construido sobre Qwen/Qwen3.5-4B, orientado a la tarea image-text-to-text. La model card no detalla la arquitectura interna del backbone (tipo de atencion, codificador visual, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento sigue la receta "Read -> Reject -> Reward": un ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, seguido de un paso de "UL against near-miss misreadings" (aprendizaje con lecturas erroneas cercanas al acierto) y finalmente aprendizaje por refuerzo con GRPO, con fusion de pesos al final. Esta variante W4A16 se genero a partir de los pesos BF16 mediante cuantizacion GPTQ calibrada con texto de OCR en tailandes, con el objetivo explicito de preservar la calidad de OCR. El autor indica que todos los archivos cuantizados se evaluaron sobre los conjuntos de test completos.

## Capacidades

- Transcripcion OCR de texto impreso y manuscrito en tailandes (y soporte de ingles).
- Conversion de paginas a texto plano, Markdown o tablas HTML.
- Comprension de documentos: tablas, formularios, recibos, PDF gubernamentales y escaneos.
- Respuesta a preguntas sobre el documento: extraccion de informacion clave, clasificacion, graficos y diagramas.
- Funcionamiento sin reglas por plantilla: el modelo generaliza a formatos no vistos.
- Salida conversacional mediante chat template compatible con la API de OpenAI (vLLM).
- Modo thinking: desactivado por defecto y no entrenado con thinking; el chat template lo desactiva.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos gubernamentales tailandeses: el modelo convierte PDF y escaneos en texto estructurado o JSON (bloques de texto, encabezados, tablas) con el prompt page-to-JSON descrito por el autor, evitando reglas por plantilla.
- Procesamiento de formularios y recibos: extraccion de campos y tablas a Markdown/HTML para su ingestion en sistemas de gestion documental, gracias a la comprension de tablas y formularios.
- Lectura de manuscritos en tailandes: el autor reporta una mejora del 79% en errores de caracter en manuscritos respecto a P110-ThaiOCR-4B, lo que lo hace adecuado para archivos historicos o notas manuales.
- Preguntas y respuestas sobre documentos: clasificacion y extraccion de informacion clave (por ejemplo, datos de un contrato o de un grafico) directamente sobre la imagen de la pagina.
- Despliegue en produccion con vLLM: la variante W4A16 esta pensada para GPU Ampere y se sirve con `vllm serve PorsukR/P120-ThaiOCR-4B-W4A16 --max-model-len 32768`, exponiendo una API compatible con OpenAI para integrarla en pipelines existentes.
- Procesamiento en CPU, Mac u Ollama: mediante la variante GGUF Q4_K_M (3,4 GB) del mismo modelo, con un coste por imagen de aproximadamente 0,13 s en llama.cpp segun el autor, adecuado para entornos sin GPU.
- Automatizacion de back-office con gran volumen de paginas: al necesitar menos memoria que alternativas de 9B y no requerir ampliacion de imagen (a diferencia de Typhoon OCR 2 2B), reduce el coste por pagina en lotes grandes.

## Benchmarks y rendimiento

La model card incluye resultados comparativos, aunque la tabla completa de metricas por tarea no aparece en la informacion proporcionada. Los datos disponibles son:

| Dato | Valor |
|---|---|
| Posicion general en OCR | Por encima de P220-ThaiOCR-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 (segun el autor) |
| Media en 5 tareas de transcripcion | Por encima de GPT-6.1 Sol (segun el autor) |
| Mejora vs P110-ThaiOCR-4B (manuscrito) | 79% menos errores de caracter |
| Mejora vs P110-ThaiOCR-4B (texto impreso) | 76% menos errores de caracter |
| Mejora vs P110-ThaiOCR-4B (test openthaigpt) | 84% menos errores de caracter |
| Mejora vs P110-ThaiOCR-4B (ThaiOCRBench) | 24% mas de media |
| CER en openthaigpt/thai-ocr-evaluation (Q4_K_M) | 1,07% frente a 3,33% de Typhoon OCR 2 2B a precision completa |
| Tiempo por imagen (Q4_K_M, llama.cpp) | 0,13 s frente a 0,26 s de Typhoon OCR 2 2B |

Nota metodologica del autor: los modelos abiertos se ejecutaron en el mismo hardware y con el mismo codigo de evaluacion; GPT-6.1 Sol y GPT-6 Luna se llamaron por API. En ThaiOCRBench se filtraron 15 de 2.808 items por la API de Luna y se puntuaron como 0. No se dispone de la tabla numerica completa por tarea en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para esta variante W4A16: el repo ocupa 4,0 GB, por lo que la inferencia requiere aproximadamente 4-5 GB de VRAM mas el overhead de vLLM (KV cache segun longitud de contexto; con 32.768 tokens el consumo adicional puede ser considerable).
- GPU recomendadas por el autor: NVIDIA Ampere para W4A16; NVIDIA Ada/Hopper para la variante FP8; NVIDIA Blackwell para NVFP4.
- GPU de consumo: cabe en GPU consumer con 8 GB o mas de VRAM en la variante W4A16; para equipos con menos memoria, la variante GGUF Q3_K_M o Q2_K reduce el peso por debajo de 3,4 GB.
- Opciones de despliegue: vLLM (probado con vLLM 0.33.0 y transformers 5.17.0) para W4A16/FP8/NVFP4; llama.cpp y Ollama para las variantes GGUF.
- Latencia y throughput: el autor reporta 0,13 s por imagen con GGUF Q4_K_M en llama.cpp sobre el conjunto openthaigpt/thai-ocr-evaluation; no se proporcionan cifras de throughput para W4A16 en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P120-ThaiOCR-4B-W4A16 | 4B | 32.768 | Superior a P220-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 segun el autor | Apache-2.0 | Hugging Face (esta variante y BF16/FP8/NVFP4/GGUF) |
| P220-ThaiOCR-9B | 9B | No disponible | Inferior a P120 en tareas globales de OCR, segun el autor | No disponible | Hugging Face (PorsukR) |
| Typhoon OCR 2 2B | 2B | No disponible | CER 3,33% en openthaigpt frente a 1,07% de P120 Q4_K_M; requiere ampliar imagen | No disponible | No disponible |
| Qwen3.5-4B (modelo base) | 4B | No disponible | Inferior en OCR tailandes tras el ajuste fino | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor advierte explicitamente contra resumir, omitir o anadir explicaciones en el prompt de transcripcion, lo que sugiere que el modelo puede desviarse del texto original si no se le instruye con precision; el prompt recomendado incluye prohibiciones explicitas de resumir y de anadir comentarios.
- Limitaciones de idioma: solo tailandes e ingles; no hay soporte declarado para otros idiomas.
- Modo thinking: no entrenado con thinking y desactivado por defecto; no debe esperarse razonamiento extendido.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-4B tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats de produccion: la cuantizacion W4A16 es weight-only (activaciones en 16 bits), pensada para vLLM; para CPU/Mac/Ollama debe usarse la variante GGUF. El recuento de parametros no esta verificado y el modelo tiene pocas descargas (8) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La evaluacion la realiza el propio autor; los resultados frente a modelos cerrados (GPT-6.1 Sol con thinking en nivel bajo) no son replicables de forma independiente.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/PorsukR/P120-ThaiOCR-4B-W4A16
- Modelo base BF16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Variante FP8: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-FP8
- Variante NVFP4: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion Thai OCR: https://huggingface.co/datasets/openthaigpt/thai-ocr-evaluation
