# Tohirju/sl-mica

## Resumen

sl-mica es un modelo de lenguaje publicado por el usuario Tohirju en Hugging Face bajo un repositorio de acceso restringido (gated). El modelo tiene 8.953.803.264 parámetros totales (aproximadamente 8,95 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio, y sus pesos están en formato safetensors con un tamaño de repositorio de 17,9 GB, coherente con pesos en precisión de 16 bits.

La etiqueta de arquitectura del repositorio es `qwen3_5_text`, lo que indica que se trata de un modelo derivado o ajustado a partir de la familia Qwen 3.5 en su variante de texto. No obstante, no se dispone de información publicada sobre el proceso de entrenamiento, los datos utilizados ni las capacidades específicas del modelo.

La relevancia de esta ficha es limitada por la escasez de documentación: no hay model card descriptiva, no se han publicado resultados de benchmarks y el acceso está restringido, lo que impide su evaluación directa sin aceptar las condiciones del autor. Se recomienda precaución antes de considerarlo para entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (según etiqueta del repositorio); detalles no disponibles |
| Parametros totales | 8.953.803.264 (≈8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única información disponible sobre la arquitectura es la etiqueta `qwen3_5_text`, que sugiere una base Qwen 3.5 en modalidad exclusivamente textual. No se han publicado detalles sobre el número de capas, la dimensión oculta, el tipo de atención, la estrategia de tokenización ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco hay información sobre el corpus de entrenamiento (número de tokens, composición del dataset, proporción de código o multilingüismo), ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado. El tamaño del repositorio (17,9 GB) es consistente con un modelo denso de ~9B parámetros en 16 bits, pero no permite inferir nada sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto: capacidad esperable por su naturaleza de modelo de lenguaje, aunque no verificada documentalmente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación interna de modelos derivados de Qwen: el modelo puede emplearse en entornos controlados para comparar su comportamiento frente a la base Qwen 3.5 original, dado su tamaño de ~9B parámetros y su formato safetensors compatible con frameworks estándar.
- Experimentación académica con modelos de acceso restringido: útil para estudiar el efecto de ajustes posteriores sobre una base conocida, siempre que se acepten las condiciones del repositorio.
- Prototipado de asistentes conversacionales en local: con ~9B parámetros, puede desplegarse en una GPU de 24 GB en cuantización de 8 bits para pruebas de concepto, aunque sin garantías documentadas de calidad.
- Fine-tuning específico de dominio: al estar en safetensors y tener un tamaño manejable, es candidato para ajuste supervisado en tareas verticales (legal, sanitario, atención al cliente), previa verificación de la licencia.
- Investigación sobre alineación y sesgos: permite analizar el comportamiento de un modelo ajustado sobre base Qwen sin documentación pública, como caso de estudio de transparencia.
- Despliegue en pipelines de generación de texto de baja criticidad: con las debidas salvaguardas, para tareas de resumen o redacción asistida donde la revisión humana esté garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda GPU de 24 GB o superior.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos, viable en GPUs de 12-16 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos, viable en GPUs consumer de 8 GB, aunque con pérdida de calidad no evaluada.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegue concurrente; RTX 4090 (24 GB) para FP16 en single-GPU; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en cuantizaciones de 8 y 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: al ser safetensors con arquitectura tipo Qwen, es compatible previsiblemente con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). No confirmado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Benchmarks públicos |
|---|---|---|---|---|---|
| sl-mica (Tohirju) | ≈8,95B | no disponible | other | gated | no |
| Qwen 2.5 7B | 7,6B | 128K | Apache 2.0 | abierto | sí |
| Llama 3.1 8B | 8,0B | 128K | Llama 3.1 Community | abierto | sí |
| Mistral 7B v0.3 | 7,2B | 32K | Apache 2.0 | abierto | sí |

La comparación es estructural: sl-mica se sitúa en el mismo rango de parámetros que los modelos citados, pero carece de documentación pública, benchmarks y licencia clara, lo que lo hace no comparable en términos de fiabilidad para producción.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluaciones publicadas, no es posible estimar su fiabilidad.
- Licencia "other" sin texto visible: impide determinar si se permite uso comercial; es imprescindible revisar las condiciones del repositorio antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría externa.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de terceros.
- Fecha de creación futura (2026-09-21): inconsistencia temporal que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tohirju/sl-mica
