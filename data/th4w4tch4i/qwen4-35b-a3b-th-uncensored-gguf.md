# TH4W4TCH4I/Qwen4-35B-A3B-TH-Uncensored-GGUF

## Resumen

El modelo `TH4W4TCH4I/Qwen4-35B-A3B-TH-Uncensored-GGUF` es una publicación alojada en Hugging Face por el usuario TH4W4TCH4I. Por su nomenclatura, se trata presumiblemente de una variante del modelo Qwen4 con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos (nomenclatura MoE habitual `35B-A3B`), distribuida en formato GGUF y etiquetada como "uncensored", lo que sugiere una modificación o fine-tuning orientado a eliminar restricciones de contenido.

La model card publicada es prácticamente vacía: únicamente contiene la declaración de licencia Apache 2.0. No se proporcionan detalles sobre arquitectura, datos de entrenamiento, contexto, idiomas ni capacidades. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado.

La relevancia de esta ficha es limitada por la ausencia casi total de documentación técnica. Cualquier evaluación rigurosa requeriría inspeccionar directamente los archivos GGUF y las cuantizaciones disponibles, así como verificar la procedencia real de los pesos respecto al modelo base Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer MoE por la nomenclatura `A3B`) |
| Parametros totales | 35B (inferido del nombre `35B`) |
| Parametros activos | 3B (inferido del nombre `A3B`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato GGUF; niveles concretos no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. La nomenclatura `35B-A3B` es consistente con un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduciría el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No obstante, esta inferencia no está confirmada por documentación del autor.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre el proceso de "uncensoring" aplicado. Se desconoce si el modelo deriva de un Qwen4 oficial, de una versión previa o de un fine-tuning comunitario, y no se especifica la metodología de ablación de restricciones.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de este tamaño, aunque no documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Comportamiento "uncensored": el nombre sugiere una reducción de rechazos, pero no hay documentación sobre el alcance ni los métodos empleados.

## Casos de uso

- Evaluación comparativa de cuantizaciones GGUF: el formato permite probar distintos niveles de cuantización en llama.cpp u Ollama para medir el impacto en calidad y velocidad antes de adoptar el modelo en un pipeline.
- Despliegue local en estaciones de trabajo: al ser GGUF con arquitectura MoE de 3B activos, podría ejecutarse en GPUs de consumo con suficiente VRAM, aunque los requisitos exactos no están documentados.
- Experimentación en investigación sobre alineación y censura: útil para estudiar el efecto de variantes "uncensored" frente al modelo base, siempre que se verifique la procedencia de los pesos.
- Generación de texto creativo sin filtros: escenario típico de modelos "uncensored", con las advertencias legales y éticas correspondientes.
- Prototipado de asistentes conversacionales en entornos controlados: el formato GGUF facilita integraciones rápidas con servidores locales compatibles con la API de OpenAI.
- Análisis de robustez y seguridad: como caso de estudio para evaluar riesgos de modelos sin salvaguardas antes de decidir su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa para un MoE de 35B totales y 3B activos, las cuantizaciones de 4 bits suelen requerir del orden de 18-22 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependería del nivel de cuantización elegido.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TH4W4TCH4I/Qwen4-35B-A3B-TH-Uncensored-GGUF | 35B totales / 3B activos (inferido) | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Modelo base Qwen4 (presunto) | No disponible | No disponible | No disponible | No disponible |
| Otras variantes GGUF de la familia Qwen | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes para establecer una comparativa rigurosa con alternativas concretas. La ausencia de benchmarks, contexto e información de entrenamiento impide contrastar rendimiento.

## Limitaciones y advertencias

- Documentación mínima: la model card no aporta información sobre arquitectura, entrenamiento, contexto ni idiomas, lo que dificulta cualquier evaluación técnica.
- Procedencia incierta: no se especifica el modelo base ni el método de modificación "uncensored"; conviene verificar la integridad y el origen de los pesos antes de usarlos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas publicadas.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base subyacente (si lo hubiera) podría imponer condiciones adicionales no reflejadas en esta ficha.
- Advertencia sobre contenido: la etiqueta "uncensored" implica una reducción de salvaguardas; su uso en producción conlleva riesgos legales y de seguridad que deben evaluarse.
- Sin métricas de adopción: 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TH4W4TCH4I/Qwen4-35B-A3B-TH-Uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
