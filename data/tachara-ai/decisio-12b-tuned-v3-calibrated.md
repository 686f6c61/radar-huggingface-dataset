# tachara-ai/Decisio-12b-tuned-v3-calibrated

## Resumen

Decisio-12b-tuned-v3-calibrated es un modelo de decisión derivado de google/gemma-4-12B-it, desarrollado por tachara-ai. No es un modelo generativo al uso: responde preguntas cerradas sobre un texto (sí/no, elección entre hasta 255 opciones, o una puntuación en una escala definida por el usuario) devolviendo una probabilidad por cada opción en un único forward pass, sin generar texto que haya que parsear. Está pensado para integrarse en decisio, el servidor open source del mismo autor que expone esas probabilidades mediante una API HTTP.

El modelo se ha afinado con un adaptador LoRA fusionado en los pesos sobre Gemma 4 12B, con 11.959.730.224 parámetros (unos 12B), y se distribuye en safetensors con licencia Apache 2.0. La variante "calibrated" está pensada para cuando se utilizan las probabilidades en sí mismas (no solo la respuesta top-1), y el autor afirma que sus probabilidades están calibradas a las temperaturas que se entregan en el repositorio. El modelo base es multimodal (Gemma 4 12B), aunque el ajuste se realizó sobre texto; la lectura de imágenes es la capacidad nativa del modelo base.

Su relevancia radica en el enfoque: en lugar de pedir a un LLM que genere una respuesta y parsearla, Decisio convierte la decisión en una distribución de probabilidad explícita y calibrada, lo que facilita umbrales, enrutamiento y automatización con confianza cuantificable. El autor reporta +11,1 puntos de precisión sobre el modelo base en 5.000 preguntas retenidas, con una latencia mediana de unos 59 ms por petición en una RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste LoRA fusionado en los pesos; tipo declarado en tags: gemma4_unified |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (22 GB), FP8 (12 GB), MLX 8-bit (12 GB), MLX 6-bit (9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, este repo); variantes MLX y FP8 en otros repositorios |
| Modelo base | google/gemma-4-12B-it |
| Tamano del repositorio | 24,0 GB |
| Motor de servicio | vLLM (Linux, una GPU NVIDIA), MLX (Apple silicon), Ollama |
| Version minima de decisio | 0.51.1 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B (google/gemma-4-12B-it) y se ha ajustado mediante un adaptador LoRA que posteriormente se fusionó en los pesos. El resultado es un checkpoint denso de ~12B parámetros en safetensors bf16. La innovación no está en la arquitectura subyacente sino en la formulación de la tarea: el modelo lee un texto ("state") y un conjunto de preguntas tipadas (sí/no, elección entre opciones, puntuación en escala) y produce, en un único forward pass, una probabilidad para cada opción. No hay generación de texto ni decodificación autoregresiva en la respuesta.

El autor no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esa información no está disponible en la model card. Sí se documenta el proceso de calibración: se ajustaron temperaturas sobre una mitad de las preguntas retenidas y la fiabilidad se midió sobre la otra mitad, de modo que cuando el modelo indica 80% de probabilidad acierta aproximadamente el 80% de las veces. El ajuste se realizó sobre texto; las capacidades de visión provienen del modelo base y no del ajuste. El autor menciona además un componente "calculator" (en decisio 0.51.1) que antepone valores exactos de facturas, nóminas, fechas y horas al modelo.

## Capacidades

- Respuesta a preguntas cerradas sobre un texto: sí/no (`noul`), elección entre hasta 255 opciones (`choice`) y puntuación en una escala definida por el usuario (`score`).
- Múltiples preguntas por petición, cada una con su propia distribución de probabilidad.
- Probabilidades calibradas utilizables directamente para umbrales y enrutamiento (variante "calibrated").
- Respuesta en un único forward pass, sin generación de texto que parsear.
- Lectura de imágenes mediante el modelo base (activada con `--images on`), con el placeholder de la imagen en el estado; el ajuste no cubrió visión.
- Integración con el servidor decisio vía API HTTP (`/v1/systemone`).
- Componente calculator para valores exactos de líneas de factura, nómina, fechas y horas (decisio 0.51.1).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo resuelve una decisión por forward pass.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket y preguntas tipadas (urgencia sí/no, categoría entre opciones, severidad en escala) para enrutar automáticamente con umbrales sobre las probabilidades; el ejemplo de la model card clasifica un ticket de acceso como urgente (0,92) y severidad crítica.
- Moderación de contenido: preguntas sí/no sobre un texto con probabilidad de sí, permitiendo fijar umbrales de revisión humana en lugar de depender de una generación ambigua.
- Enrutamiento de correo o mensajes: elección entre categorías definidas por el equipo (facturación, acceso, bug, otros) con la distribución completa para detectar casos de baja confianza.
- Extracción de decisiones en formularios: puntuación en escalas (por ejemplo, 0 a 3) con valor esperado y probabilidades por nivel, útil para priorización.
- Automatización de facturas y nóminas: combinado con el calculator de decisio, verificar líneas y totales con valores exactos y preguntas cerradas sobre anomalías.
- Análisis de imágenes con pregunta cerrada: con `--images on`, clasificar una foto (por ejemplo, "¿el cielo está despejado?") usando la lectura de imagen del modelo base.
- Control de calidad en pipelines: usar la calibración para aceptar automáticamente decisiones con probabilidad alta y derivar a revisión las de baja confianza, con latencias de decenas de milisegundos.

## Benchmarks y rendimiento

| Benchmark | Base Gemma 4 12B | Decisio tuned 12B anterior | Decisio v3 |
|---|---|---|---|
| Precisión en 5.000 preguntas retenidas | 67,7% | 71,6% | 78,8% |
| Check fuera de distribución (1.178 preguntas) | 83,2% | no disponible | 83,9% |

- Ganancia sobre el modelo base: +11,1 puntos; sobre el Decisio tuned 12B anterior: +7,2 puntos, con mejoras en todos los tipos de pregunta.
- Calibración: a las temperaturas entregadas, cuando el modelo indica 80% de probabilidad acierta aproximadamente el 80% de las veces (gráfico de fiabilidad cercano a la diagonal).
- Latencia: mediana de ~59 ms por petición (percentil 95 de 141 ms) en una RTX PRO 6000, una petición a la vez, servido por decisio.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: bf16 ~22 GB, FP8 ~12 GB, MLX 8-bit ~12 GB, MLX 6-bit ~9 GB.
- GPU recomendadas: una GPU NVIDIA con vLLM (el autor cita RTX PRO 6000 para las latencias medidas); FP8 permite tarjetas de ~12-16 GB.
- Consumer GPU: la variante MLX 6-bit (9 GB) y la FP8 (12 GB) caben en GPUs de consumo con suficiente VRAM; la bf16 requiere ~22 GB y no cabe en tarjetas de 16 GB.
- Apple silicon: variantes MLX para Mac.
- Despliegue: vLLM mediante `python -m decisio.serve.vllm_engine --base tachara-ai/Decisio-12b-tuned-v3-calibrated` (decisio 0.51.1 o posterior), MLX y Ollama.
- Latencia: ~59 ms mediana y 141 ms en el percentil 95 por petición en RTX PRO 6000; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-calibrated | ~12B | no disponible | Decisiones cerradas con probabilidades calibradas | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | ~12B | no disponible | LLM generativo multimodal | Gemma (terminos de Google) | Hugging Face |
| Decisio tuned 12B anterior | ~12B | no disponible | Decisiones cerradas | no disponible | Hugging Face (tachara-ai) |

La comparación con LLMs generativos de tamaño similar no es directa: Decisio no genera texto y su métrica es la precisión en preguntas cerradas y la calibración, no benchmarks generativos. No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde preguntas cerradas; no es un generador de texto libre ni un asistente conversacional.
- Requiere el servidor decisio 0.51.1 o posterior; no es un modelo autónomo fuera de ese ecosistema.
- El ajuste se realizó sobre texto; la lectura de imágenes es la del modelo base y el calculator, las tareas y el modo thinking no funcionan en peticiones con imágenes.
- Los datos de benchmarks se limitan a las evaluaciones internas del autor (5.000 preguntas retenidas y 1.178 fuera de distribución); no hay resultados en benchmarks estándar.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinación; al no generar texto, el riesgo de alucinación se traslada a la asignación de probabilidades, que puede ser incorrecta en dominios alejados del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos de Google que deben respetarse.
- La calibración es válida a las temperaturas entregadas; modificarlas puede degradar la fiabilidad de las probabilidades.
- El repositorio tiene pocas descargas (92) y ningún like, por lo que la validación externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-calibrated
- Repositorio decisio: https://github.com/aminry/decisio
- Repositorios de tachara-ai (todas las variantes): https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
