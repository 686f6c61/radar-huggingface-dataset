# Smiling17/qwen35-2b-ocr-wise-soup-a08

## Resumen

Smiling17/qwen35-2b-ocr-wise-soup-a08 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-2B, publicado por el usuario Smiling17. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imagenes junto con texto, orientado aparentemente a tareas de OCR y comprension de documentos, segun sugiere el sufijo "ocr" en el nombre. El sufijo "soup" indica que probablemente se ha generado mediante tecnicas de model merging (mezcla de pesos), y "a08" podria referirse a un coeficiente de interpolacion.

El modelo cuenta con 2.274.069.824 parametros (aproximadamente 2,27 mil millones) y un tamano de repositorio de 4,6 GB en formato safetensors. La model card es extremadamente escasa: solo indica que fue entrenado con Unsloth y la libreria TRL de Hugging Face, sin aportar detalles sobre el dataset, el proceso de entrenamiento ni los resultados obtenidos.

Su relevancia actual es limitada dado que no presenta descargas ni interacciones, y la documentacion tecnica es practicamente inexistente. Resulta util principalmente como ejemplo de fine-tuning ligero multimodal sobre la familia Qwen3.5, y por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre unsloth/Qwen3.5-2B, un modelo de la familia Qwen3.5 con capacidad multimodal (procesamiento de imagenes y texto). La arquitectura concreta no se detalla en la model card, pero por la etiqueta `qwen3_5` y la categoria `image-text-to-text` se infiere un transformer con un encoder visual acoplado a un decoder de lenguaje. El tamano de 2,27 mil millones de parametros corresponde al modelo base.

El entrenamiento se realizo mediante fine-tuning supervisado con Unsloth y TRL, segun indica el autor. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "soup" sugiere que el checkpoint final podria ser el resultado de una mezcla de pesos (model soup) en lugar de un unico entrenamiento, aunque no hay confirmacion. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes y texto de forma conjunta (image-text-to-text), presumiblemente orientado a OCR y extraccion de texto de documentos.
- Comprension de documentos escaneados o fotografias, segun sugiere el nombre del modelo.
- Compatibilidad con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Digitalizacion de documentos: el modelo puede recibir imagenes de facturas, formularios o paginas escaneadas y devolver el texto extraido, aprovechando su naturaleza image-text-to-text para tareas de OCR.
- Extraccion de datos estructurados: a partir de capturas de documentos, generar representaciones en texto (por ejemplo, pares clave-valor) utiles para pipelines de ingestion de datos.
- Prototipado rapido en local: con 2,27 mil millones de parametros, cabe en GPUs de consumo, lo que permite experimentar con OCR multimodal sin infraestructura dedicada.
- Preprocesamiento en pipelines de NLP: usar el modelo como primer eslabon para convertir imagenes en texto antes de aplicar modelos de lenguaje mayores o sistemas de busqueda.
- Asistencia a la accesibilidad: convertir imagenes de texto (carteles, menus, etiquetas) en texto legible para usuarios con discapacidad visual en aplicaciones de escritorio o moviles.
- Base para fine-tuning especifico: al estar bajo Apache 2.0 y ser ligero, sirve como punto de partida para ajustes en dominios concretos (tickets, recibos, documentacion tecnica) con recursos limitados.
- Investigacion sobre model merging: por su naturaleza de "soup", puede utilizarse como referencia en estudios sobre mezcla de pesos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5-5 GB solo para los pesos, mas overhead de activaciones y del encoder visual; se recomienda al menos 8 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 2,5-3 GB; con 4 bits: en torno a 1,5-2 GB.
- GPU recomendadas: NVIDIA RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, A10, L4, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: transformers (nativo), Text Generation Inference (TGI), vLLM (si el soporte de Qwen3.5 multimodal esta disponible), llama.cpp/Ollama (sujeto a conversion a GGUF del componente multimodal), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-wise-soup-a08 | 2,27 B | no disponible | imagen + texto | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-2B (base) | ~2,27 B | no disponible | imagen + texto | Apache 2.0 (segun base) | Hugging Face |
| Qwen2-VL-2B | ~2 B | no disponible en esta ficha | imagen + texto | Apache 2.0 | Hugging Face |
| Florence-2-base | ~0,23 B | no disponible en esta ficha | imagen + texto | MIT | Hugging Face |

La comparativa es orientativa: el modelo evaluado no publica metricas, por lo que no puede establecerse una comparacion de rendimiento fiable frente a alternativas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no detalla dataset, proceso de entrenamiento ni evaluacion, lo que impide verificar su calidad.
- Riesgo elevado de alucinacion: al ser un fine-tuning sin evaluacion publicada, la fidelidad del OCR y de la generacion no esta garantizada.
- Sesgos desconocidos: no se documenta la composicion del dataset, por lo que pueden existir sesgos de dominio, idioma o demographicos no identificados.
- Soporte limitado al ingles: la model card solo declara `en`, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Longitud de contexto no disponible: no se puede planificar su uso en documentos largos sin verificar empiricamente el limite.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base (unsloth/Qwen3.5-2B) por si impone condiciones adicionales.
- Sin descargas ni validacion comunitaria: no hay evidencia de uso en produccion ni reportes de terceros.
- Nombre "soup": si efectivamente es una mezcla de pesos, el comportamiento puede ser menos predecible que un fine-tuning convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-soup-a08
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
