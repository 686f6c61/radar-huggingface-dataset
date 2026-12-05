# Stevensayer7/NEXA-One-2B-GGUF

## Resumen

NEXA-One 2B es un ajuste fino (fine-tune) del modelo multimodal Qwen3-VL-2B-Instruct, publicado por el usuario Stevensayer7 en Hugging Face bajo licencia Apache 2.0. El modelo está empaquetado en formato GGUF para su uso con llama.cpp y la librería libmtmd, y está diseñado específicamente para alimentar la aplicación NEXA para iPad, un cliente conversacional con capacidades de memoria persistente, notas, navegación web simulada y control de privacidad.

La relevancia de este modelo no reside en su rendimiento bruto, sino en su especialización: el autor entrenó únicamente las capas de lenguaje mediante LoRA de 16 bits, manteniendo congelado el proyector de visión original de Qwen3-VL. Esto permite que el modelo conserve las capacidades visuales del modelo base mientras adopta el formato de comportamiento propietario de la aplicación NEXA, incluyendo etiquetas estructuradas como memory, note, browse_search, browse_url y browse_click, además de etiquetas think para el razonamiento.

Con 1.720.574.976 parámetros totales (aproximadamente 1,7 mil millones) y un tamaño de repositorio de 3,0 GB, se trata de un modelo pequeño orientado a despliegue en dispositivos con recursos limitados. La versión v2, publicada el 25 de noviembre de 2026, mejora sustancialmente la fiabilidad en la escritura de etiquetas de memoria respecto a la v1 y al modelo base, según las pruebas del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), con proyector de visión congelado |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (único peso de lenguaje publicado); proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-VL-2B-Instruct`, un transformer multimodal de la familia Qwen3-VL con aproximadamente 1,7 mil millones de parámetros. La arquitectura combina capas de lenguaje con un proyector de visión que permite procesar imágenes junto con texto. En este fine-tune, el autor congeló el proyector de visión y entrenó exclusivamente las capas de lenguaje mediante LoRA de 16 bits con rango r=16, usando la librería Unsloth y la opción `train_on_responses_only`, que calcula la pérdida únicamente sobre las respuestas del asistente.

El conjunto de entrenamiento de la versión v2 consta de aproximadamente 3.950 filas variadas: alrededor del 70 % corresponden a comportamientos específicos de la aplicación NEXA (etiquetas memory, note con título, browse_search, browse_url, browse_click, rechazos por privacidad y Book Voices) y alrededor del 30 % a conversación general extraída de FineTome-100k. Se reservó un 5 % para validación. Aproximadamente el 80 % de las filas usan un prefill vacío de etiquetas think y el 20 % restante emplea un bloque corto de etiquetas think. El entrenamiento usó una tasa de aprendizaje de 1e-4 con programación coseno, seleccionando el mejor checkpoint por pérdida de evaluación (paso 120, época 1,43, pérdida de evaluación 0,563).

## Capacidades

- Generación de texto conversacional multi-turno en el contexto de la aplicación NEXA.
- Procesamiento de imágenes mediante el proyector de visión heredado de Qwen3-VL-2B-Instruct.
- Escritura de etiquetas de memoria estructurada (memory) para persistir hechos relevantes entre sesiones.
- Creación de notas con título mediante la etiqueta note.
- Simulación de navegación web a través de las etiquetas browse_search, browse_url y browse_click.
- Aplicación de rechazos por privacidad según el comportamiento entrenado.
- Soporte de etiquetas think para razonamiento, con prefill vacío o bloque corto.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada; hereda las del modelo base, pero no se documentan.
- No se documenta soporte explícito de tool calling genérico ni de function calling fuera del esquema propietario de NEXA.

## Casos de uso

- Asistente conversacional en la aplicación NEXA para iPad: el modelo está entrenado específicamente para producir las etiquetas que la app interpreta, por lo que es el candidato natural para el despliegue dentro de esa aplicación mediante llama.cpp y libmtmd.
- Gestión de memoria persistente en asistentes personales: la mejora de la v2 en la escritura de etiquetas memory (8/10 frente a 5/10 del modelo base en las pruebas del autor) lo hace adecuado para guardar hechos del usuario entre sesiones, aunque con verificación de los datos guardados.
- Toma de notas estructuradas: la capacidad de generar etiquetas note con título permite integrar el modelo en flujos de captura rápida de información dentro de aplicaciones de productividad.
- Navegación web asistida simulada: las etiquetas browse_search, browse_url y browse_click permiten construir agentes que decidan qué consultas lanzar y qué enlaces visitar en un entorno controlado.
- Procesamiento de imágenes en dispositivo: al conservar el proyector de visión F16 del modelo base, puede describir o interpretar imágenes en un iPad sin conexión a servicios en la nube, siempre que el hardware lo permita.
- Prototipado de agentes con razonamiento ligero: el soporte de etiquetas think permite experimentar con cadenas de razonamiento cortas en un modelo de 2B parámetros que cabe en memoria de dispositivos móviles.
- Filtrado y rechazo por privacidad: el entrenamiento incluye rechazos explícitos, útil para aplicaciones que necesitan que el asistente decline compartir información sensible.

## Benchmarks y rendimiento

El autor publica una única prueba propia de etiquetas (20 prompts, llama.cpp, temperatura 0,5, penalización de repetición 1,2):

| Modelo | Etiqueta memory escrita correctamente | Todas las comprobaciones superadas |
|---|---|---|
| Qwen3-VL-2B Q4_K_M (base) | 5/10 | 11/20 |
| NEXA-One v1 | 3/10 | 8/20 |
| NEXA-One v2 | 8/10 | 17/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso Q4_K_M ocupa 1.107.410.176 bytes (aproximadamente 1,03 GiB) y el proyector de visión F16 ocupa 819.395.232 bytes (aproximadamente 0,76 GiB); en total, alrededor de 1,8 GiB de pesos, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para uso solo texto; para uso multimodal se recomienda disponer de 6 GB o más. GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en hardware móvil Apple con memoria unificada suficiente, que es el objetivo declarado (iPad).
- Opciones de despliegue: llama.cpp con libmtmd (soporte multimodal), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio, aunque la información no confirma compatibilidad explícita con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NEXA-One 2B (este) | 1,72 B | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tune especializado para la app NEXA, con visión congelada |
| Qwen3-VL-2B-Instruct (base) | ~2 B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo generalista multimodal; en las pruebas del autor obtiene 5/10 en etiqueta memory |
| NEXA-One v1 | 1,72 B | No disponible | Apache 2.0 | GGUF | Versión anterior del mismo fine-tune, con peor rendimiento en etiquetas (3/10) |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento general con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo muy pequeño (1,7 B parámetros): el propio autor advierte que se deben comprobar los hechos importantes guardados en memoria, ya que la fiabilidad es limitada.
- En la prueba de etiquetas del autor, la v2 acierta la etiqueta memory en 8 de 10 casos y supera todas las comprobaciones en 17 de 20; sigue habiendo un margen de error relevante para producción.
- Riesgo de alucinación inherente a un modelo de este tamaño, especialmente en conversación general y en la aplicación de rechazos por privacidad.
- El fine-tune está altamente especializado en el esquema de etiquetas de la aplicación NEXA; fuera de ese contexto su comportamiento puede degradarse respecto al modelo base.
- Solo se publica cuantización Q4_K_M del peso de lenguaje; no hay versiones en otros formatos o precisiones en la información disponible.
- El proyector de visión es el original del modelo base y no fue entrenado, por lo que las capacidades visuales son las heredadas de Qwen3-VL-2B-Instruct, sin mejoras específicas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del heredado del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para la app NEXA y su esquema propietario; verificar la compatibilidad de las etiquetas con otros entornos.
- Fecha de creación y actualización del repositorio (noviembre de 2026) posterior a la del conocimiento de referencia; los datos deben tratarse como los publicados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Stevensayer7/NEXA-One-2B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- GGUF del modelo base (proyector de visión): https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-GGUF
- Dataset de conversación general: FineTome-100k (no se proporciona URL directa en la información disponible)
- llama.cpp: no se proporciona URL en la información disponible
- Unsloth: no se proporciona URL en la información disponible
