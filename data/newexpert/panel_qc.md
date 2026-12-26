# newexpert/panel_qc

## Resumen

`newexpert/panel_qc` es un artefacto publicado en Hugging Face por el usuario `newexpert`, etiquetado con el framework **Core ML** y la región `us`, con un tamaño de repositorio de 0,0 GB (50 KB según la model card). Por la información disponible no se trata de un modelo de lenguaje generativo, sino de un modelo de visión de tamaño mínimo (entrada de imagen de 299x299 píxeles y 50 KB de pesos) cuya model card describe un proceso de selección entre varios candidatos ("CandA", "CandB", "CandC", "CandD") sujeto a compuertas de calidad ("recall gate") sobre una tarea de detección de "hairline", aparentemente un control de calidad de paneles.

La documentación es extremadamente escasa: no se indica autoría institucional, arquitectura, dataset, licencia ni idiomas. La relevancia actual es limitada y debe evaluarse con cautela: el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, se creó el 26 de diciembre de 2026 y la model card parece más un registro interno de experimentos que una ficha publicable de modelo.

Dado el contexto (Core ML, 299x299, 50 KB), el modelo encaja en el perfil de un clasificador o detector muy ligero destinado a ejecución en dispositivo (Apple), probablemente para inspección visual en línea de fabricación. No obstante, todos los detalles técnicos deben considerarse **no disponibles** salvo los explícitamente citados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (peso del artefacto: 50 KB) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 299x299) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | Core ML (MLModel / mlpackage), según el tag `coreml` |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna: no consta si es una CNN, un transformer de visión u otra familia, ni el número de capas, cabezas o canales. El único dato estructural es el tamaño de entrada, **299x299 píxeles**, y el tamaño del artefacto, **50 KB**, lo que sugiere un modelo muy compacto orientado a inferencia en dispositivo mediante Core ML. Tampoco se detalla el formato de salida (clasificación, segmentación, detección por cajas) ni el número de clases.

Respecto al entrenamiento, la model card documenta un procedimiento de selección entre cuatro candidatos: "CandA" y "CandB" no superaron la compuerta ("stayed below the gate"), "CandC" superó la compuerta de *recall* pero cambió el tamaño del tensor de entrada ("changed the input tensor size") y fue descartado, y "CandD" superó todas las compuertas y fue declarado ganador. El único metrol citado es un **recall del 8 %** en la prueba de "hairline" para la línea base ("Baslein", probable errata de *Baseline*). No se especifica el número de tokens, la composición del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO.

## Capacidades

- Visión por computador en dispositivo: el tag `coreml` indica que el artefacto está pensado para ejecutarse en el ecosistema Apple (Core ML), no para servido en servidor GPU convencional.
- Entrada de imagen fija de 299x299 píxeles.
- Inspección de "hairline" (detección de defectos lineales finos) aparentemente en paneles, según la descripción de la model card; sin confirmación del formato de salida ni de las métricas finales del candidato ganador.
- No consta soporte de *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües.
- No consta modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Control de calidad en línea de fabricación de paneles: uso hipotético para detectar defectos tipo "hairline" sobre imágenes de 299x299 en un flujo de inspección, ejecutando el modelo localmente vía Core ML en un dispositivo Apple.
- Precribado visual en dispositivo móvil o en macOS: al ocupar alrededor de 50 KB, podría integrarse en aplicaciones nativas sin dependencia de red, si bien la ausencia de métricas del candidato ganador impide garantizar su idoneidad.
- Prototipado de pipelines de inspección: válido como punto de partida experimental para comprobar la integración con Core ML y el preprocesado a 299x299 antes de sustituirlo por un modelo con documentación completa.
- Filtrado de candidatos en experimentos internos: el propio proceso descrito (compuertas de *recall* y verificación de forma del tensor de entrada) puede replicarse como plantilla metodológica de selección de modelos.
- Evaluación comparativa de compuertas de calidad: sirve como ejemplo documentado de por qué conviene comprobar el tamaño de entrada en cada candidato antes de aceptarlo.
- Formación interna: ejemplo de model card insuficiente para producción, útil para ilustrar qué datos mínimos deben publicarse (licencia, arquitectura, métricas).

## Benchmarks y rendimiento

| Métrica | Resultado | Notas |
|---|---|---|
| Hairline recall (línea base) | 8 % | Candidato "Baslein" |
| Hairline recall (CandA, CandB) | Por debajo de la compuerta | Valor exacto no disponible |
| Hairline recall (CandC) | Superó la compuerta, pero cambió el tamaño del tensor de entrada | Valor exacto no disponible |
| Candidato ganador (CandD) | Superó todas las compuertas | Valores exactos no disponibles |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se reportan precisión, *recall* final ni matriz de confusión del candidato ganador.

## Requisitos de hardware

- Almacenamiento: 50 KB de pesos según la model card (repositorio reportado como 0,0 GB), por lo que el espacio en disco es irrelevante.
- VRAM: al ser un modelo Core ML orientado a dispositivo, no aplica el concepto de VRAM de GPU dedicada; se ejecutaría en CPU, GPU o Neural Engine de Apple a través de Core ML.
- GPU recomendadas: no disponible; no se documenta requisito de GPU CUDA, A100, H100 ni RTX.
- GPU de consumo: compatible teóricamente con cualquier Apple Silicon o Mac con Core ML, sin datos de latencia publicados.
- Opciones de despliegue: Core ML (única indicada por los tags); no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni métricas suficientes para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Documentación mínima: no consta arquitectura, licencia, idioma, pipeline ni formato de salida, lo que impide evaluar su idoneidad para uso productivo.
- Sin licencia declarada: no puede asumirse permiso para uso comercial; cualquier despliegue requeriría contactar con el autor.
- Métricas insuficientes: solo se cita un *recall* del 8 % de la línea base y la superación cualitativa de compuertas por parte de "CandD", sin valores numéricos finales.
- Repositorio sin tracción: 0 descargas y 0 "likes" en la fecha de consulta, con creación y actualización el mismo día (26 de diciembre de 2026), lo que sugiere un artefacto de prueba o experimental.
- Riesgo de alucinación no evaluable en un modelo de visión, pero sí riesgo de falsos positivos y falsos negativos en la tarea de inspección sin matriz de confusión publicada.
- Posible inconsistencia en la model card: los términos "Baslein", "chnaged", "sze", "decalred" y "einner" apuntan a errores de transcripción, lo que reduce la fiabilidad de la documentación.
- Compatibilidad restringida a Core ML: no se ofrece GGUF ni safetensors estándar, lo que limita su uso fuera del ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/newexpert/panel_qc
