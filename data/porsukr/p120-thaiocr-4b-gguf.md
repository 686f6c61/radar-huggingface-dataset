# PorsukR/P120-ThaiOCR-4B-GGUF

## Resumen

P120-ThaiOCR-4B-GGUF es la distribucion cuantizada en formato GGUF de P120-ThaiOCR-4B, un modelo vision-lenguaje de 4.326 millones de parametros desarrollado por Porsuk Rungarunsrisuk para OCR y comprension de documentos tailandeses. El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y se ha afinado para transcribir texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos, devolviendo texto plano, Markdown o tablas HTML, ademas de responder preguntas sobre el contenido del documento sin necesidad de reglas por plantilla.

La relevancia de esta version GGUF reside en que permite ejecutar el modelo en llama.cpp y Ollama, con ficheros desde Q4_K_M (3,4 GB) hasta Q2_K, manteniendo una precision superior a la de P220-ThaiOCR-9B en BF16 completo tanto en manuscrito como en texto impreso. Segun la model card, el Q4_K_M de 3,4 GB es aproximadamente la mitad del tamano del Q4_K_M de P220-ThaiOCR-9B (6,7 GB). Ademas, frente a Typhoon OCR 2 2B no requiere un paso de ampliacion de imagen, por lo que tarda aproximadamente la mitad por imagen en el conjunto de evaluacion publico openthaigpt/thai-ocr-evaluation (0,13 s frente a 0,26 s, ambos Q4_K_M en llama.cpp).

El modelo esta pensado para idiomas tailandes e ingles, con licencia Apache-2.0, y se distribuye junto a un codificador visual separado (`mmproj`) necesario para procesar imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en Qwen/Qwen3.5-4B |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada con `-c 32768`) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K; variantes adicionales del modelo base en FP8, W4A16 y NVFP4 |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); el modelo base tambien en safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje derivado de Qwen/Qwen3.5-4B, con un codificador visual que se distribuye como fichero `mmproj-P120-ThaiOCR-4B-*.gguf` (en F16 o Q8_0) y que debe acompanar al modelo principal para procesar imagenes. El pipeline declarado en el Hub es `image-text-to-text`, y el modelo se ha entrenado y evaluado con el modo de razonamiento desactivado (thinking off).

El entrenamiento sigue una receta denominada "Read -> Reject -> Reward": ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, seguido de UL frente a lecturas erroneas cercanas (near-miss misreadings) y finalmente aprendizaje por refuerzo con GRPO, con fusion posterior de los pesos. Las cuantizaciones de 4, 3 y 2 bits en GGUF emplean una imatrix construida a partir de texto OCR tailandes para preservar la precision en cada tamano; W4A16 y NVFP4 se calibraron con el mismo texto, mientras que FP8 y GGUF Q8_0 no requieren calibracion. No se indica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Transcripcion OCR de texto impreso y manuscrito en tailandes, con salida en texto plano, Markdown o tablas HTML.
- Comprension de documentos: tablas, formularios, recibos, PDF gubernamentales, escaneos, graficos y diagramas.
- Respuesta a preguntas sobre el contenido de un documento (extraccion de informacion clave y clasificacion) sin reglas por plantilla.
- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Procesamiento de imagenes mediante el codificador visual `mmproj`.
- Capacidad multilingue limitada a tailandes e ingles.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- Modo de razonamiento (thinking) desactivado por defecto en entrenamiento y evaluacion; llama.cpp y Ollama lo activan salvo indicacion contraria, por lo que debe desactivarse explicitamente.

## Casos de uso

- Digitalizacion masiva de archivos gubernamentales tailandeses: el modelo transcribe PDF y escaneos a texto plano o Markdown conservando numeros, tablas y encabezados, lo que permite indexar el contenido en un buscador o pipeline de archivo sin reglas por plantilla.
- Extraccion de datos de recibos y facturas: a partir de la imagen de un recibo, el modelo devuelve el texto completo o una tabla HTML con los importes y campos relevantes, util para alimentar sistemas contables.
- Lectura de formularios manuscritos: la model card destaca una mejora del 79 % en errores de caracter en manuscrito respecto a P110-ThaiOCR-4B, lo que lo hace adecuado para formularios rellenados a mano en papel.
- Clasificacion y preguntas sobre documentos: el modelo responde preguntas sobre informacion clave o clasifica un documento a partir de su imagen, sin necesidad de plantillas especificas.
- Procesamiento en local o en CPU: al distribuirse en GGUF, puede ejecutarse con Ollama o llama.cpp en portatiles, Mac o servidores sin GPU; en CPU de servidor, una linea de texto impreso tarda aproximadamente 1,9 s con Q4_K_M.
- Integracion en pipelines de atencion al ciudadano: dado su contexto de 32.768 tokens y su capacidad conversacional, puede gestionar consultas sobre documentos escaneados en entornos con recursos limitados.
- Despliegue en GPU de consumo: el Q4_K_M de 3,4 GB cabe en GPU de consumo, lo que permite servir OCR en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos disponibles en la model card son comparativos y parciales; no se incluye la tabla completa de resultados en la informacion proporcionada.

| Metrica | P120-ThaiOCR-4B (Q4_K_M) | Referencia |
|---|---|---|
| Tamano del fichero Q4_K_M | 3,4 GB | P220-ThaiOCR-9B Q4_K_M: 6,7 GB |
| Tiempo por imagen (openthaigpt/thai-ocr-evaluation, llama.cpp) | 0,13 s | Typhoon OCR 2 2B: 0,26 s |
| CER en openthaigpt/thai-ocr-evaluation (precision completa) | 1,07 % | Typhoon OCR 2 2B: 3,33 % |
| CER manuscrito / impreso con mmproj F16 y Q4_K_M | 7,79 % / 0,56 % | mmproj Q8_0: 7,82 % / 0,57 % |
| Mejora frente a P110-ThaiOCR-4B | 79 % menos errores en manuscrito, 76 % en impreso, 84 % en openthaigpt, +24 % en ThaiOCRBench | P110-ThaiOCR-4B |
| Tiempo en CPU de servidor (linea de texto impreso, Q4_K_M) | ~1,9 s | P220-ThaiOCR-9B Q4_K_M: 2,9 s |

La model card afirma que P120-ThaiOCR-4B supera a P220-ThaiOCR-9B y a otros modelos abiertos probados (Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2) en tareas globales de OCR, y que en las cinco tareas de transcripcion su media supera a GPT-6.1 Sol. No se dispone de la tabla numerica completa en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el Q4_K_M ocupa 3,4 GB de pesos; con el codificador visual `mmproj` (F16 o Q8_0) y la cache de contexto de 32.768 tokens, el consumo total es mayor, aunque no se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas segun la model card: NVIDIA Blackwell para NVFP4, NVIDIA Ada/Hopper para FP8, NVIDIA Ampere para W4A16; para GGUF se indica CPU, Mac u Ollama, con Q4_K_M como opcion recomendada y Q3_K_M o Q2_K si se necesita menos memoria.
- GPU de consumo: el Q4_K_M de 3,4 GB cabe en GPU de consumo, aunque la model card no especifica modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--image-min-tokens 64`), Ollama (`ollama run hf.co/PorsukR/P120-ThaiOCR-4B-GGUF:Q4_K_M --think=false`), y para el modelo base en BF16/FP8/W4A16/NVFP4 se indica transformers y vLLM.
- Latencia y throughput: 0,13 s por imagen en el conjunto de evaluacion con Q4_K_M en llama.cpp; en CPU de servidor, aproximadamente 1,9 s por linea de texto impreso con Q4_K_M. En CPU se recomienda `-np 1`.
- Probado con llama.cpp b11913 (build CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P120-ThaiOCR-4B-GGUF | 4.326 M | 32.768 | CER 1,07 % en openthaigpt; supera a P220-ThaiOCR-9B en manuscrito e impreso | Apache-2.0 | GGUF, BF16, FP8, W4A16, NVFP4 |
| P220-ThaiOCR-9B | no disponible | no disponible | Inferior a P120 en manuscrito e impreso segun la model card | no disponible | Q4_K_M de 6,7 GB |
| P110-ThaiOCR-4B | 4B | no disponible | 79 % mas errores en manuscrito y 76 % en impreso frente a P120 | no disponible | no disponible |
| Typhoon OCR 2 2B | 2B | no disponible | CER 3,33 % en openthaigpt; 0,26 s por imagen | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | Por debajo de P120 en tareas globales de OCR segun la model card | no disponible | no disponible |
| OpenThai 2.0 27B | 27B | no disponible | Por debajo de P120 en tareas globales de OCR segun la model card | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en tailandes e ingles; no se indica soporte para otros idiomas.
- El modo de razonamiento (thinking) debe desactivarse explicitamente en llama.cpp (`--chat-template-kwargs '{"enable_thinking": false}'`) y en Ollama (`--think=false`), ya que ambas herramientas lo activan por defecto y el modelo se entreno y evaluo sin el.
- Las cuantizaciones Q2_K y Q3_K_M reducen la calidad; la model card advierte que en Q2_K la calidad cae.
- El fichero `mmproj` es obligatorio para procesar imagenes; sin el, el modelo no puede leer documentos.
- Riesgo de alucinacion en la respuesta a preguntas sobre documentos: no se proporcionan datos especificos sobre tasas de alucinacion en la informacion disponible.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tambien es Apache-2.0, por lo que no se identifican restricciones adicionales en la informacion disponible.
- El repositorio ocupa 21,4 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- En CPU se recomienda `-np 1`; no se indican cifras de throughput para configuraciones multi-hilo o multi-GPU.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/PorsukR/P120-ThaiOCR-4B-GGUF
- Modelo base BF16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Variante FP8: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-NVFP4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion: openthaigpt/thai-ocr-evaluation (referenciado en la model card; no se proporciona URL directa)
