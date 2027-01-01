# SLM-Records/SurjoLabs__Surjo-100m

## Resumen

Surjo-100m es un modelo de lenguaje de 97,7 millones de parámetros desarrollado por SurjoLabs, construido sobre la arquitectura Gen-3 de la compañía. Combina atención lineal Gated DeltaNet-2 (GDN-2) con capas de atención completa XSA (Subtractive Attention) en un diseño híbrido recurrente que busca reducir el coste computacional frente a un transformer denso equivalente.

El modelo ejecuta un núcleo recurrente con pesos compartidos en dos pasadas, alcanzando una profundidad computacional efectiva de 34 capas manteniendo la huella de memoria y la latencia de un modelo físico de 18 capas. Se entrenó sobre 20.000 millones de tokens con una ventana de contexto de 1024 tokens, con una mezcla que prioriza texto en inglés (FinePhrase, DCLM) y contenido técnico (FineMath, Cornstack Python).

Es relevante por su enfoque experimental en arquitecturas híbridas estado-espacio/atención lineal a escala pequeña, con kernels recurrentes optimizados mediante Flash Linear Attention. Su licencia Apache 2.0 y sus 97,7M de parámetros lo hacen viable en GPUs de consumo, aunque su rendimiento en benchmarks es modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida GDN-2 + XSA (Subtractive Attention), recurrente con pesos compartidos |
| Parámetros totales | 97.735.596 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento), 2048 máximo |
| Tipos de cuantización | No disponible (pesos en safetensors, dtype bfloat16/float32) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

Surjo Gen-3 organiza el modelo en 18 capas físicas: una capa Prelude (layer 0) con atención estándar y proyección de valor sustractiva (XSA), un núcleo recurrente de 16 capas (layers 1-16) recorrido dos veces con pesos compartidos, y una capa Coda (layer 17) de atención completa XSA. El núcleo intercala cuatro grupos de 3 capas GDN-2 seguidas de 1 capa XSA. La configuración de atención usa GQA con 9 cabezas de consulta y 3 de clave/valor, dimensión de cabeza 64; GDN-2 opera con K=64, V=64 y 9 cabezas de valor. El tamaño oculto es 576 y el intermedio 1536. La proyección de salida comparte pesos con el embedding de vocabulario (32.768 tokens, BPE personalizado).

El entrenamiento utilizó 20.000 millones de tokens durante 20.000 pasos (~1M tokens por paso) con secuencia de 1024 tokens. La composición del dataset fue 60% FinePhrase, 20% DCLM, 10% FineMath y 10% Cornstack Python. Se optimizó con un esquema híbrido de Muon (lr pico 0,02) y AdamW (lr pico 0,0036). Los kernels recurrentes de GDN-2 se implementan vía Flash Linear Attention (FLA).

## Capacidades

- Generación de texto autoregresiva y conversacional en inglés.
- Extracción de características (feature extraction) según la etiqueta del Hub.
- Razonamiento aritmético básico, medido con ArithMark-3.
- Conocimiento de sentido común y comprensión lectora básica (PIQA, ARC, HellaSwag).
- Procesamiento de secuencias largas de forma eficiente gracias a las capas de atención lineal.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Experimentación en arquitecturas eficientes: el modelo sirve como banco de pruebas para evaluar el comportamiento de GDN-2 y XSA a escala pequeña antes de escalar a modelos mayores.
- Investigación sobre recurrencia con pesos compartidos: permite medir el efecto de las pasadas recurrentes sobre la profundidad efectiva en tareas de lengua.
- Prototipado de generación de texto en inglés en entornos con recursos limitados, con una huella de menos de 1 GB en bfloat16.
- Fine-tuning ligero sobre dominios técnicos: su vocabulario BPE y mezcla con FineMath y Cornstack Python lo hacen razonable para adaptar a tareas de matemáticas o código básico.
- Validación de pipelines con Flash Linear Attention: útil para probar la integración de kernels FLA en herramientas de inferencia.
- Evaluación comparativa de benchmarks de SLM (PIQA, ARC, HellaSwag) como referencia base en estudios de ablación.

## Benchmarks y rendimiento

| Benchmark | Puntuación |
|---|---|
| PIQA | 63,87% |
| ARC-Easy | 47,64% |
| ArithMark-3 | 38,90% |
| HellaSwag | 35,05% |
| ARC-Challenge | 25,85% |
| Int Index | 18,86 |

Los resultados son moderados para un modelo de 97,7M de parámetros. Destacan PIQA y ARC-Easy como las tareas con mejor rendimiento; ARC-Challenge y HellaSwag son bajos.

## Requisitos de hardware

- VRAM estimada: ~0,4 GB en bfloat16 para los 97,7M de parámetros, más overhead de activaciones; ~0,8 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o incluso integradas compatibles con CUDA.
- Cabe cómodamente en GPU de consumo; no requiere A100 ni H100.
- Opciones de despliegue: transformers (con `trust_remote_code`) y Flash Linear Attention; vLLM, llama.cpp y Ollama no están documentados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. Por tamaño, cabría compararlo con SLMs de ~100M como GPT-Neo-125M o Pythia-70M, pero no hay resultados de benchmarks de esos modelos en esta ficha y no se inventan cifras.

## Limitaciones y advertencias

- Solo entrena y opera en inglés; cualquier uso en otros idiomas no está soportado.
- Ventana de contexto de 1024 tokens (2048 máximo), insuficiente para aplicaciones con contexto largo real.
- Rendimiento bajo en razonamiento complejo: ARC-Challenge (25,85%) y HellaSwag (35,05%) indican capacidad limitada para tareas de sentido común.
- Riesgo de alucinación elevado por tamaño y escala de entrenamiento (20B tokens).
- Requiere código personalizado (`trust_remote_code=True`) y dependencias externas (Flash Linear Attention), lo que añade superficie de riesgo y posible fricción en producción.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (DCLM, FinePhrase) si se publica un producto derivado.
- El modelo tiene 0 descargas y 0 likes en el Hub y se creó en diciembre de 2026; es un lanzamiento muy reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Surjo-100m
- Repositorio de referencia del modelo (según la model card): https://huggingface.co/SurjoLabs/Surjo-100m
- Flash Linear Attention: https://github.com/fla-org/flash-linear-attention
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
