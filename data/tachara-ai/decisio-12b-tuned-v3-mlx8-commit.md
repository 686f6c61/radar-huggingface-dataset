# tachara-ai/Decisio-12b-tuned-v3-mlx8-commit

## Resumen

Decisio-12b-tuned-v3-mlx8-commit es un modelo de lenguaje especializado en responder preguntas cerradas sobre un texto, devolviendo una probabilidad para cada opción posible en un único forward pass, sin generar texto. Lo desarrolla tachara-ai como parte del proyecto de código abierto decisio, un servidor que transforma un texto y preguntas tipadas (sí/no, elección única entre hasta 255 opciones, puntuación en una escala definida) en probabilidades accionables. Está construido sobre Google Gemma 4 12B (google/gemma-4-12B-it) mediante un adaptador LoRA fusionado en los pesos.

La relevancia de este modelo radica en su enfoque: en lugar de generar una respuesta textual que luego haya que parsear, expone directamente la distribución de probabilidad sobre las opciones, lo que simplifica la integración en pipelines de decisión automatizada y permite calibrar la confianza. Según la model card, supera al modelo base en 11,1 puntos de precisión sobre 5.000 preguntas reservadas (78,8% frente a 67,7%), con ganancias en todos los tipos de pregunta y una calibración de probabilidades cercana a la diagonal.

Esta variante concreta es la versión "commit" en formato MLX de 8 bits (12 GB), pensada para ejecutarse en Macs con Apple Silicon. El repositorio incluye 11.907.350.272 parámetros en safetensors, ocupa 12,7 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B) con adaptador LoRA fusionado; tag `gemma4_unified` |
| Parametros totales | 11.907.350.272 (~11,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); otras variantes del proyecto: bf16 22 GB, FP8 12 GB, MLX 6-bit 9 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B (google/gemma-4-12B-it), un transformer decoder-only de aproximadamente 11,9 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino mediante un adaptador LoRA que posteriormente se fusionó en los pesos finales, de modo que la inferencia no requiere cargar el adaptador por separado. El resultado es un modelo que, en lugar de generar tokens de respuesta, produce una distribución de probabilidad sobre las opciones definidas en la consulta en un solo forward pass.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí especifica el procedimiento de evaluación: precisión medida sobre preguntas reservadas (fuera de entrenamiento), leídas de forma idéntica para los tres modelos comparados (bf16, mismo layout de prompt), y un gráfico de fiabilidad calculado sobre la mitad de las preguntas reservadas que no se usaron para ajustar las temperaturas. El modelo incorpora además un "calculador" (calculator) que antepone al modelo valores exactos para líneas de facturas, nóminas, fechas y horas, disponible a partir de decisio 0.51.1.

## Capacidades

- Respuesta a preguntas cerradas: sí/no (tipo `noul`), elección única entre hasta 255 opciones (tipo `choice`) y puntuación en una escala definida por el usuario (tipo `score`), con varias preguntas por petición.
- Salida de probabilidades por opción en un único forward pass, sin generación de texto que parsear.
- Calibración de confianza: según la model card, cuando indica 80% acierta aproximadamente el 80% de las veces, a las temperaturas que distribuye el repositorio.
- Procesamiento de imágenes: soporte opcional mediante un complemento de visión de unos 100 MB que decisio descarga en el primer arranque; la lectura de imágenes es la del modelo base (este modelo se ajustó sobre texto) y el calculador, las tareas y el modo thinking no se ejecutan en peticiones con imágenes.
- Calculador integrado para valores exactos de facturas, nóminas, fechas y horas (decisio 0.51.1 o posterior).
- No disponible: soporte de tool calling, function calling, agentes multi-paso o modo thinking documentados en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: clasificar urgencia (sí/no), categoría (elección entre billing, access, bug, other) y severidad (escala) en una sola petición, como muestra el ejemplo de la model card con un ticket de 40 empleados sin acceso y nómina pendiente.
- Moderación de contenido: decidir si un texto cumple una política concreta mediante preguntas sí/no y obtener la probabilidad asociada para fijar umbrales de revisión humana.
- Enrutamiento de correo o formularios: asignar cada mensaje a un equipo o departamento mediante una pregunta de elección única con hasta 255 opciones, aprovechando la distribución de probabilidad para detectar casos ambiguos.
- Extracción de señales para scoring: puntuar reseñas, leads o incidencias en una escala definida por el usuario y usar la puntuación media más la confianza como entrada de un sistema de priorización.
- Verificación de datos en documentos financieros: con el calculador integrado, comprobar líneas de facturas, nóminas y fechas antes de responder preguntas cerradas sobre su coherencia.
- Clasificación de imágenes en flujos documentales: con el complemento de visión, responder preguntas cerradas sobre una fotografía o captura (por ejemplo, si el cielo está despejado) en el mismo formato de petición.
- Automatización de encuestas y anotación: convertir textos abiertos en etiquetas discretas con probabilidad asociada, útil para anotación asistida y control de calidad.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B base | Decisio 12B anterior | Decisio v3 |
|---|---|---|---|
| Precisión en 5.000 preguntas reservadas | 67,7% | 71,6% | 78,8% |
| Mejora sobre el base | — | +3,9 pts | +11,1 pts |
| Verificación fuera de distribución (1.178 preguntas) | 83,2% | no disponible | 83,9% |

Datos de latencia y memoria de la model card (Apple M5 Pro, 64 GB, MLX 8-bit, 100 peticiones de longitud mixta, una a una): mediana de aproximadamente 0,9 s por petición, percentil 95 de 1,07 s, y pico de 14,4 GiB para el servidor completo (pesos MLX 8-bit, tagger del calculador en CPU y runtime).

## Requisitos de hardware

- VRAM/memoria: la variante MLX 8-bit ocupa 12 GB de pesos; el servidor completo alcanzó un pico de 14,4 GiB en un Mac de 64 GB. La variante bf16 requiere 22 GB; FP8, 12 GB; MLX 6-bit, 9 GB.
- GPU recomendadas: Apple Silicon con MLX (probado en M5 Pro con 64 GB); GPU con vLLM para las variantes no MLX; también soportado en Ollama.
- GPU de consumo: la variante MLX 8-bit (12 GB) y la de 6 bits (9 GB) son aptas para equipos con memoria unificada suficiente; no se especifican requisitos para GPUs de consumo NVIDIA en la información disponible.
- Despliegue: decisio 0.51.1 o posterior con backend MLX (`pip install "decisio[mlx]"`), backend vLLM en GPU, u Ollama. Para imágenes, `decisio[mlx-images]` y `--images on`.
- Latencia: mediana de ~0,9 s y p95 de ~1,07 s por petición en M5 Pro; el tagger del calculador añade decenas de milisegundos en CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (5.000 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-mlx8-commit | ~11,9 B | no disponible | 78,8% | Apache 2.0 | Hugging Face (8 variantes) |
| Gemma 4 12B (base) | ~12 B | no disponible | 67,7% | no disponible en la informacion | Hugging Face (google/gemma-4-12B-it) |
| Decisio 12B tuned anterior | ~12 B | no disponible | 71,6% | no disponible en la informacion | Hugging Face (tachara-ai) |

No se dispone de datos de benchmarks de terceros ni de modelos comparables fuera de la familia Decisio y su base Gemma 4 12B en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para preguntas cerradas con opciones predefinidas; no es un modelo generativo de texto libre y no debe usarse como tal.
- La lectura de imágenes proviene del modelo base y no fue ajustada; el calculador, las tareas y el modo thinking no se ejecutan en peticiones con imágenes.
- La calibración de probabilidades está validada a las temperaturas que distribuye el repositorio; modificarlas puede degradar la fiabilidad declarada.
- No se documentan sesgos conocidos, composición del dataset de ajuste ni idiomas soportados, lo que limita la evaluación de riesgos en dominios sensibles.
- Riesgo de alucinación inherente al modelo base en la interpretación de textos ambiguos; la salida probabilística mitiga pero no elimina este riesgo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Gemma 4 12B, cuyos términos no se detallan en la información disponible.
- Requiere decisio 0.51.1 o posterior; versiones anteriores no son compatibles con esta variante.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con textos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx8-commit
- Repositorio del servidor decisio: https://github.com/aminry/decisio
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Resto de variantes de Decisio v3: https://huggingface.co/tachara-ai
