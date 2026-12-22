# piotr-ai/polanka_4.6b_exp_wip_261221

## Resumen

Polanka 4.6B es un modelo experimental multimodal de tipo image-text-to-text desarrollado por piotr-ai, publicado en Hugging Face bajo licencia Apache 2.0. El modelo cuenta con 4.587.746.899 parámetros (aproximadamente 4,6 mil millones) y está etiquetado con la arquitectura `qwen4_exp`, lo que sugiere una variante experimental basada en la familia Qwen. Su nombre interno (`polanka_4.6b_exp_wip_261221`) indica que se trata de un trabajo en progreso (WIP) con fecha de corte 21 de diciembre de 2026.

El modelo está orientado a conversación multimodal (entrada de imagen y texto, salida de texto) y declara soporte para 13 idiomas: polaco, inglés, chino, checo, eslovaco, ucraniano, ruso, italiano, español, francés, alemán, portugués y lituano. La presencia destacada del polaco y de lenguas eslavas sugiere un enfoque en Europa Central y Oriental, aunque el alcance multilingüe es amplio.

Su relevancia actual es limitada pero informativa: al tratarse de un checkpoint experimental con muy pocas descargas (22) y sin métricas publicadas, sirve principalmente como referencia de exploración arquitectónica dentro del ecosistema Qwen multimodal, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (transformer multimodal, variante experimental de la familia Qwen) |
| Parámetros totales | 4.587.746.899 (~4,6 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | pl, en, zh, cs, sk, uk, ru, it, es, fr, de, pt, lt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo pertenece a la arquitectura `qwen4_exp` y que su pipeline es `image-text-to-text`, lo que implica un codificador visual acoplado a un modelo de lenguaje para tareas de comprensión y generación multimodal. El tamaño de 4,6 B parámetros y un repositorio de 9,2 GB son coherentes con pesos en precisión bf16/fp16 y un componente visual adicional.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta si el entrenamiento fue supervisado, por destilación o mediante instrucciones. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`).
- Comprensión de imágenes combinada con texto (`image-text-to-text`): descripción, respuesta a preguntas visuales y diálogo sobre imágenes.
- Soporte multilingüe declarado en 13 idiomas, con énfasis en polaco y lenguas eslavas.
- Capacidad de razonamiento y generación de código: no confirmada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente visual multilingüe para atención al cliente: el modelo puede procesar capturas de pantalla o fotos enviadas por usuarios y responder en polaco, inglés, español u otros idiomas declarados, integrándose en un chatbot conversacional.
- Descripción y etiquetado automático de imágenes en catálogos de comercio electrónico: generación de descripciones de producto en varios idiomas europeos a partir de fotografías, aprovechando el soporte multilingüe.
- Accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, con salida en el idioma del usuario.
- Moderación de contenido visual: análisis de imágenes subidas por usuarios para detectar contenido inapropiado y generar informes textuales, aunque requiere validación adicional por ser un modelo experimental.
- Extracción de información de documentos escaneados: preguntas y respuestas sobre facturas, formularios o recibos en lenguas eslavas y de Europa Central, un nicho poco cubierto por modelos generalistas.
- Prototipado de investigación en multimodalidad: al ser un checkpoint experimental con licencia Apache 2.0, es adecuado para experimentación académica sobre arquitecturas Qwen multimodales y comparación de variantes.
- Traducción asistida por imagen: traducción de texto visible en fotografías (carteles, menús) entre los 13 idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB para los pesos (4,6 B parámetros), más overhead de activaciones y del codificador visual; se recomienda un mínimo de 16 GB para contexto moderado.
- En cuantización de 8 bits: ~5-6 GB de VRAM; en 4 bits: ~3-4 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o RTX 4090 para inferencia cómoda en precisión completa; RTX 3090/4080 con cuantización para uso en consumer.
- Cabe en GPU de consumo (RTX 3090, 4080, 4090) si se cuantiza a 8 o 4 bits; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: al ser safetensors y pipeline `image-text-to-text`, es compatible con frameworks como vLLM, TGI o Transformers; no se han publicado conversiones a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polanka 4.6B (este modelo) | ~4,6 B | no disponible | Sí (image-text-to-text) | Apache 2.0 | Hugging Face, experimental |
| Qwen2-VL-2B / 7B | 2 B / 7 B | hasta 32K (según variante) | Sí | Apache 2.0 (2B) / variable | Hugging Face, estable |
| LLaVA-1.5-7B | ~7 B | 4K | Sí | Apache 2.0 | Hugging Face, estable |
| PaliGemma-3B | ~3 B | 8K | Sí | Gemma Terms | Hugging Face, estable |

Nota: los datos de contexto y rendimiento de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; deben verificarse antes de su uso.

## Limitaciones y advertencias

- Modelo experimental (WIP) con fecha de corte 21-12-2026: no apto para producción sin validación exhaustiva.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni en tareas visuales.
- Riesgo de alucinación desconocido; al no haber evaluación publicada, no puede acotarse.
- Longitud de contexto no documentada: limita el diseño de aplicaciones que requieran ventanas largas.
- Idiomas declarados pero sin evaluación por idioma: el rendimiento en español, italiano o lituano puede ser desigual respecto al polaco o el inglés.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de garantías del autor desaconsejan su despliegue en entornos críticos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- Repositorio con muy baja adopción (22 descargas, 0 likes): comunidad mínima, sin soporte ni issues conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/piotr-ai/polanka_4.6b_exp_wip_261221
