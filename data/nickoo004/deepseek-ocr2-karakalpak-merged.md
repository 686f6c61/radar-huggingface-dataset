# nickoo004/deepseek-ocr2-karakalpak-merged

## Resumen

`nickoo004/deepseek-ocr2-karakalpak-merged` es un modelo de OCR (reconocimiento óptico de caracteres) basado en visión-lenguaje, especializado en texto karakalpako impreso en alfabeto cirílico. Lo publica el usuario `nickoo004` como un fine-tuning del modelo base `deepseek-ai/DeepSeek-OCR-2` de DeepSeek, mediante un adaptador LoRA que se ha fusionado (merged) en los pesos del modelo base en bf16 para eliminar la dependencia de `peft` en inferencia.

El modelo resuelve la transcripción de páginas escaneadas de libros karakalpakos, incluyendo caracteres cirílicos extendidos propios de esta lengua (ӊ, ў, қ, ғ, ҳ, ә). Con 3.389.119.360 parámetros y un tamaño de repositorio de 6,8 GB en safetensors, se distribuye bajo licencia Apache-2.0 con pipeline `image-to-text`.

Es relevante porque cubre un caso de uso muy nicho (OCR de una lengua túrquica de Asia Central con alfabeto cirílico) para el que existen pocos recursos open source, y porque la fusión de LoRA permite desplegarlo como un modelo estándar de Transformers sin infraestructura adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR-2 (transformer multimodal, `custom_code`) |
| Parametros totales | 3.389.119.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que no está cuantizado; pesos en bf16) |
| Idiomas soportados | kaa (karakalpako, cirílico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de `deepseek-ai/DeepSeek-OCR-2`, un modelo visión-lenguaje con codificador visual y decodificador de texto orientado a transcripción OCR. Sobre ese base se aplicó un adaptador LoRA con rango r=16 y alpha=32 en las proyecciones q/k/v/o/gate/up/down, manteniendo congelado el codificador visual. El entrenamiento se realizó sobre aproximadamente 10.000 páginas escaneadas de libros karakalpakos usando el prompt `<image>\nFree OCR. `.

Posteriormente, el adaptador se fusionó en los pesos del base en bf16. La model card verifica que la fusión es sin pérdida: sobre 8 páginas muestreadas del dataset `nickoo004/ocr_dataset` (seed 0, bf16, atención `eager`), tanto el adaptador como el modelo fusionado obtienen CER 0.0322 y WER 0.1797, con salidas idénticas byte a byte en el 50 % de las páginas. El tiempo por página baja de 54,3 s (adaptador) a 22,6 s (fusionado). En el benchmark held-out de 100 páginas con partición a nivel de libro reportado en la tarjeta del adaptador, el CER es 0.0556 y el WER 0.1876.

## Capacidades

- Transcripción OCR de texto impreso en karakalpako con alfabeto cirílico, incluyendo caracteres extendidos (ӊ, ў, қ, ғ, ҳ, ә).
- Procesamiento imagen a texto mediante el pipeline `image-to-text` de Transformers.
- Compatible con el modo de recorte (`crop_mode=True`) y parámetros `base_size`/`image_size` del modelo base.
- No soporta layout, tablas ni detección de cajas (solo texto plano).
- No soporta escritura manuscrita ni otros alfabetos fuera del alcance del fine-tuning.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al idioma kaa según los metadatos.

## Casos de uso

- Digitalización de libros karakalpakos escaneados: el modelo transcribe páginas completas con el prompt `Free OCR.` y un CER de 0.0556 en el conjunto held-out de 100 páginas, adecuado para proyectos de preservación documental de esta lengua.
- Archivo y bibliotecas digitales: conversión de fondos escaneados en cirílico karakalpako a texto plano indexable, con un throughput de 22,6 s por página en el hardware de referencia del autor.
- Creación de corpus para NLP en karakalpako: generación de texto limpio a partir de fuentes impresas para entrenar modelos posteriores de traducción o reconocimiento.
- Extracción de texto en pipelines de investigación lingüística: el modelo se integra con `transformers` (versiones probadas: 4.46.3, tokenizers 0.20.3, torch 2.6.0) sin necesidad de `peft` al estar fusionado.
- Servicio OCR en una Space de Hugging Face: el autor ofrece una demo pública (`nickoo004/karakalpak-ocr`) que demuestra el despliegue de inferencia interactiva.
- Procesamiento por lotes de documentos históricos: el modo `save_results=True` y la API `model.infer(...)` permiten automatizar la transcripción de colecciones enteras de páginas.

## Benchmarks y rendimiento

| Modelo | CER | WER | Tiempo por página |
|---|---|---|---|
| LoRA adapter sobre base | 0.0322 | 0.1797 | 54,3 s |
| Merged (este repo) | 0.0322 | 0.1797 | 22,6 s |

Diferencia absoluta de CER = 0.0000; salidas idénticas byte a byte en el 50 % de las páginas. Benchmark held-out (100 páginas, partición a nivel de libro, tomado de la tarjeta del adaptador): CER 0.0556, WER 0.1876. La latencia depende del hardware y del backend de atención.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en bf16 según el tamaño del repositorio (6,8 GB) y los pesos (3.389.119.360 parámetros).
- GPU recomendadas: no disponible en la información proporcionada; el autor ejecuta con `torch_dtype=torch.bfloat16` en CUDA.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores); no se confirma compatibilidad con GPUs sin soporte bf16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `use_safetensors=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 22,6 s por página en el hardware de referencia del autor (no especificado); 54,3 s con el adaptador LoRA sin fusionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nickoo004/deepseek-ocr2-karakalpak-merged` | 3,39 B | no disponible | CER 0.0556 / WER 0.1876 (held-out, 100 páginas) | Apache-2.0 | Hugging Face |
| `deepseek-ai/DeepSeek-OCR-2` | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face |
| `nickoo004/deepseek-ocr2-karakalpak-lora` | adaptador LoRA sobre base | no disponible | CER 0.0556 / WER 0.1876 (held-out, 100 páginas) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos OCR en karakalpako en la información proporcionada.

## Limitaciones y advertencias

- Solo transcripción de texto plano: no detecta layout, tablas ni cajas delimitadoras.
- Solo texto impreso: la escritura manuscrita y otros alfabetos quedan fuera del alcance del fine-tuning.
- No está cuantizado: los pesos bf16 ocupan aproximadamente 6-7 GB, lo que limita el despliegue en GPUs con menos de 8 GB de VRAM.
- El benchmark de verificación de la fusión (8 páginas) no es un held-out fresco; el held-out real (CER 0.0556) proviene de la tarjeta del adaptador.
- El modelo está especializado únicamente en karakalpako (kaa); no se garantiza rendimiento en otros idiomas cirílicos.
- La licencia Apache-2.0 se hereda del modelo base; no se indican restricciones adicionales de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickoo004/deepseek-ocr2-karakalpak-merged
- Adaptador LoRA: https://huggingface.co/nickoo004/deepseek-ocr2-karakalpak-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Dataset de entrenamiento: https://huggingface.co/datasets/nickoo004/ocr_dataset
- Demo en vivo: https://huggingface.co/spaces/nickoo004/karakalpak-ocr
