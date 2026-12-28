# RockTheBoat/poziomka-instruct-OPRD-Link-v05-cov-200

## Resumen

Poziomka Instruct OPRD-Link v05-cov-200 es un checkpoint experimental de ajuste fino de instrucciones en polaco, publicado por el usuario RockTheBoat y derivado del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. La arquitectura declarada en los metadatos del repositorio es `bailing_moe`, un transformer de mezcla de expertos (MoE) con código personalizado (`custom_code`), y los pesos completos suman 4.119.797.632 parámetros según los metadatos del Hub. El repositorio ocupa 8,2 GB en formato safetensors.

El modelo pertenece a la línea de experimentos OPRD-Link (On-Policy Replay Distillation con enlace de gradiente) del autor, y esta versión concreta corresponde al paso 200 del denominado Run15, con la variante "cov" seleccionada. El entrenamiento combinó 64 respuestas on-policy y 8 conversaciones de replay supervisado por paso, con una tasa de aprendizaje máxima de 1e-5 y cinco pasos de calentamiento. Es relevante como artefacto de investigación sobre destilación on-policy en modelos MoE, no como modelo listo para producción: la propia model card indica que la calidad conversacional no se ha evaluado en el momento de la publicación.

El modelo es monolingüe (polaco: `pl`), no tiene licencia declarada y no registra descargas ni valoraciones en el momento de la ficha. Su uso principal es la reproducción de experimentos de destilación y el estudio de la dinámica de entrenamiento descrita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `bailing_moe` (transformer con mezcla de expertos), código personalizado (`custom_code`) |
| Parametros totales | 4.119.797.632 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (8,2 GB en el repositorio) |

## Arquitectura y entrenamiento

Los metadatos etiquetan el modelo como `bailing_moe`, una arquitectura de mezcla de expertos, con requerimiento de `trust_remote_code` para cargar el código de modelado personalizado. No se han publicado en la información disponible el número de capas, la dimensión de los expertos, el número de expertos enrutados por token ni la ventana de contexto.

El procedimiento de entrenamiento está descrito con precisión inusual en la model card. Cada uno de los 200 pasos combinó 64 respuestas on-policy y 8 conversaciones de replay supervisado, con LR máximo de 1e-5 y cinco pasos de warmup. Las cuotas objetivo de norma de gradiente por bloque fueron del 50% para geometría y 50% para replay, sin PowerOPD. La geometría parte de emparejamiento de desviación estándar (Var); en los ejecuciones sin control, la cuota secundaria dentro de geometría sube de 0 a 75% a medida que la media móvil de Var de los 50 pasos previos cae de 0,030 a 0,020, y puede volver a bajar. En la variante seleccionada ("cov"), el objetivo secundario estuvo activo durante 76 pasos, con primer paso activo en el 125. El NLL fijo final fue 0,72167 y la fracción truncada, 28,12%. El código de entrenamiento está en el repositorio OPRD-Link enlazado en la model card.

## Capacidades

- Generación de texto en polaco, al ser el único idioma declarado en los metadatos.
- Ajuste para seguimiento de instrucciones conversacionales, si bien la model card indica que la calidad conversacional no se ha evaluado al publicar.
- Capacidad de codificación/decodificación con código de modelado personalizado (`custom_code`) derivado de la arquitectura `bailing_moe`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Estudio de destilación on-policy en arquitecturas MoE: el checkpoint permite reproducir y analizar la dinámica descrita en la model card (cuotas de norma de gradiente, evolución de la varianza, activación del objetivo secundario en el paso 125) junto con el código de entrenamiento publicado de OPRD-Link.
- Evaluación experimental de checkpoints intermedios: al tratarse del paso 200 de un Run15 con variante "cov", es útil como punto de comparación frente a la variante de control (Var puro) y frente a checkpoints anteriores de la misma ejecución.
- Investigación lingüística en polaco: el modelo está entrenado y etiquetado solo para polaco, por lo que sirve como base para experimentos de generación o ajuste específico en ese idioma, siempre que se valide la calidad previamente, dado que no hay evaluaciones publicadas.
- Pruebas de infraestructura de inferencia con código personalizado: al requerir `trust_remote_code`, es un caso de prueba para pipelines que cargan modelos con implementaciones de atención y MoE propias en entornos aislados.
- Base para comparativas de destilación con replay: la composición 64 on-policy + 8 replay por paso y el NLL fijo final de 0,72167 aportan puntos de referencia para experimentos similares con modelos MoE de ~4.000 millones de parámetros.
- Ajuste posterior en tareas en polaco: con licencia no declarada, cualquier uso posterior (clasificación, resumen, generación controlada) queda condicionado a aclarar los términos de uso con el autor antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: NLL fijo final de 0,72167, fracción truncada del 28,12% y 76 pasos con el objetivo secundario activo (primer paso activo, 125). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa derivada del tamaño del repositorio (8,2 GB en safetensors), la carga en precisión de entrenamiento (bf16/fp16) requeriría del orden de 16 GB solo para pesos; sin embargo, se desconoce el número de parámetros activos del MoE y el formato y configuración concretos del checkpoint.
- GPU recomendadas: no disponible. Para un modelo MoE de ~4.000 millones de parámetros en bf16, una GPU con 24 GB (por ejemplo, RTX 4090 o A10G) sería el mínimo razonable para inferencia, pero no hay datos publicados por el autor que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible. Los 8,2 GB del repositorio sugieren que en bf16 podría ser posible en tarjetas de consumo de 16-24 GB si el soporte de código personalizado funciona, pero esto no está verificado en la información disponible.
- Opciones de despliegue: no disponibles. No se ha publicado integración con vLLM, llama.cpp, Ollama o TGI; el requisito de `trust_remote_code` condiciona cualquier integración.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

En la información proporcionada solo se identifica el modelo base y el repositorio de entrenamiento. No hay datos de benchmarks ni de licencia del modelo base, por lo que la comparativa cuantitativa no es posible.

| Modelo | Parametros | Contexto | Licencia | Generación propietaria / relación |
|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v05-cov-200 | 4.119.797.632 (pesos completos; activos no disponibles) | no disponible | no disponible | this |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 | no disponible | no disponible | no disponible | modelo base del que deriva (finetune) |
| Otros modelos MoE ~4B en polaco | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Calidad no evaluada: la model card indica explícitamente que la calidad conversacional no se ha evaluado en el momento de la publicación; no debe asumirse que el modelo responda bien en tareas conversacionales.
- Licencia no disponible: sin licencia declarada, no hay términos claros para uso comercial ni para redistribución; es imprescindible contactar con el autor antes de cualquier empleo fuera de la investigación.
- Riesgo de alucinación: sin datos de benchmarks ni evaluaciones, no hay evidencia sobre la fiabilidad factual del modelo.
- Monolingüe: solo declara polaco (`pl`); no hay información sobre su comportamiento en castellano u otros idiomas.
- Código personalizado: requiere `trust_remote_code`, lo que implica ejecutar código del autor del checkpoint. La propia model card recomienda revisar el código antes de habilitarlo.
- Contexto y parámetros activos desconocidos: no se ha publicado la longitud de contexto ni el número de parámetros activos del MoE, lo que impide planificar presupuestos de memoria y latencia.
- Checkpoint intermedio: se trata del paso 200 de un experimento, no de una versión final; los resultados deben interpretarse como parte de un proceso de investigación.
- Rendimiento en producción: la combinación de fracción truncada del 28,12% en entrenamiento, ausencia de evaluaciones y estado experimental desaconseja su uso directo en producción sin validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v05-cov-200
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link
