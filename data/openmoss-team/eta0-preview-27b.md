# OpenMOSS-Team/ETA0-preview-27B

## Resumen

ETA0-preview-27B es un checkpoint de tipo vision-language (image-text-to-text) desarrollado por OpenMOSS-Team, obtenido tras 6.000 pasos de entrenamiento sobre el modelo base Qwen/Qwen3.8-27B. Se distribuye en formato Hugging Face Transformers con pesos completos en BF16 repartidos en 18 shards de Safetensors, junto con tokenizer, processor, configuración y plantilla de chat. Su pipeline declarado es `image-text-to-text` y sus etiquetas lo orientan a robótica y comprensión visión-lenguaje.

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration` y requiere un runtime (Transformers o servidor de inferencia) compatible con dicha arquitectura y con la configuración del processor suministrada. Con 27.356.728.560 parámetros totales y un repositorio de 54,7 GB, se posiciona en la franja de modelos densos de ~27B con capacidad multimodal.

Se trata de un checkpoint de previsualización (preview): el autor indica que la documentación adicional de entrenamiento y evaluación se publicará por separado. Existe un artefacto compañero de decodificación especulativa, ETA0-preview-27B-DFlash2, con pesos draft y arneses de evaluación que no están incluidos en este repositorio. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 18 shards) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3_5ForConditionalGeneration`, una familia de transformer multimodal orientada a entrada imagen-texto y salida de texto. Es un fine-tune derivado de Qwen/Qwen3.8-27B: los pesos han sido modificados mediante entrenamiento, del cual el autor solo especifica que corresponde a 6.000 pasos y que se exportó en formato Transformers con `transformers_version: 5.8.0.dev0`. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

El repositorio incluye el tokenizer, el processor, la configuración y la plantilla de chat del checkpoint validado, y el autor recomienda preservar dicha plantilla al formatear peticiones. Como innovación asociada, se menciona un modelo draft compañero (ETA0-preview-27B-DFlash2) para decodificación especulativa, aunque sus pesos y arneses de simulación son artefactos separados no incluidos aquí.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Comprensión visión-lenguaje: interpretación conjunta de entradas visuales y textuales.
- Orientación a robótica, según las etiquetas del autor (`robotics`, `vision-language`).
- Conversación multi-turno mediante plantilla de chat incluida.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Robótica asistida por visión: el modelo puede procesar imágenes de sensores junto con instrucciones en lenguaje natural para generar descripciones de escena o comandos de alto nivel, aprovechando su etiqueta `robotics` y su naturaleza image-text-to-text.
- Anotación automática de imágenes: generación de descripciones y etiquetas textuales a partir de imágenes en pipelines de curación de datasets, usando el processor incluido para el preprocesado.
- Asistentes conversacionales con entrada visual: integración en aplicaciones de chat donde el usuario adjunta una imagen y formula preguntas multi-turno, respetando la plantilla de chat suministrada.
- Inspección visual en entornos industriales: análisis de capturas de cámaras para producir informes textuales de estado, adecuado por su tamaño de 27B que permite despliegue en una sola GPU de 80 GB en BF16.
- Prototipado de agentes visión-lenguaje: base para experimentos de razonamiento guiado por imagen en investigación, dado su carácter de checkpoint preview y su licencia Apache 2.0 permisiva.
- Aceleración con decodificación especulativa: combinación con el draft ETA0-preview-27B-DFlash2 para reducir latencia en despliegues de inferencia de alto throughput.
- Evaluación comparativa de fine-tunes multimodales: uso como referencia frente al base Qwen3.8-27B en estudios de adaptación a dominios visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 80 GB (A100 80GB, H100 80GB) para inferencia cómoda en precisión completa.
- Cuantización: no se documentan cuantizaciones oficiales; sería necesario generar versiones GGUF/AWQ/GPTQ a partir de los Safetensors para reducir requisitos.
- GPU consumer: en BF16 no cabe en GPUs consumer de 24 GB (RTX 4090); con cuantización a 4 bits (no oficial) podría aproximarse a ~15-16 GB de pesos, pero no está validado por el autor.
- Opciones de despliegue: Transformers con soporte de `Qwen3_5ForConditionalGeneration` y `transformers_version: 5.8.0.dev0`; servidores compatibles con endpoints. vLLM, llama.cpp, Ollama o TGI: no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ETA0-preview-27B | 27,36B | no disponible | Apache 2.0 | Fine-tune multimodal de Qwen3.8-27B, checkpoint preview |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | Modelo base del que deriva ETA0 |
| ETA0-preview-27B-DFlash2 | no disponible | no disponible | no disponible | Draft compañero para decodificación especulativa |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Checkpoint de previsualización: la documentación de entrenamiento y evaluación se publicará por separado; el comportamiento puede no estar completamente validado.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.8-27B, podría heredar sesgos del modelo base, pero no se confirma.
- Riesgo de alucinación: no cuantificado; como modelo generativo multimodal, es esperable, pero no hay datos oficiales.
- Idiomas soportados: no especificados, lo que limita la planificación de despliegues multilingües.
- Longitud de contexto: no documentada; restringe el diseño de aplicaciones con entradas largas.
- Compatibilidad de runtime: requiere Transformers 5.8.0.dev0 o superior y soporte de `Qwen3_5ForConditionalGeneration`; versiones anteriores pueden fallar al cargar.
- Plantilla de chat: debe preservarse la incluida; alterarla puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de los artefactos derivados.
- Pesos en BF16 de 54,7 GB: el despliegue en producción exige hardware de gama alta o cuantización no oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Draft compañero: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
