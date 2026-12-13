# thomasjvu/pixel-inkling-v4-mini

## Resumen

Pixel-Inkling v4 Mini es un ajuste fino del modelo vision-lenguaje `thinkingmachines/Inkling-2-Mini` (26.386.412.544 parametros) especializado en generar arte pixelado mediante programas. En lugar de producir directamente una imagen, el modelo escribe programas en `PixelCanvas`, un pequeno lenguaje de dibujo en Python ejecutado en sandbox, que al ejecutarse genera la imagen final. Este enfoque permite cubrir personajes y paisajes de 32, 64 y 128 px, asi como animaciones de 4 fotogramas, con un unico modelo.

Lo desarrolla thomasjvu para la White Circle Halo Competition (pista `ft-inkling`). Los pesos publicados son tres adaptadores LoRA de la version v4 fusionados sobre el modelo v2 (`thomasjvu/pixel-inkling-v2-mini`), que a su vez parte de Inkling-2-Mini. El modelo esta entrenado con SFT, SFT-VLM y GRPO offline sobre un conjunto pequeno de ejemplos curados y sinteticos.

Es relevante como ejemplo de post-entrenamiento multimodal orientado a una tarea muy concreta (generacion de pixel art programatica) con recursos limitados (una sola GPU H200) y licencia Apache 2.0, lo que facilita su reutilizacion e inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (hereda la de `thinkingmachines/Inkling-2-Mini`); detalles internos no disponibles |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un VLM de aproximadamente 26.400 millones de parametros. Sobre esa base se aplicaron tres adaptadores LoRA (v4) que se fusionaron con el modelo v2 previo. La innovacion principal no esta en la arquitectura sino en el paradigma de salida: el modelo genera codigo en `PixelCanvas` (`pixel_inkling/canvas.py`), un lenguaje de dibujo Python en sandbox, y la imagen se obtiene al ejecutar ese programa. Esto unifica la generacion de personajes, paisajes y animaciones bajo una misma interfaz.

El entrenamiento consta de tres etapas, todas ejecutadas en 1x H200 con Halo 1.3.0: (1) SFT con 386 filas durante 3 epocas y learning rate 6e-5, de las cuales 266 son programas nuevos generados con un bucle dibujar-renderizar-criticar-redibujar (artista `gpt-6-luna`, juez `gpt-5.4-mini`) y 120 son repeticiones de filas previas; (2) SFT-VLM con 22 ejemplos donde el modelo observa su propio render y lo redibuja (learning rate 5e-5); (3) GRPO offline con 64 prompts x 6 rollouts, `loss_type: dapo`, `kl_beta: 0.04` y learning rate 8e-6, con una recompensa que combina un juez de vision (35%), puntuaciones de politica de White Circle (25%) y la puntuacion de sandbox, craft y CLIP (40%).

## Capacidades

- Generacion de arte pixelado mediante programas `PixelCanvas` ejecutables en sandbox.
- Dibujo de personajes y paisajes en 32, 64 y 128 px.
- Generacion de animaciones de 4 fotogramas.
- Razonamiento visual sobre sus propios renders (capacidad SFT-VLM: mirar y redibujar).
- Respuesta a preguntas generales de matematicas y Python (mantiene capacidad del modelo base: 100% en QA general segun la model card).
- Conversacion multimodal imagen-texto (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de sprites para videojuegos: el modelo produce programas `PixelCanvas` que renderizan personajes de 32, 64 y 128 px, integrables en pipelines de assets para juegos indie.
- Creacion de animaciones de 4 fotogramas: util para prototipado rapido de animaciones de personajes o efectos, con una tasa de ejecucion del 100% en animaciones segun la model card.
- Paisajes y escenas pixeladas: genera fondos de 64 px y escenas de 128 px para juegos o ilustracion, con tasas de ejecucion del 93,75% global.
- Herramienta educativa de programacion grafica: al emitir codigo Python ejecutable, sirve para ensenar conceptos de dibujo programatico y sandboxing.
- Generacion reproducible de arte: al ser programas deterministas, los resultados son auditables y versionables, a diferencia de la generacion directa de imagen.
- Asistente creativo con auto-correccion: el modelo puede mirar su propio render y redibujar (capacidad SFT-VLM), util en flujos iterativos de diseno.
- Evaluacion de modelos VLM en tareas de codigo visual: sirve como referencia para investigacion en post-entrenamiento con GRPO offline sobre tareas graficas.

## Benchmarks y rendimiento

Resultados de la model card en prompts de test sin solapamiento con entrenamiento (1x H200, 3 semillas 42, 43, 44, `max_new_tokens=2048`, `temperature=0.6`, `reasoning_effort=low`). La metrica compuesta va de 0 a 1 y combina ejecucion del programa, checks de craft y coincidencia CLIP.

| Medida | n | Base | v2 | v4 |
|---|---:|---:|---:|---:|
| Compuesta personajes + paisajes | 144 | 0,1596 | 0,7968 | 0,7448 |
| Compuesta personajes | 72 | 0,2475 | 0,8604 | 0,7911 |
| Compuesta paisajes 64 px | 42 | 0,0503 | 0,7862 | 0,7515 |
| Compuesta escenas 128 px | 30 | 0,1014 | 0,6590 | 0,6244 |
| Personajes + paisajes que ejecutan | 144 | 20,14% | 95,14% | 93,75% |
| Animaciones que ejecutan | 20 | 35% | 95% | 100% |
| CLIP animaciones | 20 | 0,2459 | 0,6226 | 0,6617 |
| QA general de matematicas y Python | 30 | 100% | 96,67% | 100% |

Nota: v2 supera a v4 en las pruebas de imagen; v4 se selecciono por su sombreado, atmosfera y mejores animaciones. Las primeras cinco filas usaron system prompt v2 para base y v4; v2 se puntuo con el system prompt original. No se midieron rigs RPG ni hojas de 4 direcciones en v4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 26.386 millones de parametros, en FP16 requiere aproximadamente 52,8 GB (coincide con el tamano del repo); en cuantizacion de 8 bits rondaria 26-27 GB y en 4 bits unos 13-14 GB, aunque no se han publicado pesos cuantizados.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 80 GB, H100 80 GB para FP16.
- GPU de consumo: en FP16 no cabe en RTX 4090 (24 GB); en cuantizacion 4 bits podria caber en RTX 4090 o RTX 3090, aunque no hay pesos GGUF publicados.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel-Inkling v4 Mini | 26.386.412.544 | no disponible | Pixel art via programas `PixelCanvas` | Apache 2.0 | Hugging Face |
| Pixel-Inkling v2 Mini | no disponible | no disponible | Version previa, mejor compuesta en imagen | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | ~26.400 M (segun este modelo) | no disponible | VLM general | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de pixel art programatico en la informacion proporcionada.

## Limitaciones y advertencias

- Las escenas de 128 px solo ejecutan correctamente el 80% de las veces (n=30).
- v4 rinde peor que v2 en las pruebas compuestas de imagen (personajes, paisajes y escenas), aunque se selecciono por sombreado, atmosfera y animaciones.
- No se midieron las tasas de aprobacion de White Circle en los conjuntos de test.
- No se midieron rigs RPG ni hojas de 4 direcciones en v4.
- El entrenamiento se hizo sobre un conjunto muy pequeno (386 filas SFT, 22 SFT-VLM, 64 prompts GRPO), lo que limita la generalizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados y contexto maximo no disponibles; pueden limitar el uso en produccion multilingue o con contexto largo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El modelo depende de un sandbox Python (`PixelCanvas`); en produccion es imprescindible aislar la ejecucion del codigo generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasjvu/pixel-inkling-v4-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo v2 previo: https://huggingface.co/thomasjvu/pixel-inkling-v2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/thomasjvu/pixel-inkling-canvas-v1
- Aplicacion de demostracion: https://pixel-inkling-playground.lovable.app
- Modelo CLIP de evaluacion: https://huggingface.co/openai/clip-vit-large-patch14-336
