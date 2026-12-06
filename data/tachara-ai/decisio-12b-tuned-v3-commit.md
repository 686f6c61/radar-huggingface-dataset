# tachara-ai/Decisio-12b-tuned-v3-commit

## Resumen

Decisio-12b-tuned-v3-commit es un modelo de decisión derivado de google/gemma-4-12B-it, desarrollado por tachara-ai. No es un modelo generativo al uso: se ha ajustado para responder preguntas cerradas sobre un texto (sí/no, elección entre opciones, puntuación en una escala definida por el usuario) devolviendo una probabilidad por cada opción en un único forward pass, sin generar texto que haya que parsear. Resuelve el problema de convertir texto libre en señales estructuradas y calibradas, algo que los LLM generativos hacen de forma poco fiable y costosa en tokens.

El modelo se integra con decisio, un servidor open source que expone estas capacidades mediante una API HTTP. La afinación se realizó con un adaptador LoRA fusionado en los pesos del modelo base, y la versión "commit" está orientada a decisiones binarias sobre las que actuar, frente a la variante "calibrated" pensada para usar las probabilidades directamente.

Con 11.959.730.224 parámetros y un repositorio de 24 GB, el modelo se distribuye en bf16 y está pensado para servirse con vLLM en una GPU NVIDIA. Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia (mediana de 59 ms por petición en una RTX PRO 6000) frente al coste y la variabilidad de los LLM generativos en tareas de clasificación y scoring.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified), derivado de google/gemma-4-12B-it con LoRA fusionado |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (22 GB), FP8 (12 GB), MLX 8-bit (12 GB), MLX 6-bit (9 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); variantes MLX y FP8 en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B (google/gemma-4-12B-it) y se ha ajustado mediante un adaptador LoRA que se fusionó posteriormente en los pesos. El tag de arquitectura gemma4_unified sugiere la arquitectura multimodal unificada de la familia Gemma 4, lo que explica que el modelo pueda procesar imágenes a través de la capacidad nativa del modelo base, aunque el ajuste se realizó únicamente sobre texto.

El entrenamiento se orientó a la tarea de decisión: responder preguntas tipadas (sí/no, elección entre hasta 255 opciones, puntuación en una escala definida) devolviendo distribuciones de probabilidad en un solo forward pass. La model card reporta una mejora de +11,1 puntos sobre el modelo base en 5.000 preguntas retenidas (78,8% frente a 67,7%) y de +7,2 puntos sobre el Decisio tuned 12B anterior (71,6%). Además, conserva el rendimiento del base fuera de la distribución de entrenamiento: 83,9% en una comprobación de 1.178 preguntas frente al 83,2% del base. El modelo incluye temperaturas de calibración que hacen que las probabilidades declaradas coincidan con la frecuencia real de acierto, y se sirve con un "calculator" que aporta valores exactos para líneas de factura, nóminas y fechas.

## Capacidades

- Respuesta a preguntas de sí/no con probabilidad asociada (campo noul en la API).
- Elección entre hasta 255 opciones con distribución de probabilidades completa.
- Puntuación en una escala definida por el usuario, con valor esperado y distribución.
- Varias preguntas por petición en un único forward pass.
- Procesamiento de imágenes a través del modelo base (lectura de imágenes nativa; el ajuste fue solo sobre texto).
- Calculator integrado para valores exactos en facturas, nóminas, fechas y horas.
- Probabilidades calibradas: cuando el modelo indica 80%, acierta aproximadamente el 80% de las veces.
- No genera texto: la salida es siempre estructurada y parseable directamente.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica urgencia (sí/no), categoría (elección entre equipos) y severidad (escala) en una sola petición, como muestra el ejemplo de la model card con un ticket de acceso y nómina. Adecuado por su latencia de 59 ms y su salida estructurada sin parseo.
- Moderación de contenido: evaluación de si un texto cumple políticas concretas mediante preguntas de sí/no con probabilidad, lo que permite fijar umbrales de actuación y revisar casos límite.
- Enrutamiento de correo y formularios: elección entre departamentos o colas con distribución de probabilidades, útil para derivar automáticamente y detectar ambigüedad cuando la confianza es baja.
- Scoring de leads o riesgo: puntuación en una escala definida por el usuario con valor esperado y distribución, integrable en CRM o pipelines de decisión.
- Verificación de documentos: comprobación de líneas de factura, nóminas o fechas mediante el calculator integrado, que aporta valores exactos antes de que el modelo responda.
- Análisis de imágenes con preguntas cerradas: activando --images on, el modelo responde preguntas tipadas sobre una imagen (por ejemplo, si el cielo está despejado) usando la lectura visual del modelo base.
- Extracción de señales en pipelines de datos: clasificación masiva de textos con un único forward pass por petición, sin coste de generación de tokens.

## Benchmarks y rendimiento

| Benchmark | Base Gemma 4 12B | Decisio tuned 12B anterior | Decisio v3 |
|---|---|---|---|
| Precisión en 5.000 preguntas retenidas | 67,7% | 71,6% | 78,8% |
| Comprobación fuera de distribución (1.178 preguntas) | 83,2% | no disponible | 83,9% |

La model card indica ganancias en todos los tipos de pregunta. La fiabilidad de las probabilidades se midió con la mitad de las preguntas retenidas que no se usaron para ajustar las temperaturas, mostrando una curva cercana a la diagonal. Latencia medida en una RTX PRO 6000 con vLLM: mediana de aproximadamente 59 ms por petición (percentil 95 de 141 ms), una petición a la vez.

## Requisitos de hardware

- VRAM estimada para inferencia: 22 GB en bf16, 12 GB en FP8, 12 GB en MLX 8-bit, 9 GB en MLX 6-bit.
- GPU recomendadas: NVIDIA con vLLM en Linux (una sola tarjeta); la model card cita una RTX PRO 6000 para las mediciones de latencia.
- Cabe en GPU de consumo: las variantes FP8 (12 GB) y MLX 6-bit (9 GB) caben en tarjetas de 12 GB o más, como una RTX 4070 o superior; bf16 requiere 24 GB o más.
- Opciones de despliegue: vLLM mediante decisio (python -m decisio.serve.vllm_engine), MLX en Mac con Apple silicon y Ollama.
- Latencia y throughput: mediana de 59 ms y percentil 95 de 141 ms por petición en RTX PRO 6000, procesando una petición a la vez; el calculator añade su propio tiempo de lectura al procesar un texto.
- Requiere decisio 0.51.1 o posterior y Python 3.12.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-commit | 11,96B | no disponible | Decisión con probabilidades calibradas | apache-2.0 | Hugging Face, 8 variantes |
| google/gemma-4-12B-it (base) | 12B | no disponible | Generación multimodal | licencia Gemma | Hugging Face |
| Decisio tuned 12B anterior | 12B | no disponible | Decisión con probabilidades | no disponible | Hugging Face |

No se dispone de información sobre otros modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El ajuste se realizó solo sobre texto; la lectura de imágenes es la del modelo base y el calculator, las tareas y el modo thinking no funcionan en peticiones con imágenes.
- El modelo no genera texto: no es adecuado para tareas generativas, de resumen o de conversación abierta.
- Las probabilidades están calibradas para las temperaturas que incluye el repositorio; usarlas con otras temperaturas puede romper la calibración.
- Los últimos dígitos de las probabilidades difieren ligeramente entre formatos (bf16, FP8, MLX).
- Sesgos conocidos: no disponible en la información proporcionada; al heredar el modelo base, es previsible que arrastre sus sesgos.
- Riesgo de alucinación: reducido por el formato de salida cerrado, pero las respuestas a preguntas mal formuladas o fuera de distribución pueden ser poco fiables.
- Limitaciones de contexto e idioma: no disponible.
- Licencia apache-2.0, que permite uso comercial; conviene verificar las condiciones del modelo base Gemma 4 en caso de redistribución.
- Requiere decisio 0.51.1 o posterior y una GPU NVIDIA con vLLM para el despliegue de referencia; el soporte MLX y Ollama se ofrece en variantes separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-commit
- Repositorio decisio: https://github.com/aminry/decisio
- Todas las variantes de Decisio v3: https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
