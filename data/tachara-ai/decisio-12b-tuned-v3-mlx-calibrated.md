# tachara-ai/Decisio-12b-tuned-v3-mlx-calibrated

## Resumen
Decisio-12b-tuned-v3-mlx-calibrated es un modelo de decisión cerrada construido sobre Google Gemma 4 12B (google/gemma-4-12B-it) mediante un adaptador LoRA fusionado en los pesos. Lo desarrolla tachara-ai y su propósito no es generar texto, sino responder preguntas tipadas sobre un texto de entrada (sí/no, elección entre hasta 255 opciones, puntuación en una escala definida) devolviendo una probabilidad por opción en un único forward pass. Esto elimina la necesidad de parsear salidas generadas y permite integrar el modelo como clasificador probabilístico dentro de pipelines de decisión.

La variante "calibrated" está pensada para usar las probabilidades como valores fiables, no solo la respuesta top-1. El repositorio concreto es la versión MLX de 6 bits (9 GB), orientada a Mac con Apple silicon, aunque la familia incluye formatos bf16 (22 GB), FP8 (12 GB) y MLX 8 bits (12 GB). Requiere decisio 0.51.1 o superior como servidor de inferencia.

Con 11.907.350.272 parámetros (~11,9 mil millones) y licencia Apache 2.0, es relevante para equipos que necesitan clasificación y scoring estructurado con incertidumbre calibrada, sin depender de un LLM generativo con parsing frágil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 12B) con LoRA fusionado; variante MLX |
| Parametros totales | 11.907.350.272 (~11,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits (este repo); familia: bf16, FP8, MLX 8 bits, MLX 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6 bits) |

## Arquitectura y entrenamiento
El modelo parte de Gemma 4 12B instruct y aplica un ajuste fino con LoRA que se fusiona en los pesos finales, dando lugar a un modelo denso de ~11,9 B parámetros. La innovación principal no está en la arquitectura del transformer sino en la cabeza de decisión: el modelo lee un texto y un conjunto de preguntas tipadas y produce, en un solo forward pass, una distribución de probabilidad sobre las opciones de cada pregunta (tipo noul para sí/no, choice para selección múltiple y score para escalas). No genera tokens de respuesta.

El entrenamiento se orientó a calibración: según la model card, sobre 5.000 preguntas held-out el modelo alcanza 78,8% de acierto top-1 frente al 67,7% del Gemma 4 12B base (+11,1 puntos) y al 71,6% del Decisio 12B tuned anterior (+7,2). Además, mantiene el rendimiento fuera de distribución (83,9% en un chequeo de 1.178 preguntas, frente a 83,2% del base) y presenta curvas de fiabilidad cercanas a la diagonal, es decir, cuando declara 80% de probabilidad acierta aproximadamente el 80% de las veces a las temperaturas publicadas. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Respuesta a preguntas cerradas tipo sí/no con probabilidad asociada (noul).
- Elección única entre hasta 255 opciones con distribución de probabilidades completa.
- Puntuación en una escala definida por el usuario, devolviendo nivel esperado y distribución.
- Varias preguntas por petición en un único forward pass.
- Calibración de probabilidades utilizable directamente para umbrales y decisiones.
- Calculadora integrada (vía decisio 0.51.1) para valores exactos de líneas de factura, nómina, fechas y horas, antepuesta al modelo.
- Soporte de imágenes opcional mediante un add-on de visión (~100 MB) del modelo base; en peticiones con imágenes no se ejecutan calculadora, tareas ni thinking.
- Sin tool calling ni function calling documentados.
- Sin modo agente ni razonamiento multi-paso documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Triaje de tickets de soporte: clasificar urgencia (sí/no), categoría (choice entre billing, access, bug, other) y severidad (score) en una sola llamada, usando las probabilidades para enrutar y priorizar.
- Moderación de contenido: decidir si un texto cumple una política con umbral calibrado, aprovechando que la probabilidad declarada es fiable para fijar cortes operativos.
- Enrutamiento de correo o formularios: elegir el departamento o flujo adecuado entre decenas de opciones con distribución de probabilidad para casos ambiguos.
- Verificación de facturas y nóminas: combinar la calculadora integrada con preguntas de sí/no para validar totales, fechas y coherencia de líneas.
- Encuestas y scoring de sentimiento o calidad: convertir texto libre en puntuaciones en una escala definida con distribución asociada, útil para analítica agregada.
- Clasificación en pipelines ETL: etiquetar registros de forma determinista y probabilística, sin parsing de texto generado, facilitando la integración en sistemas existentes.
- Análisis de imágenes con preguntas cerradas: usar el add-on de visión para responder sí/no o elegir categoría sobre una foto, con la limitación de que no hay calculadora ni thinking en esas peticiones.

## Benchmarks y rendimiento

| Benchmark | Decisio v3 | Decisio 12B previo | Gemma 4 12B base |
|---|---|---|---|
| Acierto top-1 en 5.000 preguntas held-out | 78,8% | 71,6% | 67,7% |
| Chequeo fuera de distribución (1.178 preguntas) | 83,9% | no disponible | 83,2% |
| Calibración (fiabilidad) | cercana a la diagonal a las temperaturas publicadas | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la información disponible.

## Requisitos de hardware
- VRAM estimada: 9 GB para esta variante MLX 6 bits; 12 GB para FP8 y MLX 8 bits; 22 GB para bf16.
- GPU recomendadas: Apple silicon (MLX) para esta variante; GPU con vLLM para las variantes bf16/FP8; también soportado en Ollama.
- Cabe en GPU de consumo: sí, la variante MLX 6 bits en Mac con memoria unificada suficiente; las variantes de 12 GB en GPUs consumer con 12-16 GB.
- Opciones de despliegue: decisio 0.51.1+ con backend MLX, vLLM o Ollama.
- Latencia y throughput: no disponibles; la calculadora añade decenas de milisegundos por petición cuando procesa texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-mlx-calibrated | ~11,9 B | no disponible | Decisión cerrada con probabilidades calibradas | apache-2.0 | Hugging Face (8 variantes) |
| Gemma 4 12B it (base) | ~12 B | no disponible | LLM generativo instruct | licencia Gemma | Hugging Face |
| Decisio 12B tuned previo | ~12 B | no disponible | Decisión cerrada | no disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo no genera texto: solo responde preguntas cerradas tipadas; no sirve para generación libre.
- El ajuste se realizó sobre texto; las capacidades de visión provienen del modelo base y no se benefician del tuning.
- En peticiones con imágenes no se ejecutan calculadora, tareas ni thinking.
- No hay datos publicados sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación en las probabilidades si la entrada queda muy fuera de la distribución de entrenamiento, aunque el chequeo fuera de distribución reportado es favorable.
- Requiere decisio 0.51.1 o superior; la integración con otras herramientas no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 12B de Google.
- El repositorio tiene pocas descargas (89) y ningún like en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx-calibrated
- Repositorio decisio: https://github.com/aminry/decisio
- Familia Decisio v3 (ocho repositorios): https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
