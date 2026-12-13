# userisnotavailable/Fibo-2.0-edit-turbo-6GB-VRAM

## Resumen

Fibo-2.0-edit-turbo-6GB-VRAM es una cuantizacion comunitaria del modelo de edicion de imagen Fibo 2.0 Edit Turbo, desarrollado originalmente por BRIA AI. El autor de esta variante, identificado en Hugging Face como `userisnotavailable`, publica pesos pre-cuantizados en NF4 (doble cuantizacion de 4 bits) y FP8 (`float8_e4m3fn`) con el objetivo de que el modelo funcione en GPUs con tan solo 6 GB de VRAM, como una RTX 3060 para portatiles. El modelo base es un sistema de edicion de imagen por difusion, destilado para inferencia en pocos pasos (4 pasos en los ejemplos de la model card) y orientado a tareas de image-to-image, inpainting y edicion multi-referencia.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar modelos de edicion de imagen de gran tamano en hardware de consumo. La model card documenta mediciones reales de latencia y consumo de VRAM en una RTX 3060 Laptop de 6 GB (5,67 GiB usables), con tiempos de 22-26 segundos para text-to-image a 1024x1024 y de 46 a 149 segundos para edicion de 1 a 5 imagenes. Se ofrecen dos rutas: un pipeline NF4 completo para 0-1 imagenes y un transformer FP8 con offload por capas para edicion multi-imagen de 2 a 5 referencias.

La licencia es no comercial (CC BY-NC 4.0, bajo el identificador `bria-fibo`), heredada del modelo original de BRIA AI, por lo que cualquier uso comercial requiere un acuerdo separado con BRIA. El repositorio ocupa 7,4 GB e incluye los scripts exactos de conversion empleados para generar los pesos cuantizados a partir de los pesos `bf16` originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen (transformer `BriaFibo2Transformer2DModel` en diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion; FP8 `float8_e4m3fn` con capas de normalizacion y embeddings en `bf16` |
| Idiomas soportados | en (ingles) |
| Licencia | `bria-fibo` / CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (dentro de carpetas `nf4/` y `fp8/`) |

## Arquitectura y entrenamiento

El modelo base es un sistema de difusion para edicion de imagen construido sobre un transformer (`BriaFibo2Transformer2DModel`) e integrado en la libreria `diffusers` mediante el pipeline `BriaFibo2Pipeline`. La variante "turbo" indica que el modelo original fue destilado para reducir el numero de pasos de inferencia; la model card emplea 4 pasos en todos los ejemplos. El modelo soporta edicion guiada por prompt, inpainting y edicion con multiples imagenes de referencia.

Esta publicacion no entrena un modelo nuevo: convierte los pesos `bf16` del modelo original `briaai/Fibo-2.0-edit-turbo` a formatos cuantizados. La ruta NF4 aplica cuantizacion de 4 bits con doble cuantizacion al transformer (4,0 GB) y al text encoder (2,7 GB), manteniendo VAE, scheduler y processor sin cuantizar. La ruta FP8 convierte 462 de 783 tensores del transformer a `float8_e4m3fn`, dejando normas y embeddings en `bf16`, y se combina con `enable_layerwise_casting` y `enable_group_offload` por bloques para reducir el pico de VRAM. Los scripts `prepare_gpu_model.py` y `prepare_stream_model.py` incluidos en el repositorio reproducen exactamente ambas conversiones. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o el proceso de alineacion.

## Capacidades

- Edicion de imagen guiada por prompt en ingles (image-to-image) a resoluciones de aproximadamente 1 megapixel (1024x1024, 864x1152, 816x1088).
- Inpainting: modificacion de regiones concretas de una imagen existente.
- Edicion multi-referencia con 2 a 5 imagenes de entrada en el modo `fp8` con offload en streaming.
- Generacion text-to-image a 1024x1024 en el modo `nf4` (documentado en las mediciones de la model card).
- Soporte de prompts estructurados (tag `structured-prompts`).
- Inferencia en 4 pasos gracias a la destilacion del modelo turbo.
- Ejecucion en GPUs de 6 GB de VRAM mediante cuantizacion y offload.
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla de la edicion de imagen.

## Casos de uso

- Edicion fotografica en equipos de consumo: un usuario con una RTX 3060 puede modificar el cielo, la iluminacion o elementos de una foto a 1024x1024 en unos 46 segundos con el modo `nf4`, sin necesidad de GPUs de datacenter.
- Prototipado de pipelines de edicion de imagen: desarrolladores que quieran evaluar el modelo base de BRIA antes de licenciarlo comercialmente pueden usar estos pesos cuantizados en local para validar calidad y latencia.
- Composicion multi-referencia: el modo `fp8` en streaming permite combinar de 2 a 5 imagenes de referencia (por ejemplo, producto, fondo y estilo) en una sola salida, util para pruebas de concepto de herramientas de diseno.
- Inpainting asistido en flujos de retoque: eliminacion o sustitucion de objetos en regiones delimitadas de una imagen, con 4 pasos de inferencia y un pico de VRAM de 5,25 GiB en el modo `nf4`.
- Generacion de variaciones visuales para previsualizacion: el modo text-to-image del pipeline NF4 (22-26 segundos por imagen) sirve para iterar sobre conceptos antes de pasar a produccion con hardware mayor.
- Educacion e investigacion: reproduccion de las conversiones NF4 y FP8 con los scripts incluidos para estudiar tecnicas de cuantizacion y offload en modelos de difusion.
- Despliegue en portatiles para trabajo de campo: edicion de imagenes en local sin conexion, con requisitos de RAM de aproximadamente 11,5-14 GB segun el modo.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (FID, CLIP score, etc.) frente a otros modelos. Si documenta mediciones de rendimiento en una RTX 3060 Laptop de 6 GB:

| Modo | Tarea | Salida | Latencia | VRAM pico | RAM pico |
|---|---|---|---|---|---|
| `nf4` (`model`) | Text-to-image | 1024x1024 | ~22-26 s | ~4,4 GiB | ~11 GB |
| `nf4` (`model`) | Edicion de 1 imagen | 1024x1024 | ~46 s | 5,25 GiB | 11,5 GB |
| `fp8` (`stream`) | Edicion de 1 imagen | 1024x1024 | ~46 s | 3,25 GiB | 13,9 GB |
| `fp8` (`stream`) | Edicion de 3 imagenes | 864x1152 | ~101 s | 3,64 GiB | 13,4 GB |
| `fp8` (`stream`) | Edicion de 5 imagenes | 816x1088 | ~149 s | 4,10 GiB | 13,4 GB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,25-4,10 GiB en modo `fp8` con offload en streaming; hasta 5,25 GiB en modo `nf4` para edicion de una imagen.
- RAM del sistema: aproximadamente 11-14 GB segun el modo; el modo `fp8` con 5 imagenes requiere unos 13,4 GB.
- GPU recomendadas: NVIDIA RTX 3060 Laptop (probada), y por extension cualquier GPU consumer con 6 GB o mas (RTX 3060 de escritorio, RTX 4060, RTX 2070). Para produccion con mayor throughput, A100 o H100 no son necesarias para esta variante, pero permitirian evitar el offload.
- Cabe en GPU consumer: si, el objetivo declarado es 6 GB de VRAM.
- Opciones de despliegue: `diffusers` 0.42.1 con `BriaFibo2Pipeline`, `bitsandbytes` 0.50.2 para NF4, `accelerate` 1.15.0 para offload. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Entorno probado: Python 3.11, `torch==2.15.0+cu132`, `torchvision==0.29.2+cu132`, `transformers==5.22.1`, `safetensors==0.8.0`, CUDA 13.
- Recomendacion: definir `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` antes de importar `torch` para evitar fragmentacion cerca del limite de 6 GB.
- Advertencia tecnica: no combinar `enable_group_offload` con pesos de 4 bits de `bitsandbytes` (provoca acceso ilegal a memoria CUDA); para multi-imagen usar el transformer `fp8` con `enable_layerwise_casting` y mantener el text encoder de 4 bits en GPU solo durante la codificacion del prompt.
- Latencia y throughput: ver tabla de benchmarks; el throughput no se documenta de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fibo-2.0-edit-turbo-6GB-VRAM (esta ficha) | no disponible | ~1 MP | NF4, FP8 | CC BY-NC 4.0 (`bria-fibo`) | Hugging Face, diffusers |
| briaai/Fibo-2.0-edit-turbo (original) | no disponible | ~1 MP | `bf16` | `bria-fibo` (no comercial) | Hugging Face, gated |
| Alternativas de edicion de imagen de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se limita al modelo original del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivan de `bria-fibo` / CC BY-NC 4.0; el uso comercial requiere un acuerdo separado con BRIA AI.
- Solo ingles: los prompts deben formularse en ingles segun la model card.
- La cuantizacion NF4 y FP8 puede degradar la calidad de salida respecto a los pesos `bf16` originales; la model card no cuantifica esa perdida.
- Riesgo de alucinacion visual: como modelo generativo de imagen, puede introducir elementos no solicitados o alterar regiones no deseadas.
- Restricciones de memoria: cerca del limite de 6 GB es necesario el ajuste de `expandable_segments`; combinar group offload con pesos de 4 bits provoca errores CUDA.
- Dependencia de versiones concretas de `diffusers`, `transformers`, `bitsandbytes` y `torch`; otras combinaciones pueden no funcionar.
- El modelo base esta en acceso restringido (gated) en Hugging Face, lo que afecta a la reproduccion de las conversiones.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no descritos, pueden aparecer sesgos de representacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de los pesos publicados.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/userisnotavailable/Fibo-2.0-edit-turbo-6GB-VRAM
- Modelo base en Hugging Face: https://huggingface.co/briaai/Fibo-2.0-edit-turbo
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.en
- Licencia comercial de BRIA: https://platform.bria.ai/licensing/pricing?model=fibo-2
