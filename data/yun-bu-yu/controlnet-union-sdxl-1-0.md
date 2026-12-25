# YUN-BU-YU/controlnet-union-sdxl-1.0

## Resumen

ControlNet++ (controlnet-union-sdxl-1.0) es un modelo ControlNet «todo en uno» para Stable Diffusion XL, publicado por el autor YUN-BU-YU (repositorio espejo del proyecto ControlNetPlus de xinsir6). Extiende la arquitectura ControlNet original para soportar más de diez tipos de condicionamiento de imagen (pose, profundidad, Canny, lineart, anime lineart, tile, inpainting, outpainting, entre otros) con un único conjunto de parámetros, evitando mantener un ControlNet independiente por cada condición. El repositorio indica aproximadamente 1.256 millones de parámetros y un tamaño de 5,0 GB en formato safetensors, compatible con la librería diffusers.

La relevancia del modelo radica en que resuelve el problema de fragmentación y coste computacional de los ControlNet tradicionales: en lugar de cargar varios módulos para combinar condiciones, utiliza un único codificador de condiciones y aprende la fusión de múltiples condiciones durante el entrenamiento, sin incrementar de forma notable el número de parámetros ni el cómputo respecto a un ControlNet estándar. La versión «ProMax» anunciada en la model card añade doce condiciones de control y cinco funciones avanzadas de edición (tile deblur, tile variation, tile super resolution, inpainting y outpainting).

Está pensado para generación y edición de imagen de alta resolución con SDXL en cualquier relación de aspecto (entrenamiento por buckets al estilo novelai), y es compatible con otros modelos SDXL de código abierto (BluePencilXL, CounterfeitXL) y con LoRA. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet sobre Stable Diffusion XL (red de condicionamiento con codificador de condiciones compartido y fusión aprendida de múltiples condiciones) |
| Parametros totales | 1.255.958.800 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; depende de la resolución de imagen y del pipeline SDXL) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (condicionamiento por prompt en texto; la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura ControlNet original y le añade dos módulos nuevos: uno que permite reutilizar los mismos parámetros de red para distintos tipos de condición de imagen, y otro que admite la entrada de múltiples condiciones simultáneas sin aumentar el coste de cómputo ni el número de parámetros, ya que todas las condiciones comparten el mismo codificador. Según la model card, la fusión de condiciones se aprende durante el entrenamiento, de modo que no es necesario ajustar hiperparámetros ni diseñar prompts específicos para combinar condiciones.

El entrenamiento emplea más de diez millones de imágenes de alta calidad con entrenamiento por buckets (al estilo novelai) para generar resoluciones altas en cualquier relación de aspecto, recaptioning de prompts con CogVLM para mejorar el seguimiento de instrucciones (similar a DALL·E 3), aumentación de datos, múltiples funciones de pérdida y resolución múltiple. La model card indica que el rendimiento en cada condición individual no sufre una degradación apreciable frente a entrenar ControlNet específicos por condición, y que el modelo es compatible con otros modelos SDXL open source y con LoRA. No se documenta el uso de RLHF o DPO (no aplica a un modelo de difusión de este tipo).

## Capacidades

- Generación de imagen texto-a-imagen condicionada por SDXL con ControlNet.
- Soporte de más de diez condiciones de control: OpenPose, Depth, Canny, Lineart, AnimeLineart y Tile, entre otras mencionadas en la model card.
- Generación con múltiples condiciones combinadas y fusión aprendida de las mismas.
- Edición avanzada en la versión ProMax: Tile Deblur, Tile Variation, Tile Super Resolution (ejemplo documentado de 1M a 9M de resolución), Image Inpainting e Image Outpainting.
- Generación de alta resolución en cualquier relación de aspecto mediante entrenamiento por buckets.
- Mejor seguimiento de prompts gracias al recaptioning con CogVLM.
- Compatibilidad con modelos SDXL de terceros (BluePencilXL, CounterfeitXL) y con LoRA.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-turno ni capacidades multilingües de texto.

## Casos de uso

- Generación de ilustraciones controladas por pose: usar un esqueleto OpenPose extraído de una foto para generar personajes en posiciones concretas, útil en cómics, storyboards y previsualización de animación.
- Control de profundidad para composición de escenas: a partir de un mapa de profundidad (Depth) se genera una imagen coherente con la geometría de la escena, adecuado para arquitectura, interiorismo y concept art.
- Replicación de bocetos con Lineart/AnimeLineart: convertir bocetos o dibujos lineales en imágenes terminadas, útil para ilustradores que quieren iterar sobre un diseño manteniendo el trazo original.
- Upscaling y mejora de detalle con Tile Super Resolution: ampliar imágenes de baja resolución (la model card documenta de 1M a 9M de píxeles) para impresión o posteriores retoques.
- Inpainting y outpainting para edición de imagen: completar o extender zonas de una imagen existente sin regenerar todo el lienzo, aplicable a retoque fotográfico y ampliación de encuadres.
- Combinación de múltiples condiciones en diseño gráfico: fusionar pose + depth + lineart en una sola generación para controlar simultáneamente postura, volumen y contorno, algo que con ControlNet clásicos exigiría cargar varios módulos.
- Compatibilidad con modelos SDXL comunitarios y LoRA: integrar el ControlNet en pipelines que ya usan BluePencilXL, CounterfeitXL u otros checkpoints SDXL sin reentrenar.
- Tile Deblur y Tile Variation: restaurar imágenes borrosas o generar variaciones locales para exploración creativa y generación de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona cualitativamente mejor rendimiento en control y aesthetic score frente a ControlNet independientes, pero no incluye tablas numéricas de métricas (FID, CLIP score, etc.) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un ControlNet SDXL de ~1,26 mil millones de parámetros en safetensors puede requerir varios GB de VRAM adicionales sobre el modelo base SDXL, y el repositorio ocupa 5,0 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: librería diffusers (etiqueta oficial del repositorio); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de difusión SDXL en el sentido habitual).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Múltiples condiciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ControlNet++ Union SDXL 1.0 (este modelo) | 1.255.958.800 | alta resolución, cualquier relación de aspecto (buckets) | Sí, más de 10 condiciones con fusión aprendida | Apache 2.0 | Hugging Face, diffusers |
| ControlNet SDXL individual (por condición) | no disponible | depende del pipeline SDXL | No, un módulo por condición | no disponible | no disponible |
| Modelos SDXL base | no disponible | no disponible | No aplica | no disponible | no disponible |

No se dispone de datos cuantitativos de los modelos comparables en la información proporcionada; la comparativa se limita a características estructurales documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al depender de SDXL y de un dataset de más de 10 millones de imágenes, hereda los sesgos del modelo base y del dataset, que no se describen.
- Riesgo de alucinación: no aplica en el sentido de texto; en imagen existe riesgo de artefactos y de fidelidad imperfecta a la condición de control, no cuantificado.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el seguimiento de prompts depende del codificador de texto de SDXL.
- Restricciones de licencia: la licencia es Apache 2.0, por lo que el uso comercial está permitido con atribución y aviso de licencia; deben respetarse además las licencias del modelo base SDXL y de los checkpoints compatibles.
- La model card indica que el entrenamiento de la versión SD3 se detuvo por falta de recursos de GPU; no hay garantía de actualizaciones futuras.
- El repositorio pertenece a YUN-BU-YU y la model card remite al repositorio original de xinsir6 (xinsir/controlnet-union-sdxl-1.0); conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se publican benchmarks cuantitativos, por lo que las afirmaciones de superioridad son cualitativas.

## Enlaces

- Hugging Face: https://huggingface.co/YUN-BU-YU/controlnet-union-sdxl-1.0
- Repositorio original en Hugging Face: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- Repositorio GitHub con scripts de inferencia: https://github.com/xinsir6/ControlNetPlus/tree/main
