# xy1-0/Huihui-Qwen3.5-2B-abliterated

## Resumen

Huihui-Qwen3.5-2B-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.5-2B de Alibaba Qwen, publicada por el usuario xy1-0 en Hugging Face y derivada del trabajo original de huihui-ai. El modelo conserva la arquitectura y los pesos del modelo base, pero se ha modificado mediante técnicas de abliteration para eliminar las respuestas de negativa ante peticiones que el modelo original rechazaría.

El modelo base Qwen3.5-2B es un transformer multimodal de tipo image-text-to-text con aproximadamente 2.274 millones de parámetros (2,27B), orientado a conversación, razonamiento y comprensión de imágenes. Esta variante mantiene esas capacidades pero con el filtrado de seguridad reducido, lo que la hace relevante para investigación sobre alineación, pruebas de robustez y escenarios controlados donde se necesita estudiar el comportamiento sin rechazos.

La relevancia actual reside en que los modelos abliterated permiten a investigadores analizar sesgos, mecanismos de rechazo y comportamientos no filtrados en modelos pequeños que caben en hardware de consumo. No obstante, su uso en producción o aplicaciones públicas conlleva riesgos importantes de contenido sensible, por lo que el autor recomienda explícitamente entornos de investigación y prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 2.274.069.824 (2,27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF vía Ollama (huihui_ai/qwen3.5-abliterated:2b) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una modificación del Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. La arquitectura subyacente no se detalla en la información disponible, pero se trata de un modelo denso de 2,27B parámetros con capacidad de procesar imágenes y texto.

El proceso de entrenamiento de esta variante no es un entrenamiento convencional, sino una abliteration: una intervención sobre los pesos del modelo base que elimina direcciones de activación asociadas a los rechazos, siguiendo la implementación de remove-refusals-with-transformers. El autor la describe como una implementación "cruda, proof-of-concept" para eliminar rechazos sin usar TransformerLens. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-2B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo descripción y razonamiento sobre imágenes.
- Razonamiento y resolución de problemas de complejidad media, acorde a un modelo de 2,27B parámetros.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Respuestas sin rechazos ante peticiones que el modelo original filtraría (comportamiento abliterated).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue vía transformers y Ollama.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo se comporta un LLM sin filtrado de seguridad, comparando sus respuestas con las del Qwen3.5-2B original para analizar mecanismos de negativa.
- Pruebas de robustez y red-teaming: útil en entornos controlados para evaluar la eficacia de sistemas de moderación externos frente a un modelo que no rechaza peticiones.
- Análisis de sesgos: al eliminar los rechazos, se pueden examinar sesgos latentes que el modelo base oculta tras negativas, en un contexto de investigación ética.
- Prototipado de asistentes conversacionales multimodales: con 2,27B parámetros cabe en GPU de consumo y permite iterar rápidamente en demos de image-text-to-text.
- Despliegue local con Ollama: mediante `ollama run huihui_ai/qwen3.5-abliterated:2b` se puede ejecutar en equipos personales para experimentación.
- Generación de contenido creativo sin restricciones: en entornos privados, para escritura de ficción o escenarios que el modelo base rechazaría, siempre con revisión humana.
- Educación e investigación académica: estudio comparativo de modelos abliterated frente a sus originales en cursos y papers sobre seguridad de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 4,5-5 GB para los 2,27B parámetros, más overhead de contexto y procesamiento de imagen.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5-3 GB.
- VRAM estimada en cuantización de 4 bits (GGUF): aproximadamente 1,5-2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU consumer con 6 GB o más debería poder ejecutarlo en cuantización.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más en cuantización, y con 8 GB en FP16 ajustado.
- Opciones de despliegue: transformers (librería nativa), Ollama (versión v0.17.5 o superior según la model card), y potencialmente llama.cpp/vLLM si se generan pesos GGUF compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated | 2,27B | no disponible | Apache 2.0 | Hugging Face, Ollama | Variante sin rechazos, multimodal |
| Qwen/Qwen3.5-2B | 2,27B | no disponible | Apache 2.0 | Hugging Face | Modelo base con filtrado de seguridad |
| Otros abliterated de la familia Qwen | variable | no disponible | Apache 2.0 | Hugging Face, Ollama | Versiones sin rechazos de distintos tamaños |

La comparación directa con alternativas de la misma categoría (modelos abliterated multimodales de ~2B) no está disponible en la información proporcionada. El principal referente es el propio modelo base, del que esta variante hereda arquitectura y parámetros pero difiere en el filtrado de seguridad.

## Limitaciones y advertencias

- Riesgo elevado de contenido sensible, controvertido o inapropiado: el filtrado de seguridad se ha reducido significativamente.
- No apto para todas las audiencias: los outputs pueden ser inapropiados para entornos públicos, menores o aplicaciones con requisitos de seguridad altos.
- Responsabilidad legal y ética del usuario: el contenido generado puede conllevar riesgos legales; el usuario es el único responsable.
- Uso recomendado solo para investigación, pruebas o entornos controlados; se desaconseja su uso directo en producción o aplicaciones comerciales públicas.
- Se recomienda monitorización en tiempo real y revisión manual de los outputs.
- Sin garantías de seguridad por defecto: el autor declara no asumir responsabilidad por las consecuencias de su uso.
- Riesgo de alucinación inherente a un modelo de 2,27B parámetros, no cuantificado en la información disponible.
- Longitud de contexto e idiomas soportados no documentados, lo que limita la planificación de despliegues.
- Proceso de abliteration descrito como "crudo, proof-of-concept", lo que sugiere posible degradación de capacidades respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/xy1-0/Huihui-Qwen3.5-2B-abliterated
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama (versión v0.17.5): https://github.com/ollama/ollama/releases/tag/v0.17.5
- Modelo en Ollama: https://ollama.com/huihui_ai/qwen3.5-abliterated:2b
- Ko-fi del autor original: https://ko-fi.com/huihuiai
