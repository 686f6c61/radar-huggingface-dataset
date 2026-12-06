# tachara-ai/Decisio-12b-tuned-v3-fp8-calibrated

## Resumen

Decisio-12b-tuned-v3-fp8-calibrated es un modelo de decisión derivado de google/gemma-4-12B-it, publicado por tachara-ai. No es un modelo generativo al uso: responde preguntas cerradas sobre un texto (sí/no, elección única entre hasta 255 opciones, puntuación en una escala definida por el usuario) devolviendo una probabilidad para cada opción en un único forward pass, sin generar texto que haya que parsear. Está pensado para integrarse en decisio, el servidor open source del mismo autor que expone estas decisiones como un endpoint HTTP.

El modelo parte de Gemma 4 12B, al que se le ha aplicado un adaptador LoRA fusionado en los pesos y un ajuste fino específico para la tarea de decisión. Esta variante concreta es la versión "calibrated" en FP8, con pesos cuantizados mediante compressed-tensors y un total de 11.959.730.224 parámetros, lo que ocupa aproximadamente 12 GB en disco (el repositorio completo son 13,1 GB). La versión "calibrated" está pensada para cuando se utilizan las probabilidades en sí mismas, a diferencia de la variante "commit", orientada a respuestas sí/no sobre las que se actúa directamente.

Su relevancia radica en dos puntos: primero, mejora la precisión del modelo base en +11,1 puntos sobre 5.000 preguntas retenidas (78,8% frente a 67,7% del base y 71,6% de la versión tuned anterior de 12B), manteniendo el rendimiento fuera de distribución (83,9% frente a 83,2% del base en un chequeo de 1.178 preguntas). Segundo, sus probabilidades están calibradas: cuando el modelo indica 80%, acierta aproximadamente el 80% de las veces a las temperaturas que distribuye el repositorio. La licencia es Apache 2.0 y requiere decisio 0.51.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajuste fino con LoRA fusionado en los pesos |
| Parametros totales | 11.959.730.224 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (esta variante); el proyecto ofrece además bf16, MLX 8-bit y MLX 6-bit en otros repositorios |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Gemma 4 12B, sobre el que se ha aplicado un ajuste fino con un adaptador LoRA que posteriormente se fusiona en los pesos. La innovación principal no está en la arquitectura sino en la cabeza de decisión: en lugar de generar texto, el modelo produce logits que se interpretan como probabilidades sobre un conjunto tipado de opciones (sí/no, elección entre opciones, escala numérica). Esto elimina la necesidad de parsear la salida y permite obtener varias decisiones en una sola pasada hacia delante.

El ajuste se ha realizado específicamente para la tarea de decisión, con una variante "calibrated" que ajusta las temperaturas para que las probabilidades emitidas coincidan con la frecuencia real de acierto. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo base conserva las capacidades de lectura de imágenes, aunque el ajuste se realizó sobre texto: la lectura de imágenes es la del modelo base y el calculador, las tareas y el modo thinking no se ejecutan en peticiones con imágenes.

## Capacidades

- Respuesta a preguntas cerradas sobre un texto: sí/no (tipo `noul`), elección única entre hasta 255 opciones (tipo `choice`) y puntuación en una escala definida por el usuario (tipo `score`).
- Múltiples preguntas por petición, resueltas en un único forward pass.
- Salida de probabilidades calibradas para cada opción, aptas para umbrales y decisiones automatizadas.
- Soporte de un "calculador" que aporta valores exactos para líneas de factura, nómina, fechas y horas, colocado delante del modelo (requiere decisio 0.51.1).
- Lectura de imágenes heredada del modelo base (Gemma 4 12B), activable con `--images on`, aunque el ajuste se hizo sobre texto.
- Integración con vLLM en Linux con GPU NVIDIA, con MLX en Mac con Apple silicon y con Ollama.
- No genera texto: la salida es siempre una estructura de probabilidades, no una respuesta en lenguaje natural.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica urgencia (sí/no), categoría (elección entre opciones) y severidad (escala) en una sola petición, como muestra el ejemplo de la model card con un ticket de acceso y nómina.
- Enrutamiento automático de correo o formularios: asignar cada mensaje a un equipo mediante `choice` con criterios definidos, usando la probabilidad para derivar a revisión humana cuando la confianza es baja.
- Moderación de contenido con umbrales: preguntas de sí/no sobre si un texto cumple una política, aprovechando la calibración para fijar umbrales de probabilidad con significado real.
- Extracción de señales de calidad en pipelines de datos: puntuar textos en una escala definida (por ejemplo, relevancia o toxicidad) sin generar texto que haya que parsear.
- Verificación de facturas y nóminas: combinación del calculador (valores exactos de líneas, fechas y horas) con preguntas de sí/no sobre si los importes cuadran.
- Clasificación en producción de bajo coste: al resolverse en un forward pass y con una latencia mediana de unos 45 ms (percentil 95 de 94 ms) en una RTX PRO 6000, encaja en servicios que necesitan muchas decisiones por segundo.
- Análisis de imágenes con preguntas cerradas: usando `--images on`, responder sí/no o elegir opción sobre el contenido de una imagen, con la lectura visual del modelo base.

## Benchmarks y rendimiento

| Benchmark | Decisio v3 | Tuned 12B anterior | Gemma 4 12B base |
|---|---|---|---|
| Precisión en 5.000 preguntas retenidas | 78,8% | 71,6% | 67,7% |
| Chequeo fuera de distribución (1.178 preguntas) | 83,9% | No disponible | 83,2% |

La model card indica que las ganancias se producen en todos los tipos de pregunta. La calibración se evalúa con un gráfico de fiabilidad: cuando el modelo indica una probabilidad del 80%, acierta aproximadamente el 80% de las veces, usando la mitad de las preguntas retenidas que no se emplearon para ajustar las temperaturas. La latencia medida en una RTX PRO 6000 es de 45 ms de mediana y 94 ms en el percentil 95, con peticiones de una en una; el calculador añade su propio tiempo de lectura cuando procesa un texto.

## Requisitos de hardware

- VRAM estimada: unos 12 GB para esta variante FP8; 22 GB para la variante bf16; 12 GB para MLX 8-bit y 9 GB para MLX 6-bit.
- GPU recomendadas: NVIDIA con al menos 12 GB para FP8 con vLLM (la model card cita una RTX PRO 6000 para las mediciones); Mac con Apple silicon para las variantes MLX.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más para la variante FP8; las variantes MLX 6-bit reducen el requisito a unos 9 GB en Apple silicon.
- Opciones de despliegue: vLLM mediante `decisio[serve]` (Linux, Python 3.12), MLX en Mac y Ollama.
- Latencia y throughput: mediana de 45 ms y percentil 95 de 94 ms por petición en una RTX PRO 6000, procesando una petición a la vez; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (5.000 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-fp8-calibrated | 11,96B | No disponible | 78,8% | Apache 2.0 | Hugging Face (FP8, bf16, MLX) |
| Decisio 12B tuned anterior | 12B | No disponible | 71,6% | Apache 2.0 | Hugging Face |
| Gemma 4 12B base | 12B | No disponible | 67,7% | Apache 2.0 | Hugging Face |

La comparación con modelos de decisión de otros proveedores no está disponible en la información proporcionada. Frente a un LLM generativo genérico, la diferencia clave es que Decisio no genera texto y devuelve probabilidades calibradas directamente, lo que elimina el parseo y permite umbrales con significado probabilístico.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas en lenguaje natural, solo probabilidades sobre opciones tipadas.
- El ajuste se realizó sobre texto; la lectura de imágenes es la del modelo base y el calculador, las tareas y el modo thinking no funcionan en peticiones con imágenes.
- Requiere decisio 0.51.1 o superior y, para vLLM, Linux con GPU NVIDIA; no es un modelo que se pueda usar directamente con un pipeline estándar de transformers sin el servidor.
- La calibración es válida a las temperaturas que distribuye el repositorio; modificarlas puede romper la correspondencia entre probabilidad y frecuencia de acierto.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados; la información disponible no permite evaluar el comportamiento multilingüe.
- Riesgo de alucinación inherente al modelo base en la interpretación del texto, aunque la salida estructurada limita el impacto al no generar contenido libre.
- Los resultados de benchmarks provienen de la model card del autor y no de una evaluación independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 12B de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-fp8-calibrated
- Repositorio del servidor decisio: https://github.com/aminry/decisio
- Otros repositorios de Decisio v3 (bf16, MLX 8-bit, MLX 6-bit): https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
