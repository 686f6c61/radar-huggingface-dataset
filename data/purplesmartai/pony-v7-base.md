# purplesmartai/pony-v7-base

## Resumen

Pony V7 Base es un modelo de generación de imágenes text-to-image desarrollado por purplesmartai (el equipo detrás de la serie Pony), especializado en la generación de personajes de estilos muy diversos: humanoides, antropomórficos (anthro), feral y otros. Está construido sobre la arquitectura AuraFlow, un transformer de difusión de tipo flow-matching, y se distribuye a través de Hugging Face con la librería diffusers y el pipeline `AuraFlowPipeline`. El modelo cuenta con aproximadamente 6.858 millones de parámetros (6,86 B) en formato safetensors, y el repositorio completo ocupa 60,8 GB, incluyendo variantes GGUF, safetensors de archivo único, recursos para entrenamiento de LoRAs y workflows de ComfyUI.

La propuesta de valor de V7 frente a su predecesor (V6) se centra en una comprensión mucho más sólida de los prompts —especialmente en información espacial y escenas con múltiples personajes—, un mejor soporte de fondos, mayor realismo out-of-the-box, capacidad para generar imágenes muy oscuras y muy claras, y resolución de hasta 1536×1536 píxeles. El modelo está entrenado con una combinación de prompts en lenguaje natural y etiquetas, y reconoce un amplio catálogo de personajes populares y de nicho.

Es relevante ahora porque representa uno de los pocos modelos abiertos de generación de personajes con arquitectura AuraFlow, con un ecosistema de herramientas (GGUF, LoRA training con SimpleTuner, nodos de ComfyUI) y una licencia propia (pony-license) que conviene revisar antes de cualquier uso comercial. El modelo se publicó el 22 de octubre de 2025 y se actualizó el 26 de octubre de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AuraFlow (transformer de difusión, flow-matching) |
| Parametros totales | 6.858.605.568 (~6,86 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | GGUF (Q8_0 recomendado por el autor para mejor equilibrio calidad/tamaño); safetensors en precisión completa |
| Idiomas soportados | No disponible (los prompts se documentan en inglés) |
| Licencia | pony-license (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Pony V7 se basa en AuraFlow, la arquitectura de difusión de tipo flow-matching desarrollada por FAL.ai (con Simo Ryu entre sus creadores, citado en los agradecimientos). Se trata de un transformer de difusión que sustituye el enfoque clásico de DDPM por un esquema de flow-matching, integrado en diffusers mediante `AuraFlowPipeline`. El modelo no es un LLM ni un modelo multimodal de lenguaje: es exclusivamente text-to-image, por lo que no dispone de ventana de contexto en el sentido habitual.

El entrenamiento se realizó sobre aproximadamente 10 millones de imágenes seleccionadas y clasificadas estéticamente a partir de un superconjunto de más de 30 millones, con una proporción aproximada 1:1 entre datasets de anime/cartoon/furry/pony y 1:1 entre las categorías safe/questionable/explicit. El 100 % de las imágenes fueron etiquetadas y captionadas con descripciones detalladas de alta calidad. Todas las imágenes se usaron con captions y tags simultáneamente; se eliminaron nombres de artistas y se filtró el material según el programa opt-in/opt-out del autor, además de descartar contenido explícito inapropiado. No se documentan fases de RLHF o DPO (no aplicables a un modelo de difusión en este contexto).

Como innovaciones destacables, el modelo combina entrenamiento con lenguaje natural y tags, admite resoluciones de 768 a 1536 px con al menos 30 pasos de inferencia recomendados, e incluye un nodo personalizado `PonyNoise` para selección de ruido en GPU/CPU dentro de ComfyUI. El autor advierte que el prompting con tags especiales (`score_X`, `style_cluster_x`, `source_X`) puede ser inconsistente en V7 y que se está trabajando en una versión V7.1 para corregirlo.

## Capacidades

- Generación de imágenes text-to-image de personajes en múltiples estilos y especies: humanoides, anthro, feral y otros.
- Comprensión reforzada de prompts en lenguaje natural, especialmente en información espacial y escenas con múltiples personajes.
- Generación y uso de fondos junto al personaje, con soporte mejorado de realismo out-of-the-box.
- Generación de imágenes muy oscuras y muy claras (rango tonal amplio).
- Resolución de salida configurable entre 768 px y 1536 px (hasta 1536×1536).
- Reconocimiento de un catálogo amplio de personajes populares y de nicho, incluyendo series conocidas.
- Soporte mixto de prompts en lenguaje natural y tags, con posibilidad de reforzar tags al final del prompt.
- No soporta generación de texto; de hecho, su capacidad de renderizar texto está degradada respecto a AuraFlow base.
- No dispone de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje ni un agente).

## Casos de uso

- Generación de personajes para videojuegos indie: el modelo permite crear concept art de personajes humanoides y anthro con descripciones en lenguaje natural, útil para prototipado rápido de elencos y variantes de diseño.
- Ilustración para ficción y webcómics: con soporte de escenas multi-personaje y fondos, se puede usar para generar viñetas o ilustraciones de personajes recurrentes manteniendo coherencia de estilo mediante LoRAs entrenadas con SimpleTuner.
- Creación de avatares y personajes para plataformas conversacionales: el modelo alimenta la plataforma Fictional (multimodal, con texto, imagen y voz), por lo que encaja en pipelines de generación de retratos y expresiones de personajes.
- Producción de arte conceptual con control de iluminación: la capacidad de generar imágenes muy oscuras y muy claras resulta útil para escenas nocturnas, interiores con poca luz o composiciones de alto contraste.
- Flujos de trabajo en ComfyUI: el repositorio incluye workflows de ejemplo para inferencia estándar y con GGUF, lo que permite integrar el modelo en pipelines nodales con control fino de ruido mediante el nodo `PonyNoise`.
- Despliegue en hardware limitado: las variantes GGUF (Q8_0 recomendado) permiten ejecutar el modelo en GPUs de consumo con VRAM reducida, facilitando su uso en estaciones de trabajo locales.
- Entrenamiento de LoRAs de estilo o personaje: el repositorio documenta el entrenamiento con SimpleTuner, orientado a estudios pequeños que quieran especializar el modelo en una IP o estética concreta.
- Investigación en generación de personajes: la combinación de captions detalladas y tags, junto con la Colab de captioning publicada, facilita experimentos de alineación prompt-imagen y análisis de sesgos en datasets de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~6,86 B de parámetros en safetensors de precisión completa, el peso del modelo ronda los 13-14 GB en fp16, por lo que se necesita margen adicional para activaciones y el VAE.
- Las variantes GGUF permiten reducir el uso de VRAM; el autor recomienda Q8_0 como mejor equilibrio calidad/tamaño.
- GPU recomendadas: no especificadas por el autor; por tamaño, GPUs de 24 GB (RTX 4090, A10G) o superiores (A100, H100) son adecuadas para resolución alta (hasta 1536×1536).
- Cabe en GPU de consumo con cuantización GGUF; el grado exacto depende de la variante y la resolución.
- Opciones de despliegue: diffusers (`AuraFlowPipeline`), ComfyUI (workflows estándar y GGUF incluidos), llama.cpp/GGUF para las variantes cuantizadas.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de inferencia recomendada: resolución entre 768 y 1536 px, con al menos 30 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony V7 Base | ~6,86 B | AuraFlow (flow-matching) | Hasta 1536×1536 px | pony-license | Hugging Face (safetensors, GGUF) |
| AuraFlow (base) | No disponible en la información | AuraFlow | No disponible | No disponible | Hugging Face / diffusers |
| Pony V6 | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face (serie Pony) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No soporta generación de texto y su capacidad para renderizar texto está degradada respecto a AuraFlow base.
- Los tags especiales (incluidos los de calidad como `score_9`) tienen un rendimiento mucho más débil que en V6; el autor advierte que pueden no mejorar los resultados y que se trabaja en V7.1.
- El prompting con tags especiales (`score_X`, `style_cluster_x`, `source_X`) puede ser inconsistente en esta versión.
- Los detalles pequeños, y especialmente los rostros, pueden degradarse significativamente según el estilo.
- El reconocimiento de algunos personajes de V6 puede haberse reducido, aunque el conocimiento general se ha ampliado.
- Riesgo de sesgos derivado del dataset: proporciones fijas de categorías safe/questionable/explicit y filtrado de contenido explícito inapropiado, pero sin auditoría de sesgos documentada.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir atributos, anatomías o composiciones incorrectas, especialmente en escenas complejas.
- Licencia pony-license (license: other): es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que no es una licencia estándar tipo Apache o MIT.
- El modelo está pensado para personajes y estilos concretos; su uso fuera de ese dominio (por ejemplo, fotografía realista genérica) puede dar resultados inferiores.
- No se documentan idiomas soportados para los prompts; la documentación y los ejemplos están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/purplesmartai/pony-v7-base
- Artículo del autor sobre el retraso de V7: https://civitai.com/articles/19986
- Plataforma Fictional: https://fictional.ai
- App iOS de Fictional: https://apps.apple.com/us/app/fictional/id6739802573
- App Android de Fictional: https://play.google.com/store/apps/details?id=ai.fictional.app
- Servidor de Discord: https://discord.gg/pYsdjMfu3q
- Colab de captioning: https://colab.research.google.com/drive/19PG-0ltob8EynxUZSwOdjMFmqyJ7ZOCB
- Runpod: https://runpod.io/?utm_source=purplesmartai
- Piclumen: https://www.piclumen.com/
- Repositorio de City96 (soporte GGUF): https://github.com/city96
- Documentación de diffusers: https://huggingface.co/docs/diffusers/en/index
