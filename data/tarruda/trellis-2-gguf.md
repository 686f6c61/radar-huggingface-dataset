# tarruda/trellis.2-gguf

## Resumen

TRELLIS.2-gguf es una conversión a formato GGUF de los pesos del modelo TRELLIS.2 (microsoft/TRELLIS.2-4B) para su uso con el motor de inferencia llamp.cpp. Se trata de un modelo de generación de mallas 3D a partir de una imagen (image-to-3D), que separa los componentes de estructura dispersa, forma y textura en flujos independientes para permitir la generación a resoluciones de 512 o 1024.

El modelo base, TRELLIS.2-4B de Microsoft, emplea una arquitectura de campo de flujo estructurado (structured flow) con representación dispersa (sparse structure), junto con tres decodificadores y modelos de condicionamiento de imagen (BiRefNet para segmentación y DINOv3 como encoder visual). La conversión realizada por tarruda pliega la normalización dentro de la red de preprocesamiento de imagen y cuantiza determinados tensores para reducir el peso del repositorio a 8,5 GB.

Es relevante porque facilita el despliegue de generación 3D de alta calidad en entornos con recursos limitados mediante GGUF, un formato ampliamente soportado por motores ligeros como llama.cpp y derivados. No obstante, el repositorio tiene un uso muy incipiente (16 descargas, 0 likes) y no dispone de documentación de rendimiento ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo de flujo estructurado con representacion dispersa (sparse structure flow), tres decodificadores y modelos de condicionamiento de imagen (BiRefNet + DINOv3 ViT-Large) |
| Parametros totales | 220.674.162 (metadatos del Hub; el modelo base TRELLIS.2-4B indica 4B en su nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion selectiva de tensores (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles (modelo image-to-3D, sin procesamiento de lenguaje) |
| Licencia | mit-and-dinov3 (MIT para TRELLIS.2, TRELLIS y BiRefNet; licencia DINOv3 separada para el encoder) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de TRELLIS.2: un flujo de estructura dispersa (sparse structure flow) que genera una representación 3D dispersa a partir de la imagen de entrada, seguido de decodificadores específicos para forma y textura. La conversión a GGUF separa explícitamente los componentes de estructura dispersa, forma y textura, y ofrece dos perfiles de resolución (512 y 1024) que comparten el flujo de estructura dispersa, los tres decodificadores y los modelos de condicionamiento de imagen.

El condicionamiento visual combina BiRefNet (segmentación de primer plano) y DINOv3 ViT-Large (encoder visual), con la normalización plegada en la red de preprocesamiento de imagen durante la conversión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card del repositorio GGUF no los detalla.

## Capacidades

- Generación de mallas 3D a partir de una única imagen (image-to-3D).
- Generación a dos resoluciones configurables: 512 y 1024.
- Separación de componentes de estructura dispersa, forma y textura para control granular del pipeline.
- Segmentación automática del objeto de interés mediante BiRefNet.
- Codificación visual de la imagen de entrada mediante DINOv3 ViT-Large.
- Inferencia mediante el motor llamp.cpp en formato GGUF.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual-3D).

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de una foto o render de un objeto, el modelo genera una malla con textura a resolución 512 para iterar diseños antes de pasar a modelado manual.
- Catálogos de comercio electrónico en 3D: convertir fotografías de producto en modelos 3D visualizables en visores web, usando el perfil de 512 para carga rápida y el de 1024 para vistas detalladas.
- Realidad aumentada en dispositivos móviles: generar modelos 3D ligeros a partir de imágenes de referencia para superponerlos en escenas AR, aprovechando el formato GGUF para despliegue en entornos con recursos limitados.
- Generación de assets para impresión 3D: producir mallas de objetos cotidianos a partir de una fotografía como punto de partida para retoque posterior en software de modelado.
- Automatización de pipelines de contenido 3D: integrar el modelo en un flujo que reciba imágenes por lotes y genere mallas con textura mediante llamp.cpp, reduciendo el coste frente a soluciones en la nube.
- Investigación en reconstrucción 3D monocular: emplear los componentes separados (estructura, forma, textura) para estudiar y comparar cada etapa del pipeline de generación.
- Demostraciones educativas de generación 3D: mostrar el funcionamiento de flujos de estructura dispersa y decodificadores en entornos con GPU de gama media gracias a la cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,5 GB en disco, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, y previsiblemente más para los buffers de inferencia a resolución 1024.
- GPU recomendadas: no disponibles; por el tamaño del repositorio (8,5 GB) y la naturaleza del modelo base (TRELLIS.2-4B), se necesitarán GPU con al menos 12-16 GB de VRAM para el perfil de 512 y más para el de 1024.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF y la cuantización selectiva apuntan a que podría ejecutarse en GPU de gama alta de consumo (RTX 4090, 24 GB), pero no hay datos oficiales.
- Opciones de despliegue: llamp.cpp (motor indicado en las etiquetas del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-gguf (este) | 220.674.162 (metadatos) | no disponible | GGUF | mit-and-dinov3 | Hugging Face (16 descargas) |
| microsoft/TRELLIS.2-4B | 4B (segun nombre) | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| microsoft/TRELLIS-image-large | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos image-to-3D comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente y con adopción mínima (16 descargas, 0 likes), sin validación comunitaria ni resultados de benchmarks publicados.
- La licencia es compuesta: MIT para TRELLIS.2, TRELLIS y BiRefNet, pero el encoder DINOv3 está sujeto a una licencia separada que debe revisarse antes de uso comercial.
- Al ser un modelo image-to-3D, no procesa texto ni idiomas; no es adecuado para tareas de lenguaje.
- No se especifican los niveles de cuantización aplicados ni su impacto en la calidad de la malla generada.
- Riesgo de artefactos geométricos y texturas inconsistentes inherente a la generación 3D monocular, aunque no se documentan tasas de error.
- La resolución máxima documentada es 1024; no hay información sobre comportamiento con imágenes de entrada de alta complejidad o múltiples objetos.
- El repositorio depende de llamp.cpp, un motor poco extendido; la compatibilidad con otros runners GGUF no está garantizada.
- No hay información sobre sesgos del modelo ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarruda/trellis.2-gguf
- Modelo base TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- Modelo base TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
- Modelo base BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Encoder DINOv3: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m/blob/main/LICENSE.md
