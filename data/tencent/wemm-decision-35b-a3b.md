# tencent/WeMM-Decision-35B-A3B

## Resumen

WeMM-Decision-35B-A3B es un modelo multimodal desarrollado por Tencent, publicado en Hugging Face bajo licencia Apache 2.0 con acceso restringido (gated). El identificador del repositorio y la etiqueta de arquitectura `qwen3_5_moe` indican que se trata de un modelo de mezcla de expertos (MoE) construido sobre la familia Qwen 3.5, con 34.598.622.576 parámetros totales (aproximadamente 34,6 mil millones). El sufijo "A3B" del nombre sugiere del orden de 3 mil millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible.

El modelo está orientado a tareas de extracción de características y de conversión imagen-texto a texto (`image-text-to-text`), lo que lo sitúa en la categoría de modelos multimodales conversacionales capaces de procesar imágenes junto con instrucciones en lenguaje natural. El pipeline declarado y la etiqueta `conversational` apuntan a un uso como asistente multimodal con soporte de diálogo multi-turno.

Su relevancia actual radica en la combinación de una arquitectura MoE eficiente en cómputo con capacidades multimodales y licencia permisiva, lo que facilita su despliegue en producción. No obstante, el repositorio es muy reciente (creado en noviembre de 2026), tiene un volumen de descargas muy bajo (10) y no se han publicado en la información disponible detalles sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en `qwen3_5_moe` (transformers, código personalizado) |
| Parametros totales | 34.598.622.576 (~34,6 mil millones) |
| Parametros activos | no disponible (el sufijo "A3B" sugiere ~3 mil millones, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 69,3 GB) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo emplea una arquitectura de mezcla de expertos (MoE) identificada con la etiqueta `qwen3_5_moe`, lo que implica que reutiliza o deriva del diseño de la familia Qwen 3.5 de Alibaba. La etiqueta `custom_code` en transformers indica que la implementación requiere código específico del repositorio, no cubierto por la librería estándar. El modelo es multimodal: procesa entradas de imagen y texto y genera texto, tal como refleja la tarea `image-text-to-text`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el mecanismo de enrutamiento de expertos ni el número de expertos activos por token. Todos estos datos deben considerarse no disponibles hasta que el autor publique la model card completa.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno (etiqueta `conversational`).
- Comprensión de imágenes combinada con instrucciones textuales (pipeline `image-text-to-text`).
- Extracción de características (`feature-extraction`), útil para embeddings multimodales.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (modo thinking, audio, vídeo): no disponible en la información.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo puede recibir capturas de pantalla o fotos de productos junto con la consulta del usuario y responder en un diálogo multi-turno, aprovechando su naturaleza conversacional.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o tickets escaneados combinando OCR implícito con razonamiento textual.
- Moderación de contenido visual: clasificación y descripción de imágenes enviadas por usuarios en plataformas, generando explicaciones en texto para los revisores.
- Accesibilidad: generación de descripciones textuales de imágenes para lectores de pantalla, con la ventaja de una licencia Apache 2.0 que permite integrarlo en productos comerciales.
- Búsqueda multimodal: uso de la capacidad de `feature-extraction` para generar embeddings de imagen y texto y construir índices de búsqueda cruzada.
- Automatización de soporte técnico: interpretación de capturas de errores o diagramas enviados por usuarios y propuesta de pasos de resolución, con contexto conversacional.
- Prototipado de asistentes de e-commerce: respuesta a preguntas sobre productos a partir de fotos, con despliegue self-hosted gracias a los pesos safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 69 GB solo para pesos, más overhead de activaciones y caché KV; se requieren múltiples GPU de 80 GB.
- Cuantización a 8 bits: en torno a 35 GB, viable en una A100 80 GB o H100 80 GB.
- Cuantización a 4 bits: en torno a 18-20 GB, podría caber en una RTX 4090 (24 GB) o RTX 5090, aunque la naturaleza MoE y el procesamiento de imágenes añaden memoria adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para despliegue en BF16; RTX 4090/5090 solo con cuantización agresiva.
- Opciones de despliegue: al requerir `custom_code` y no estar integrado en la librería estándar, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada; transformers es la vía documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Decision-35B-A3B | ~34,6 B (MoE) | no disponible | Apache 2.0 | Sí (imagen-texto) | Gated en HF |
| Qwen 3.5 (familia base) | variable | no disponible | según variante | según variante | Pública |
| Alternativas MoE multimodales de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentación incompleta: no hay model card pública con detalles de entrenamiento, idiomas, contexto o benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de evaluación no puede cuantificarse.
- Sesgos conocidos: no disponible; al derivar de Qwen 3.5, podría heredar sesgos de los datos de preentrenamiento de esa familia, sin confirmar.
- Idiomas: no confirmados; no debe asumirse un rendimiento multilingüe sin validación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated y las licencias de dependencias de `custom_code`.
- Requiere código personalizado: la integración en stacks estándar (vLLM, TGI) puede no funcionar sin adaptaciones.
- Madurez: con 10 descargas y pocas semanas desde su publicación, no hay evidencia de comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-35B-A3B
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent (sobre la empresa): https://www.tencent.com/en-us/about.html.html
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
- Tencent en Wikipedia (francés): https://fr.wikipedia.org/wiki/Tencent
- Tencent Hunyuan 3D: https://hy3d.tencent.ai/
