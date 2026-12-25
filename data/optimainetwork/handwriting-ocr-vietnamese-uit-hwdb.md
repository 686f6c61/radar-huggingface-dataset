# optimainetwork/handwriting-ocr-vietnamese-uit-hwdb

## Resumen
Se trata de una colección de checkpoints de modelos visión-lenguaje de pequeño tamaño ajustados por fin para reconocimiento de escritura manuscrita en vietnamita sobre el conjunto de datos UIT-HWDB. El autor, optimainetwork, libera pesos derivados de dos familias base: PaddleOCR-VL-1.6 y Qwen3-VL-2B-Instruct, cubriendo tanto ajuste completo como un adaptador LoRA. Todos los checkpoints están orientados a la tarea de transcripción de líneas individuales de texto manuscrito, con prompts específicos para cada base. El repositorio, de 0,1 GB, no incluye imágenes ni transcripciones de entrenamiento. La relevancia actual reside en que el OCR de escritura manuscrita vietnamita con libertad de estilo es un problema poco cubierto por los modelos comerciales, y esta colección permite reproducir experimentos con múltiples semillas e integrarse en pipelines de `transformers`. La licencia es de solo uso en investigación, por lo que no apto para producción comercial sin autorización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | visión-lenguaje (VLM) con encoder de imagen; base PaddleOCR-VL-1.6 y Qwen3-VL-2B-Instruct |
| Parametros totales | no disponible (base Qwen3-VL-2B: ~2B; PaddleOCR-VL-1.6: no disponible) |
| Parametros activos | no disponible (no se indica si la base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | research-use-only (uso no comercial, investigación) |
| Formato de pesos | safetensors (con `model.safetensors` por carpeta; LoRA con `peft`) |

## Arquitectura y entrenamiento
Los checkpoints son modelos visión-lenguaje ajustados por fin sobre capacidades de lectura de imagen. Se ofrecen cinco variantes de ajuste completo y un adaptador LoRA: tres semillas de PaddleOCR-VL-1.6 (`paddleocr-vl-1.6-seed0/1/2`), dos semillas de Qwen3-VL-2B-Instruct (`qwen3-vl-2b-seed0/1`) y un LoRA sobre Qwen3-VL-2B-Instruct (`qwen3-vl-2b-lora-seed0`). El entrenamiento se realizó con `transformers 5.20.2` y sin datos de imágenes o transcripciones publicadas.

Los prompts de entrenamiento son específicos: `OCR:` para PaddleOCR-VL y `Transcribe the handwritten text in this image exactly as written. Output only the transcription, with no explanation.` para Qwen3-VL. No se documentan composición del dataset, número de tokens de entrenamiento ni técnicas de RLHF/DPO. El conjunto UIT-HWDB deriva de HANDS-VNOnDB del Laboratorio Nakagawa (Universidad de Agricultura y Tecnología de Tokio).

## Capacidades
- Reconocimiento de texto manuscrito en vietnamita a partir de imágenes de una sola línea.
- Transcripción exacta con instrucción de salida sin explicaciones (prompt específico de Qwen3-VL).
- Procesamiento multimodal imagen-texto mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Uso de checkpoints base con distintos esquemas de ajuste (completo y LoRA), lo que permite comparar robustez por semillas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modos de pensamiento.

## Casos de uso
- Digitalización de formularios manuscritos vietnamitas: fragmentar cada línea, enviar la imagen al VLM con el prompt de transcripción y ensamblar el resultado; adecuado por el dominio específico del ajuste.
- Creación de datasets etiquetados para OCR vietnamita: usar los checkpoints para preanotar líneas y revisión humana, acortando el tiempo de etiquetado.
- Validación de modelos OCR en investigación: las múltiples semillas permiten medir varianza y reproducibilidad frente a baselines.
- Integración en demos de extracción de texto en aplicaciones educativas o de archivo, usando el adaptador LoRA con `peft` para menor huella de almacenamiento.
- Evaluación de sesgo y robustez por estilo de escritura en entornos de solo investigación, comparando PaddleOCR-VL y Qwen3-VL-2B.
- Prototipos de corrección ortográfica posterior: la transcripción exacta sirve de entrada a modelos de lenguaje para posproceso, aunque el checkpoint no lo haga por sí mismo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; la variante Qwen3-VL-2B-Instruct requiere aproximadamente 4–6 GB en bf16 (estimación estándar para un modelo de 2B más encoder de imagen), y menos con cuantización externa no publicada.
- GPU recomendadas: no documentadas; en principio cualquier GPU con suficiente VRAM para ~2B en bf16, como RTX 3090/4090 o A10/A100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) para las variantes Qwen3-VL-2B; las variantes PaddleOCR-VL-1.6 dependen de su tamaño no especificado.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; LoRA mediante `peft`; no se publican artefactos GGUF, Ollama ni scripts de vLLM/TGI.
- Latencia y throughput: no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optimainetwork/handwriting-ocr-vietnamese-uit-hwdb | ~2B (base Qwen3-VL-2B) / no disponible (PaddleOCR-VL) | no disponible | no disponible | research-use-only | Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.6 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Licencia research-use-only: prohibido el uso comercial; el conjunto UIT-HWDB deriva de HANDS-VNOnDB, también restringido a investigación no comercial.
- Los pesos son versiones modificadas de modelos base Apache 2.0, pero la redistribución mantiene la restricción de uso en investigación.
- No se incluyen imágenes ni transcripciones de entrenamiento, lo que limita la reproducibilidad completa del ajuste.
- No hay datos publicados de benchmarks, latencia, contexto ni sesgos; no se puede garantizar calidad en producción.
- Riesgo de alucinación de caracteres fuera del vocabulario vietnamita o de estilos de escritura no representados en UIT-HWDB.
- El modelo está especializado en líneas individuales; el rendimiento en páginas completas, tablas o texto impreso no está documentado.
- Idiomas soportados: únicamente vietnamita; no se ha evaluado en otros idiomas.
- El tokenizer y el processor deben tomarse del modelo base; un estado `strict=False` puede omitir el `lm_head` atado.

## Enlaces
- https://huggingface.co/optimainetwork/handwriting-ocr-vietnamese-uit-hwdb
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Referencia del dataset: N. H. Nguyen, D. T. D. Vo, K. V. Nguyen, *UIT-HWDB: Using Transferring Method to Construct A Novel Benchmark for Evaluating Unconstrained Handwriting Image Recognition in Vietnamese*, RIVF 2022.
- Referencia de HANDS-VNOnDB: H. T. Nguyen, C. T. Nguyen, P. T. Bao, M. Nakagawa, *A database of unconstrained Vietnamese online handwriting and recognition experiments by recurrent neural networks*, Pattern Recognition 78, 2018.
