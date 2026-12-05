# tencent/WeMM-Decision-35B-A3B

## Resumen

WeMM-Decision-35B-A3B es un modelo multimodal desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/WeMM-Decision-35B-A3B`. Está orientado a tareas de extracción de características y de conversión imagen-texto a texto (`image-text-to-text`), lo que lo sitúa en la categoría de modelos visión-lenguaje con capacidad conversacional. Su arquitectura declarada es `qwen3_5_moe`, es decir, un transformer de mezcla de expertos (MoE) construido sobre la familia Qwen 3.5, con un total de 34.598.622.576 parámetros (aproximadamente 34,6 mil millones).

El sufijo "A3B" del nombre sugiere, siguiendo la convención habitual en modelos MoE de la familia Qwen, un cómputo de aproximadamente 3 mil millones de parámetros activos por token, aunque este dato no aparece confirmado de forma explícita en la información disponible. El modelo se distribuye en formato safetensors con código personalizado (`custom_code`) y requiere `transformers` para su carga, lo que implica que no es un transformer estándar cargable sin más.

La relevancia del modelo radica en su combinación de escala (34,6B parámetros totales), naturaleza multimodal (entrada imagen-texto) y licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, el acceso está restringido (gated) y el repositorio no registra descargas ni interacciones en el momento de la consulta, lo que sugiere una publicación reciente o de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE multimodal) |
| Parametros totales | 34.598.622.576 (~34,6B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5_moe`, lo que indica un transformer de mezcla de expertos basado en la familia Qwen 3.5. Este tipo de arquitectura activa únicamente un subconjunto de parámetros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total. El modelo incorpora capacidades multimodales (procesa imagen y texto como entrada), tal como refleja su pipeline `image-text-to-text`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El repositorio incluye código personalizado (`custom_code`), lo que implica que la implementación de la arquitectura no es la estándar de `transformers` y requiere confiar en el código publicado por el autor para su carga y ejecución.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`).
- Procesamiento conjunto de imagen y texto como entrada (`image-text-to-text`), lo que habilita tareas de descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Extracción de características (`feature-extraction`), útil para tareas de representación y embeddings.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes: el modelo puede generar descripciones textuales de imágenes para accesibilidad, catalogación de activos digitales o generación de metadatos en plataformas de contenido.
- Respuesta a preguntas visuales (VQA): útil en asistentes que reciben una imagen y una pregunta del usuario y deben responder con texto, por ejemplo en soporte técnico con capturas de pantalla.
- Extracción de información de documentos escaneados: al combinar entrada imagen-texto, puede procesar facturas, formularios o tickets y devolver texto estructurado.
- Moderación de contenido visual: análisis de imágenes para detectar contenido inapropiado o clasificar material gráfico en plataformas sociales.
- Asistentes conversacionales multimodales: integración en chatbots que aceptan imágenes del usuario y mantienen conversaciones multi-turno con contexto visual.
- Generación de embeddings para búsqueda multimodal: gracias a su pipeline de `feature-extraction`, puede emplearse para indexar imágenes y texto en un mismo espacio vectorial y construir sistemas de búsqueda por similitud.
- Análisis de imágenes en entornos de investigación: extracción de características visuales para experimentos de visión por computador que requieran un modelo preentrenado de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,6B parámetros totales, en precisión FP16 se requieren aproximadamente 69 GB solo para los pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, alrededor de 35 GB; en 4 bits, alrededor de 18-20 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, GPUs con 80 GB (A100 80GB, H100 80GB) o múltiples GPUs. Para cuantización 4 bits, una única GPU de 24 GB (RTX 4090, A10G) podría ser suficiente en teoría.
- ¿Cabe en consumer GPU? En cuantización agresiva (4 bits) podría caber en una RTX 4090 (24 GB), aunque el soporte de cuantización no está confirmado.
- Opciones de despliegue: al requerir `custom_code` y `transformers`, el despliegue con vLLM, llama.cpp u Ollama no está garantizado; se recomienda verificar la compatibilidad con el código publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (multimodales MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Repositorio sin descargas ni interacciones registradas: no hay evidencia de validación por parte de la comunidad.
- Requiere `custom_code`: la arquitectura no es estándar y depende del código del autor, lo que puede complicar la integración con herramientas de inferencia habituales.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos sobre su tasa.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del acceso restringido en Hugging Face.
- Sin benchmarks publicados: no se puede evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-35B-A3B
- Tencent (sitio oficial): https://www.tencent.com/
- Tencent (quienes somos): https://www.tencent.com/who-we-are/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
