# sanaka87/i2vt-cof

## Resumen

I2VT-CoF es un adaptador LoRA para edición de vídeo basada en instrucciones, desarrollado por el autor sanaka87 a partir del modelo VideoCoF. Se trata de los pesos LoRA asociados al artículo *Improving and Expanding Video Editing Capabilities Without Videos*, que propone la técnica I2VT (Image-to-Video Transfer) para mejorar un editor de vídeo preentrenado y ampliarlo a nuevas tareas de edición utilizando únicamente imágenes, sin necesidad de nuevos vídeos emparejados ni cambios en la arquitectura.

El modelo resuelve un problema clásico en edición de vídeo: la escasez de datos de entrenamiento con pares vídeo-instrucción-vídeo. En lugar de recopilar vídeos editados, I2VT aprovecha un editor de imágenes congelado (JoyAI-Image-Edit) que guía la predicción del editor de vídeo tratando cada imagen fuente como un vídeo de un solo fotograma. Esto permite ampliar las capacidades del editor a cuatro tareas nuevas: cambio de acción, cambio de expresión, movimiento corporal y reiluminación de escena.

Técnicamente, el modelo se construye sobre VideoCoF, que a su vez es un LoRA sobre Wan2.1-T2V-14B, un transformer de difusión (DiT) de 14.000 millones de parámetros para texto-a-vídeo. I2VT-CoF mejora las ediciones básicas de OpenVE-Bench y añade las nuevas tareas de OpenVE++, con un incremento notable en las puntuaciones de los jueces automáticos. Es relevante ahora porque demuestra que se puede expandir un editor de vídeo a tareas nuevas con solo imágenes, reduciendo drásticamente el coste de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VideoCoF, que es a su vez un LoRA sobre Wan2.1-T2V-14B (transformer de difusion, DiT) |
| Parametros totales | No disponible (el LoRA es un adaptador; el backbone Wan2.1-T2V-14B tiene 14.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion para video; no aplica contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`videocof_lora_step_200.safetensors`) |

## Arquitectura y entrenamiento

I2VT-CoF es un LoRA de rango 128 y alpha 64 aplicado sobre todas las capas lineales del DiT de VideoCoF, que a su vez es un LoRA sobre Wan2.1-T2V-14B. El entrenamiento parte del LoRA oficial de VideoCoF y mantiene congelados tanto el backbone como el LoRA de aceleración (FusionX). La innovación clave es el esquema I2VT: el editor de vídeo procesa cada imagen fuente como un vídeo de un solo fotograma, mientras un editor de imágenes congelado (JoyAI-Image-Edit) guía su predicción en cada paso de la trayectoria de denoising. Esto evita la necesidad de pares de vídeos editados y no requiere cambios arquitectónicos.

El ajuste se realizó sobre el dataset I2VT-17K (17.000 imágenes) con un learning rate de 5e-5, batch size de 48 imágenes fuente, 200 pasos y 10 pasos de rollout por imagen, con una escala de guiado del editor de imágenes de 2. VideoCoF genera un fotograma de razonamiento antes de los fotogramas editados, y la pérdida cubre únicamente el fotograma editado. En inferencia se siguen los ajustes oficiales de VideoCoF: 4 pasos de muestreo con el LoRA de aceleración FusionX, 33 fotogramas, un fotograma de razonamiento, time shift 5 y semilla 42.

## Capacidades

- Edición de vídeo basada en instrucciones en lenguaje natural: aplica transformaciones globales de estilo, cambios locales, cambios de fondo, eliminación local y adición local.
- Nuevas tareas de edición ampliadas: cambio de acción, cambio de expresión facial, movimiento corporal y reiluminación de escena.
- Transferencia imagen-a-vídeo (I2VT): el modelo puede editar vídeos completos aunque se haya entrenado solo con imágenes.
- Generación de un fotograma de razonamiento previo a los fotogramas editados.
- Edición de vídeo a vídeo (pipeline `video-to-video`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.
- No se documentan capacidades de audio ni de visión más allá de la edición de vídeo.

## Casos de uso

- Postproducción de vídeo publicitario: el modelo permite cambiar el estilo global de un clip (por ejemplo, a estética cinematográfica o retro) mediante una instrucción de texto, adecuado por su capacidad de edición global de estilo validada en OpenVE-Bench.
- Edición de actuaciones en vídeo: cambio de acción o de expresión facial de un sujeto en un clip, útil en producción audiovisual para ajustar tomas sin regrabar, gracias a las nuevas tareas de OpenVE++.
- Reiluminación de escenas: modificar la iluminación de un vídeo existente (por ejemplo, de día a noche) para integrar tomas en un montaje coherente, aprovechando la tarea de scene relighting.
- Creación de contenido para redes sociales: eliminación o adición de objetos locales en un clip con una instrucción textual, adecuado por las tareas de local remove y local add evaluadas.
- Prototipado rápido en estudios de VFX: generar variantes editadas de un clip para previsualización antes de un trabajo manual más costoso, gracias a la inferencia en 4 pasos con el LoRA de aceleración.
- Investigación en edición de vídeo: servir como base para experimentar con la técnica I2VT y ampliar tareas de edición sin necesidad de nuevos vídeos emparejados, dado que el código y los datos están publicados.
- Generación de datasets sintéticos de edición: producir pares vídeo-instrucción-vídeo editados para entrenar otros modelos, aprovechando la capacidad de ampliación a tareas nuevas.

## Benchmarks y rendimiento

Resultados en OpenVE-Bench (ediciones básicas), puntuados de 1 a 5 por Gemini 2.5 Pro:

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| VideoCoF | 1.31 | 3.59 | 1.55 | 2.48 | 2.50 | 2.29 |
| I2VT-CoF | 3.51 | 3.81 | 2.81 | 2.96 | 2.54 | 3.13 |

Resultados en OpenVE++ (tareas nuevas):

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| VideoCoF | Gemini 3.8 Flash | 1.11 | 1.12 | 1.00 | 1.41 | 1.16 |
| I2VT-CoF | Gemini 3.8 Flash | 4.07 | 4.53 | 3.14 | 4.27 | 4.01 |
| VideoCoF | Gemini 2.5 Pro | 1.21 | 1.26 | 1.04 | 1.27 | 1.20 |
| I2VT-CoF | Gemini 2.5 Pro | 3.11 | 3.93 | 2.36 | 3.84 | 3.31 |

## Requisitos de hardware

- El adaptador LoRA ocupa 1,2 GB, pero requiere cargar el backbone Wan2.1-T2V-14B (14.000 millones de parámetros) para la inferencia.
- VRAM estimada: no disponible de forma explícita; un modelo de difusión de 14B en precisión completa requiere del orden de decenas de GB, y con cuantización puede reducirse, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone se esperan GPUs de centro de datos (A100, H100) o consumer de gama alta con suficiente VRAM.
- No se confirma que quepa en GPU consumer; depende de la cuantización del backbone, dato no disponible.
- Opciones de despliegue: `diffusers` (librería indicada) y los scripts de inferencia del repositorio de código; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput: no disponibles; la inferencia usa 4 pasos de muestreo con el LoRA de aceleración FusionX.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | OpenVE-Bench Overall | OpenVE++ Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| I2VT-CoF | VideoCoF / Wan2.1-T2V-14B | 14B (backbone) | No aplica | 3.13 | 3.31 (2.5 Pro) | Apache 2.0 | Hugging Face |
| VideoCoF | Wan2.1-T2V-14B | 14B | No aplica | 2.29 | 1.20 (2.5 Pro) | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-14B | — | 14B | No aplica | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de uso indebido: los pesos pueden cambiar acciones y expresiones de personas reales en vídeos; el autor advierte de no crear contenido engañoso sobre personas reales ni sin su consentimiento, y de etiquetar los vídeos editados como editados.
- Los resultados de benchmarks dependen de jueces automáticos (Gemini 2.5 Pro y Gemini 3.8 Flash), lo que introduce sesgo del evaluador.
- El modelo se entrena solo con imágenes; aunque se aplica a vídeo en inferencia, puede haber degradación en clips largos o con movimiento complejo no representado en las imágenes de entrenamiento.
- No se documentan idiomas soportados ni sesgos conocidos más allá de la advertencia de uso responsable.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base VideoCoF y de Wan2.1-T2V-14B.
- Requiere cargar un backbone de 14B, lo que implica requisitos de hardware elevados no especificados.
- No se han publicado datos de cuantización, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- [Hugging Face: sanaka87/i2vt-cof](https://huggingface.co/sanaka87/i2vt-cof)
- [Modelo base: XiangpengYang/VideoCoF](https://huggingface.co/XiangpengYang/VideoCoF)
- [Backbone: Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- [Página del proyecto](https://i2v-transfer.github.io/)
- [Código](https://github.com/HorizonWind2004/i2v-transfer)
- [Paper (arXiv:2611.34941)](https://arxiv.org/abs/2611.34941)
- [Dataset I2VT-17K](https://huggingface.co/datasets/sanaka87/I2VT-17K)
- [Benchmark OpenVE++](https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench)
- [OpenVE-3M (ECCV 2026)](https://eccv.ecva.net/virtual/2026/poster/3261)
