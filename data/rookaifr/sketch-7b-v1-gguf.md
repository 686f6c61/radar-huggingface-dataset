# rookaifr/Sketch-7B-v1-GGUF

## Resumen

Sketch-7B-v1-GGUF es una modificación experimental publicada por el usuario rookaifr en Hugging Face, derivada del modelo Qwen2.5-Coder-7B-Instruct de Alibaba. Se distribuye en formato GGUF, cuantizado, y su modificación respecto al original es muy acotada: se han reentrenado 317 filas de la proyección de salida (output projection) mediante 10 pasos de AdamW sobre 28 ejemplos sintéticos cortos centrados en código e identidad. El resto de capas del transformer permanece sin cambios.

El modelo conserva la arquitectura base de Qwen2.5-Coder-7B: un transformer decoder-only de 7.615.616.512 parámetros con contexto largo (128K tokens en el modelo original). La relevancia de esta ficha es limitada desde el punto de vista técnico: se trata de un experimento de ajuste superficial orientado a personalizar la identidad del modelo o el estilo de respuesta en tareas de código, no de una mejora de capacidades.

Debe considerarse con cautela: el propio autor advierte que seis ejemplos de validación son insuficientes para afirmar mejoras en rendimiento de programación, y recomienda revisar todo el código generado. El modelo se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); sin cambios en capas del transformer, solo modificada la proyección de salida |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B soporta 128K tokens) |
| Tipos de cuantizacion | GGUF; ajuste Q4_K_M heredado de la distribucion Ollama del base, con las 317 filas modificadas re-cuantizadas a Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct (con RoPE, GQA y atención completa en el modelo original). Sobre esa base, el autor ha aplicado un ajuste muy limitado: 10 pasos de optimizador AdamW sobre 28 ejemplos sintéticos cortos que abordan temáticas de código e identidad. La única parte de los pesos modificada son 317 filas de la proyección de salida, que fueron re-cuantizadas a Q6_K dentro del fichero GGUF; el resto de pesos mantiene la cuantización Q4_K_M de la distribución Ollama original.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación (RLHF, DPO). No se reportan innovaciones técnicas adicionales en la model card. El autor indica explícitamente que seis ejemplos de validación no permiten afirmar mejoras en rendimiento de programación, lo que sugiere que el objetivo era un ajuste de identidad o estilo más que una mejora funcional.

## Capacidades

- Generación de texto y de código (heredadas de Qwen2.5-Coder-7B-Instruct).
- Razonamiento y resolución de problemas de programación en la medida en que las capacidades del modelo base se conserven.
- Modo conversacional: la model card indica que debe usarse la plantilla de chat de Qwen (Qwen chat template).
- Multi-turno: aplicable en interfaz conversacional según la plantilla de chat de Qwen.
- Capacidades de tool calling y agentes: no disponible información específica para esta variante; depende del modelo base (Qwen2.5-Coder-7B-Instruct soporta function calling en su versión original, pero no se confirma en esta adaptación).
- Capacidades multilingües: no especificadas en la información disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Personalización de identidad en asistentes de código: el ajuste sobre filas de la proyección de salida está orientado a modificar la identidad o el estilo de respuesta ante preguntas sobre quién es o cómo se llama el modelo; útil para experimentos de branding de una instancia interna.
- Experimentación en ajuste de modelos cuantizados: sirve como caso práctico de cómo modificar selectivamente filas de la proyección de salida en un GGUF cuantizado sin reentrenar el transformer completo.
- Investigación sobre efectos de sobreajuste con pocos ejemplos: permite estudiar qué cambia (y qué no) al hacer 10 pasos de AdamW sobre 28 muestras sintéticas.
- Despliegue en entornos con recursos limitados: al ser un GGUF de 7B con cuantización Q4_K_M/Q6_K, puede ejecutarse en GPUs de consumo o en CPU mediante llama.cpp u Ollama, reduciendo el coste frente al modelo base en precisión completa.
- Asistencia de código en local con modelos cuantizados: si se aceptan las limitaciones y se revisa el código generado, puede usarse dentro de un flujo de sugerencias de código en un IDE o pipeline interno, aprovechando la base de Qwen2.5-Coder.
- Integración en endpoints compatibles: la etiqueta endpoints_compatible sugiere que el GGUF sigue la convención de llama.cpp/Ollama, por lo que puede servirse mediante un servidor compatible y consumirse como API conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente que seis ejemplos de validación son insuficientes para respaldar afirmaciones sobre mejora en capacidades de programación.

## Requisitos de hardware

- VRAM estimada: el tamaño del repositorio es de 4,7 GB; para un GGUF de 7B en Q4_K_M con las filas modificadas en Q6_K, la inferencia típica requiere aproximadamente 5-6 GB de VRAM más overhead de contexto (no disponible un dato exacto del autor).
- GPUs recomendadas: no disponible una recomendación específica del autor. Para un modelo de este tamaño y cuantización, GPUs como RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A40, L4 o A100 pueden ejecutarlo en cuantización Q4_K_M; en Q8_K/F16 se requeriría más memoria.
- Cabe en GPU de consumo: sí, presumiblemente en modelos con 8 GB o más de VRAM en Q4_K_M (estimación basada en el tamaño del repo; no confirmada por el autor).
- Opciones de despliegue: llama.cpp, Ollama (el base usado provenía de una distribución Ollama), servidores compatibles con GGUF; vLLM y TGI también soportan GGUF aunque con menor madurez.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketch-7B-v1-GGUF | 7.615.616.512 | no disponible (base: 128K) | no publicado; solo 6 ejemplos de validación según el autor | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-Coder-7B-Instruct (base) | 7.615.616.512 | 128K tokens según el modelo original | benchmarks publicados por Alibaba en el modelo original (no disponible en esta fuente) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-Coder-7B-Instruct cuantizado GGUF (distribuciones oficiales/comunitarias) | ~7,6B | 128K | equivalente al base en cuantización Q4_K_M | Apache 2.0 | Hugging Face / Ollama |

La comparativa directa más pertinente es contra el propio modelo base. Cualquier distribución GGUF no modificada de Qwen2.5-Coder-7B-Instruct es preferible si el objetivo es código; Sketch-7B-v1 solo se diferencia por las 317 filas alteradas en la proyección de salida.

## Limitaciones y advertencias

- Modificación mínima: solo 317 filas de la proyección de salida fueron ajustadas; el comportamiento general equivale al base Qwen2.5-Coder-7B-Instruct en cuantización Q4_K_M, salvo posibles cambios sutiles en la salida.
- Validación insuficiente: el autor declara que seis ejemplos de validación no permiten afirmar mejora en programación; no hay benchmarks publicados.
- Riesgo de alucinación: heredado del modelo base; además, el ajuste sobre identidad puede provocar respuestas inesperadas cuando se pregunta al modelo por sí mismo.
- Debe usarse la plantilla de chat de Qwen; el uso con otra plantilla puede degradar la calidad de las respuestas.
- Revisión obligatoria del código generado según indica el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe respetar los términos de atribución del modelo base.
- Idiomas soportados no disponibles: aunque Qwen2.5-Coder-7B-Instruct es multilingüe, esta adaptación no documenta si se conserva dicho soporte.
- Publicación reciente y sin tracción: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de uso ni evaluación independiente.
- Al no haber cambios en capas del transformer, no se esperan mejoras de contexto largo, razonamiento ni tool calling respecto al base.

## Enlaces

- Hugging Face: https://huggingface.co/rookaifr/Sketch-7B-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
