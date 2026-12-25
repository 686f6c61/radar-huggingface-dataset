# sarissio/Inkling-2-Mini-RAD

## Resumen

Inkling-2-Mini-RAD es una build cuantizada en formato `.rad` del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado originalmente por Thinking Machines, publicada por el usuario sarissio para su uso en el servidor Sarissio o en el motor de inferencia Radiance. El modelo es de tipo mixture-of-experts (MoE) y está orientado a tareas de image-text-to-text, es decir, lectura de imágenes combinada con razonamiento textual.

La build incluye además un drafter, lo que la habilita para decodificación especulativa (speculative decoding) con el objetivo de reducir la latencia de generación. El modelo base declara una longitud de contexto de 1 millón de tokens, lo que lo sitúa en la categoría de contexto largo, aunque el propio autor de la build advierte explícitamente de que no lo ha probado todavía.

Su relevancia ahora mismo es limitada pero específica: se trata de una cuantización publicada el 24 de diciembre de 2026, sin descargas ni likes, destinada a un ecosistema concreto (Radiance/Sarissio) y con licencia Apache-2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de la licencia. El tamaño del repositorio es de 15,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal; detalles de la arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (según la model card del autor de la build) |
| Tipos de cuantizacion | Cuantizado en formato `.rad`; no se especifica el esquema de cuantización (bits, grupo, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); no se ofrece GGUF ni safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal que procesa imágenes y texto para producir respuestas textuales razonadas. La build publicada por sarissio conserva esa arquitectura y añade un drafter asociado para decodificación especulativa, técnica que consiste en generar propuestas rápidas con un modelo pequeño y verificarlas con el modelo principal para acelerar la inferencia sin cambiar la distribución de salida.

No se dispone de información sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el volumen de tokens utilizados, ni si hubo etapas de RLHF, DPO u otras formas de alineación. Tampoco se detalla la arquitectura interna del codificador visual ni el mecanismo de fusión multimodal. La model card indica explícitamente que la build no ha sido probada por su autor.

## Capacidades

- Generación de texto con razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Razonamiento explícito: las etiquetas del repositorio incluyen `reasoning`, lo que sugiere soporte de modos de razonamiento, aunque no se documenta el mecanismo concreto.
- Decodificación especulativa: la build incorpora un drafter, lo que permite acelerar la generación mediante speculative decoding.
- Contexto largo: la model card declara 1M de tokens de ventana de contexto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como característica documentada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades de visión: sí, según el pipeline `image-text-to-text`.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana declarada de 1M de tokens, el modelo puede ingerir informes largos con figuras, tablas escaneadas y texto asociado en una sola pasada, sin trocear el documento.
- Automatización de atención al cliente con capturas: el modelo puede interpretar capturas de pantalla o fotos enviadas por usuarios y responder con texto razonado, integrándose en un flujo conversacional.
- Extracción de información de formularios e imágenes: para pipelines de digitalización donde se necesita leer una imagen y devolver campos estructurados en texto.
- Asistencia en revisión de documentación técnica: interpretar diagramas de arquitectura o esquemas acompañados de texto y generar explicaciones o resúmenes.
- Razonamiento visual en herramientas de análisis: por ejemplo, responder preguntas sobre gráficos o figuras en informes financieros o científicos.
- Despliegue en el ecosistema Radiance/Sarissio: el formato `.rad` está pensado para ejecutarse directamente con `sarissio pull inkling-2-mini` o en el motor Radiance, lo que simplifica la integración en infraestructuras que ya usen ese stack.
- Aceleración de inferencia en producción: el drafter incluido permite reducir latencia en escenarios de generación larga donde el coste por token es crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 15,5 GB en disco, lo que da una cota inferior aproximada para cargar los pesos cuantizados, pero el número de parámetros totales no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se puede confirmar; depende del esquema de cuantización `.rad`, que no se detalla.
- Opciones de despliegue: motor Radiance o servidor Sarissio (`sarissio pull inkling-2-mini`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el drafter de decodificación especulativa apunta a una mejora de latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-RAD | no disponible (MoE) | 1M | Apache-2.0 | `.rad` | Repositorio HF con 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | 1M | Apache-2.0 | no disponible | Modelo base oficial |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | Apache-2.0 | no disponible | Modelo drafter asociado |

No se dispone de datos de benchmarks ni de parámetros para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La build no ha sido probada por su autor, según la propia model card; no hay validación pública de calidad ni de corrección de la cuantización.
- No se documenta el esquema de cuantización `.rad`, por lo que se desconoce la pérdida de precisión respecto al modelo base.
- El repositorio no registra descargas ni likes, lo que implica ausencia de validación por parte de la comunidad.
- No se listan idiomas soportados; el rendimiento multilingüe es incierto.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero la build no está respaldada ni avalada por Thinking Machines ni por incoai, según aclara la propia model card.
- El formato `.rad` ata el modelo al motor Radiance/Sarissio; no hay conversión documentada a GGUF u otros formatos estándar.
- La ventana de 1M de tokens es una declaración de la model card sin verificación independiente en esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sarissio/Inkling-2-Mini-RAD
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter asociado: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Servicio Sarissio: https://sarissio.com
