# PorsukR/P120-ThaiOCR-4B

## Resumen

P120-ThaiOCR-4B es un modelo de vision-lenguaje de 4B de parametros, ajustado a partir de Qwen/Qwen3.5-4B (Apache-2.0), desarrollado por Porsuk Rungarunsrisuk y publicado bajo el identificador PorsukR/P120-ThaiOCR-4B. Su tarea principal es el OCR y la comprension de documentos en tailandes: texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos. Convierte paginas en texto plano, Markdown o tablas HTML, y responde preguntas sobre el documento (informacion clave, clasificacion, graficos, diagramas) sin reglas por plantilla.

El modelo se entrena con una receta propia denominada Read -> Reject -> Reward: ajuste fino multi-etapa con LoRA sobre capas seleccionadas, unlearning contra lecturas erroneas cercanas y, despues, aprendizaje por refuerzo con GRPO, con fusion final de pesos. Segun la model card, supera al modelo P220-ThaiOCR-9B y a otros modelos abiertos probados (Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2) en tareas globales de OCR, y en promedio de las cinco tareas de transcripcion queda por encima de GPT-6.1 Sol.

Es relevante ahora porque ofrece precision de OCR tailandes en un tamano de 4B que cabe en GPU de consumo y en CPU via GGUF, con variantes cuantizadas (FP8, W4A16, NVFP4, GGUF de 2 a 8 bits) calibradas especificamente con texto OCR tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3.5-4B (image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16, FP8, INT4 weight-only (W4A16), NVFP4, GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16/FP8/W4A16/NVFP4), GGUF |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Libreria | transformers (probado con transformers 5.17.0 y vLLM 0.33.0) |
| Tamano del repo | 9,3 GB |
| Modo thinking | Desactivado por defecto (plantilla de chat incluida) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-4B, un modelo multimodal de tipo vision-lenguaje que procesa imagenes y texto y genera texto. No se detalla en la informacion disponible la arquitectura interna exacta (tipo de vision encoder, atencion, etc.) mas alla de la familia Qwen3.5. El pipeline declarado es `image-text-to-text`.

El entrenamiento sigue la receta Read -> Reject -> Reward: ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, seguido de una fase de unlearning (UL) contra lecturas erroneas proximas (near-miss misreadings) y, finalmente, aprendizaje por refuerzo con GRPO, tras lo cual se fusionan los pesos. El modelo se entreno y evaluo sin modo thinking, y la plantilla de chat incluida lo desactiva por defecto. Las cuantizaciones (4, 3 y 2 bits GGUF, W4A16 y NVFP4) se calibraron con un imatrix/calibracion construidos a partir de texto OCR tailandes, con el objetivo de preservar la calidad de OCR en tailandes.

## Capacidades

- Transcripcion OCR de texto impreso y manuscrito en tailandes, con salida en texto plano, Markdown o tablas HTML.
- Comprension de documentos: tablas, formularios, recibos, PDF gubernamentales y escaneos.
- Respuesta a preguntas sobre el documento: extraccion de informacion clave, clasificacion, interpretacion de graficos y diagramas.
- Generacion de salida estructurada tipo pagina-a-JSON (bloques de texto, encabezados, tablas), con fallback a transcripcion plana si el JSON no es valido.
- Capacidades conversacionales multi-turno (tag `conversational`).
- Multilingue limitado a tailandes e ingles.
- Modo thinking desactivado por defecto (no se recomienda activarlo; el modelo se entreno y evaluo sin el).
- Compatible con endpoints tipo OpenAI via vLLM (`endpoints_compatible`).

## Casos de uso

- Digitalizacion masiva de archivos gubernamentales tailandeses: convertir PDF escaneados y formularios en texto o JSON estructurado, aprovechando la ventana de 32.768 tokens para paginas densas y la salida en bloques de texto, encabezados y tablas.
- Procesamiento de recibos y facturas: extraer importes, fechas y lineas de detalle a partir de imagenes de recibos, con el prompt de transcripcion completa y temperatura 0 para reproducibilidad.
- Lectura de manuscritos: transcripcion de notas y documentos escritos a mano en tailandes, donde la model card reporta un 79% menos de errores de caracter que P110-ThaiOCR-4B.
- Clasificacion y enrutado documental: usar el modelo para clasificar documentos y responder preguntas sobre su contenido (tipo de documento, informacion clave) en un pipeline de gestion documental.
- Extraccion de tablas a HTML/Markdown: convertir tablas de informes y balances en tablas estructuradas para su carga en bases de datos o hojas de calculo.
- Despliegue en CPU/Mac/Ollama: usar la variante GGUF Q4_K_M (3,4 GB) para OCR en local sin GPU, con un coste de ~0,13 s por imagen en el conjunto de prueba publico openthaigpt/thai-ocr-evaluation (frente a 0,26 s de Typhoon OCR 2 2B, ambos Q4_K_M en llama.cpp).
- Servicio de OCR via API compatible con OpenAI: desplegar con `vllm serve PorsukR/P120-ThaiOCR-4B --max-model-len 32768` y consumir desde cliente OpenAI con imagenes en base64.

## Benchmarks y rendimiento

La model card indica que el modelo supera al 9B P220-ThaiOCR-9B y a otros modelos abiertos probados (Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2) en tareas globales de OCR, y que en el promedio de las cinco tareas de transcripcion queda por encima de GPT-6.1 Sol. Tambien reporta mejoras frente a P110-ThaiOCR-4B: 79% menos errores de caracter en manuscrito, 76% menos en texto impreso, 84% menos en el conjunto de prueba openthaigpt y un 24% mas en el promedio de ThaiOCRBench.

Datos concretos disponibles en la informacion proporcionada:

| Metrica | P120-ThaiOCR-4B | Referencia |
|---|---|---|
| CER en openthaigpt/thai-ocr-evaluation (Q4_K_M, llama.cpp) | 1,07% | Typhoon OCR 2 2B: 3,33% (precision completa) |
| Tiempo por imagen (Q4_K_M, llama.cpp) | 0,13 s | Typhoon OCR 2 2B: 0,26 s |
| Tamano Q4_K_M | 3,4 GB | P220-ThaiOCR-9B Q4_K_M: 6,7 GB |

No se han publicado en la informacion disponible las tablas completas de resultados por tarea (MMLU, HumanEval, GSM8K u otros) ni los valores numericos de ThaiOCRBench; solo se indican comparaciones relativas.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 de ~4,66B parametros requiere aproximadamente 9-10 GB de VRAM; FP8 ~5-6 GB; W4A16 y NVFP4 ~3-4 GB; GGUF Q4_K_M 3,4 GB en disco (mas overhead de contexto).
- GPU recomendadas segun la model card: NVIDIA Blackwell para NVFP4; NVIDIA Ada/Hopper para FP8; NVIDIA Ampere para W4A16; CPU, Mac u Ollama para GGUF.
- Cabe en GPU de consumo: si, con cuantizacion (Q4_K_M de 3,4 GB, Q3_K_M/Q2_K para menos memoria); en BF16 requiere GPU de gama alta o workstation.
- Opciones de despliegue: vLLM (probado con 0.33.0, `vllm serve ... --max-model-len 32768`), transformers (5.17.0), llama.cpp y Ollama via GGUF.
- Latencia y throughput: ~0,13 s por imagen con Q4_K_M en llama.cpp sobre el conjunto openthaigpt/thai-ocr-evaluation (dato de la model card); no se dispone de throughput agregado ni de latencia en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR tailandes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P120-ThaiOCR-4B | ~4,66B | 32.768 | Mejor que P220-9B y otros abiertos probados; CER 1,07% en openthaigpt (Q4_K_M) | Apache-2.0 | HF: BF16, FP8, W4A16, NVFP4, GGUF |
| P220-ThaiOCR-9B | ~9B | no disponible | Inferior a P120 en manuscrito e impreso segun la model card | no disponible | HF (Q4_K_M 6,7 GB) |
| P110-ThaiOCR-4B | ~4B | no disponible | Inferior: +79% errores en manuscrito, +76% en impreso frente a P120 | no disponible | HF |
| Typhoon OCR 2 2B | ~2B | no disponible | CER 3,33% en openthaigpt; 0,26 s/imagen (Q4_K_M) | no disponible | HF |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo base; P120 se ajusta a partir de el | Apache-2.0 | HF |

Otros modelos mencionados como comparados en la model card: Qwen3.6-35B-A3B, OpenThai 2.0 27B, GPT-6.1 Sol y GPT-6 Luna (cerrados, via API).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo, puede omitir o inventar contenido; la model card recomienda el prompt de transcripcion literal ("hasta completar y fiel al original, sin resumir, sin omitir, sin anadir explicaciones") para reducir este riesgo.
- Limitaciones de idioma: solo tailandes e ingles; no hay soporte declarado para otros idiomas.
- Modo thinking: el modelo se entreno y evaluo sin thinking; activarlo puede degradar la calidad. La plantilla de chat lo desactiva por defecto.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y avisos de licencia; el modelo base Qwen/Qwen3.5-4B tambien es Apache-2.0.
- Caveats de produccion: el autor recomienda `temperature=0` y `enable_thinking=False`; la salida JSON de pagina-a-JSON puede ser invalida y requiere fallback a transcripcion plana; las cuantizaciones de 4, 3 y 2 bits se calibraron con texto OCR tailandes, por lo que su calidad fuera de ese dominio no esta garantizada.
- El modelo tiene muy pocas descargas (7) y 0 likes en el momento de la consulta; se trata de un lanzamiento reciente (creado el 2026-12-19) sin validacion independiente amplia.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Variante FP8: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion openthaigpt/thai-ocr-evaluation: no disponible como enlace directo en la informacion proporcionada (referenciado como openthaigpt/thai-ocr-evaluation)
