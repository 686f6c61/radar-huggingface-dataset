# Smiling17/qwen35-2b-ocr-v5-merged

## Resumen

Smiling17/qwen35-2b-ocr-v5-merged es un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen 3.5, afinado por el usuario Smiling17 para tareas de reconocimiento óptico de caracteres (OCR). Con 2.274.069.824 parámetros (aproximadamente 2,27 mil millones), se posiciona en el segmento de modelos pequenos y desplegables en hardware de consumo, lo que lo hace atractivo para pipelines de extraccion de texto donde el coste por inferencia y la latencia importan.

El modelo es la quinta iteracion de una serie de finetunes (v5) que parte de una version anterior ya fusionada (v4-merged), y esta disenado para recibir imagenes junto con instrucciones textuales y devolver texto. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un flujo de afinado eficiente en memoria y tiempo.

Su relevancia actual radica en la combinacion de tamano reducido, licencia Apache 2.0 permisiva para uso comercial y una especializacion clara en OCR, un caso de uso muy demandado en digitalizacion documental, automatizacion de procesos y accesibilidad. No obstante, la informacion publicada por el autor es minima: no hay detalles sobre el dataset de entrenamiento, los benchmarks ni las capacidades exactas, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5 |
| Parametros totales | 2.274.069.824 (aprox. 2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia qwen3_5 en su variante multimodal image-text-to-text, es decir, un transformer que procesa entrada conjunta de imagen y texto. El modelo es un finetune de Smiling17/qwen35-2b-ocr-v4-merged, que a su vez es una version fusionada (merged) de un finetune previo, lo que indica una cadena de iteraciones sobre una base Qwen 3.5 de aproximadamente 2,27 mil millones de parametros.

El entrenamiento se realizo con Unsloth y TRL, segun declara el autor, lo que implica tecnicas de afinado eficiente (probablemente LoRA/QLoRA seguido de fusion de pesos, dado el sufijo "merged"). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo acepta una imagen y una instruccion textual y produce texto, lo que lo habilita para tareas de OCR y descripcion.
- Reconocimiento optico de caracteres: su especializacion declarada es la extraccion de texto a partir de imagenes.
- Conversacion multi-turno: la etiqueta "conversational" sugiere soporte de dialogos, aunque no se detalla el formato.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision mas alla de OCR (descripcion, VQA): no documentadas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede recibir la imagen de una pagina y devolver el texto transcrito, aprovechando su especializacion OCR para convertir archivos PDF o escaneos en texto editable en pipelines de gestion documental.
- Extraccion de datos de facturas y recibos: integrado en un flujo de automatizacion contable, el modelo puede leer campos clave (importes, fechas, emisores) a partir de imagenes y devolverlos en texto estructurado para su validacion posterior.
- Procesamiento de formularios en papel: en entornos administrativos o sanitarios, permite transcribir formularios cumplimentados a mano o impresos, reduciendo la introduccion manual de datos.
- Accesibilidad: conversion de imagenes con texto (capturas, carteles, documentos) en texto para lectores de pantalla o sistemas de sintesis de voz, gracias a su naturaleza multimodal y su tamano reducido para despliegue local.
- Automatizacion de procesos de back office: clasificacion y transcripcion de correspondencia escaneada dentro de flujos RPA, donde la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion complejas.
- Prototipado rapido en investigacion: al ser un modelo de ~2,27 B con pesos safetensors y compatibilidad con transformers y TGI, sirve como base para experimentos academicos de OCR y vision-lenguaje en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica, alrededor de 6-8 GB.
- Cuantizacion a 8 bits: aproximadamente 2,5-3 GB de pesos, factible en GPUs de 8 GB.
- Cuantizacion a 4 bits: aproximadamente 1,5-2 GB de pesos, desplegable en GPUs de consumo de 6-8 GB o incluso en algunas de 4 GB con margen limitado.
- GPUs recomendadas: A100, H100 o L40S para despliegue en produccion con alta concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para desarrollo y produccion ligera.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (TGI) y endpoints de Hugging Face; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-v5-merged | ~2,27 B | no disponible | Apache 2.0 | OCR multimodal | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3 B | no disponible en esta ficha | Apache 2.0 | Vision-lenguaje general | Hugging Face |
| SmolVLM-2B-Instruct | ~2 B | no disponible en esta ficha | Apache 2.0 | Vision-lenguaje ligero | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos multimodales de 2-3 B) es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que no es posible establecer una comparacion cuantitativa de rendimiento. Los datos de los modelos alternativos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un finetune de una base Qwen, puede heredar sesgos de los datos originales.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en OCR puede producir texto plausible que no aparece en la imagen, especialmente con documentos de baja calidad.
- Limitaciones de idioma: la model card declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta publicada, lo que impide planificar el procesamiento de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la base Qwen 3.5 original y de los datos de entrenamiento, no documentados.
- Caveats para produccion: la ausencia de benchmarks, de documentacion del dataset y de cuantizaciones publicadas dificulta la evaluacion previa; se recomienda validar con un conjunto propio antes de desplegar. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Trazabilidad: al ser un finetune de un finetune fusionado (v4-merged), la cadena de procedencia es opaca y no se detallan las tecnicas de fusion aplicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-v5-merged
- Modelo base: https://huggingface.co/Smiling17/qwen35-2b-ocr-v4-merged
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Text generation inference: https://github.com/huggingface/text-generation-inference
