# turkishai/Trendyol-Vision-Master

## Resumen

Trendyol-Vision-Master es un modelo de visión-lenguaje (VLM) de 27.356 millones de parámetros, obtenido mediante ajuste fino completo (SFT) de Qwen/Qwen3.5-27B sobre datos multimodales del catálogo de Trendyol. La réplica publicada bajo el perfil turkishai conserva los pesos de la versión original Trendyol/Trendyol-Vision-Master, que se distribuye con licencia CC BY 4.0.

El modelo resuelve tareas de calidad y moderación de catálogo de comercio electrónico: entiende conjuntamente imágenes de producto, títulos y metadatos para producir decisiones estructuradas o texto, como detección de categoría, verificación de marca, similitud de producto, extracción de atributos, generación de títulos, moderación de contenido y otros enriquecimientos de catálogo.

Su relevancia actual reside en que aplica un VLM de escala 27B a flujos de catálogo reales, frente a la variante más ligera Trendyol-Vision-Flash, y conserva capacidades generales más fuertes para casos críticos o difíciles (especialmente la detección de categoría).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-27B (basado en Qwen/Qwen3.5-27B) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Turco (principal), inglés (secundario) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (biblioteca transformers) |
| Modalidades | Imagen + texto (soporte multi-imagen) |
| Modo thinking | Desactivado en inferencia (`enable_thinking: False`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Trendyol-Vision-Master parte de Qwen/Qwen3.5-27B, un modelo de visión-lenguaje de 27B de parámetros, y se entrena mediante SFT completo (full SFT) sobre datos multimodales del catálogo de Trendyol. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

Se destaca que el modelo opera con el modo thinking desactivado en inferencia (`enable_thinking: False`), es decir, la model card menciona las etiquetas think pero no se usan en producción.

## Capacidades

- Comprensión conjunta de imagen de producto, título y metadatos.
- Detección de categoría: selecciona el índice de la opción más adecuada de entre las proporcionadas en el prompt (imagen + título); devuelve el índice, no el nombre libre de la categoría.
- Similitud de producto: decide si dos anuncios (imágenes y títulos) corresponden al mismo SKU.
- Detección de marca a partir de imágenes de producto, con categoría opcional.
- Extracción de atributos estructurados, marcas, títulos y descripciones a partir de imágenes de producto.
- Moderación de contenido inseguro o contrario a políticas.
- Soporte multi-imagen.
- Capacidades generales más fuertes que la variante Flash, orientadas a casos críticos o difíciles.

## Casos de uso

- Detección de categoría en catálogo: el modelo recibe imagen y título del producto junto con una lista numerada de categorías candidatas y responde con el índice elegido. Es adecuado porque se ha entrenado y validado en producción para los patrones de prompt exactos y el indexado de opciones.
- Enriquecimiento de catálogo a gran escala: extracción de atributos estructurados, marcas y descripciones a partir de imágenes de producto, integrándose en flujos de catálogo operativos.
- Verificación de marca: inferir la marca directamente de la imagen del producto (con categoría opcional) para comprobar que coincide con la declarada en el título.
- Detección de duplicados y consolidación de SKU: comparar dos anuncios ( imágenes y títulos) para decidir si son el mismo producto, útil en la deduplicación de listados.
- Moderación de contenido: filtrar listados que contengan contenido inseguro o que violen las políticas de la plataforma, proporcionando una decisión estructurada.
- Generación de títulos y descripciones: producir títulos y captions a partir de imágenes de producto para completar o estandarizar listados.
- Investigación y evaluación: uso como base en estudios sobre modelos multimodales en el dominio de comercio electrónico y turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 27.356 millones de parámetros en safetensors (repo de 54,7 GB), se requiere una GPU de gran capacidad; el dato exacto por cuantización no está publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la información.
- Opciones de despliegue: la model card indica transformers como biblioteca y etiqueta endpoints_compatible; no se listan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trendyol-Vision-Master | 27.356M | No disponible | No disponible | CC BY 4.0 | Hugging Face (adaptación de turkishai y versión original Trendyol) |
| Trendyol-Vision-Flash | No disponible | No disponible | No disponible | No disponible | Hugging Face (Trendyol/Trendyol-Vision-Flash) |
| Qwen/Qwen3.5-27B (base) | 27B (aproximado) | No disponible | No disponible | No disponible | Hugging Face |

La diferencia funcional documentada entre Master y Flash es que Master es el VLM experto más grande para casos críticos o difíciles (en especial detección de categoría) y conserva capacidades generales más fuertes, mientras que Flash está pensado para cargas de alto tráfico en una sola GPU. No se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- No está destinado a chat abierto general, consejo médico o legal, vigilancia ni a usos descritos en las consideraciones éticas de la model card.
- El detalle de conducta en detección de categoría exige respuestas con índices; el modelo devuelve el índice de la opción, no un nombre libre de categoría.
- El modo thinking está desactivado en inferencia (`enable_thinking: False`).
- Restricción de idioma: turco principal e inglés secundario; el comportamiento en otros idiomas no está documentado.
- Licencia CC BY 4.0: permite uso comercial con atribución (CC BY 4.0), pero debe citarse la obra original.
- Riesgo de alucinación en atributos extraídos o marcas inferidas: la información disponible no documenta tasas de error.
- En esta réplica de turkishai los ejemplos e imágenes los preparó Turkish AI, pero los pesos son los del modelo original; para citas debe usarse la obra original.
- El número de descargas y likes es bajo (44 descargas, 0 likes), lo que limita la evidencia comunitaria de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/Trendyol-Vision-Master
- Modelo original en Hugging Face: https://huggingface.co/Trendyol/Trendyol-Vision-Master
- Versión concreta del modelo original: https://huggingface.co/Trendyol/Trendyol-Vision-Master/tree/0e8a53099965b42ffccd2c4e50aad21eab67f5a6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo Flash: https://huggingface.co/Trendyol/Trendyol-Vision-Flash
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/trendyol-vision-master.html
- Tarjeta de prueba (ancla): https://turkishai-blog.static.hf.space/kartlar/trendyol-vision-master.html#dene
- Post relacionado: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Otros modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset mencionado: https://huggingface.co/datasets/alpsei/coco-2017-turkish-35k
- Licencia: https://creativecommons.org/licenses/by/4.0/
- Imagen de la tarjeta: https://huggingface.co/spaces/turkishai/blog/resolve/9203a4ac727b2da8c171c73e9e2f2e85494c8cd9/assets/kartlar/trendyol-vision-master.webp
