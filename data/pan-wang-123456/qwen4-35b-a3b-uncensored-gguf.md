# Pan-Wang-123456/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF del modelo denominado Qwen4-35B-A3B-UNCENSORED, una variante sin censura (uncensored) de un supuesto modelo Qwen de cuarta generación con arquitectura de mezcla de expertos (MoE) y 35.000 millones de parámetros totales con 3.000 millones activos por token. El repositorio es un espejo (mirror) de servidor del repositorio original `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF`, publicado por el usuario Pan-Wang-123456 con el único propósito de servir de copia de seguridad ante una eventual retirada del original.

El modelo resuelve el caso de uso de inferencia local de un modelo de gran tamaño en formato GGUF, incluyendo un proyector multimodal (mmproj) que sugiere capacidades de visión. La información disponible es muy limitada: la model card original no está incluida en este repositorio, solo se documenta el proceso de copia y los archivos incluidos.

Es relevante ahora porque permite ejecutar un modelo de arquitectura MoE de 35B con un coste computacional por token equivalente a un modelo de 3B, en hardware de consumo mediante cuantización Q4_K_M. No obstante, la ausencia de documentación técnica original, benchmarks y especificaciones detalladas limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la denominacion A3B (3B activos) |
| Parametros totales | 55.518.065.792 (55,5B, dato real de safetensors); la nomenclatura del modelo indica 35B |
| Parametros activos | 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other / see-source-repository (ver repositorio de origen) |
| Formato de pesos | GGUF (Q4_K_M) y mmproj en BF16 |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE), inferida del sufijo A3B del nombre del modelo, que indica 3.000 millones de parámetros activos por token sobre un total nominal de 35.000 millones. El dato real de parámetros en safetensors es de 55.518.065.792, lo que discrepa de la nomenclatura del nombre del modelo; esta discrepancia no está explicada en la información disponible. La inclusión de un archivo `mmproj` en BF16 indica un proyector multimodal para entrada de imágenes, aunque no se detalla el codificador visual asociado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes de alineación. El calificativo "UNCENSORED" sugiere la eliminación o reducción de los mecanismos de rechazo y alineación de seguridad del modelo base, pero no se documenta la metodología empleada para ello. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (el tag del repositorio indica "conversational").
- Razonamiento y generación de código: inferido por la familia de modelos, no confirmado en la documentación disponible.
- Capacidades multimodales (visión): la presencia del archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` indica soporte de entrada de imágenes, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (thinking mode): no disponible.
- Al ser una variante "uncensored", se espera una menor tasa de rechazo ante peticiones que el modelo base rechazaría, aunque no se cuantifica.

## Casos de uso

- Inferencia local en hardware de consumo: gracias a la arquitectura MoE con 3B activos y cuantización Q4_K_M (37,45 GB), puede ejecutarse en equipos con suficiente memoria unificada o VRAM, con un coste por token bajo pese al tamaño total.
- Procesamiento de imágenes con texto: el proyector multimodal permite tareas de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos escaneados, siempre que se confirme el soporte en el runtime elegido.
- Experimentación en investigación sobre alineación: al ser una variante sin censura, sirve para estudiar el comportamiento de modelos con mecanismos de rechazo reducidos en entornos controlados.
- Generación de texto conversacional offline: despliegue en local para asistentes sin conexión, evitando dependencias de API externas.
- Prototipado de aplicaciones que requieren un modelo de gran tamaño con requisitos de memoria moderados por token, aprovechando la activación dispersa de expertos.
- Distribución y respaldo de modelos: el propio repositorio ejemplifica el caso de uso de espejo de seguridad para preservar pesos ante retiradas de licencia o despublicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 38,4 GB para el conjunto completo (37,45 GB del GGUF Q4_K_M más 0,90 GB del proyector), más overhead del runtime.
- GPU recomendadas: no disponible de forma específica; por tamaño, requiere GPU con 48 GB o más (A6000, A100 40/80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no en modelos con 24 GB o menos (RTX 4090, 3090) de forma completa; requeriría offloading a RAM del sistema o memoria unificada (por ejemplo, Apple Silicon con 64 GB o más).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo API. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED (este) | 55,5B (nominal 35B) | 3B | no disponible | other | GGUF |
| Modelo base Qwen4-35B-A3B | no disponible | 3B | no disponible | no disponible | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa fiable con modelos alternativos concretos.

## Limitaciones y advertencias

- Repositorio espejo: no es el repositorio original; la licencia y las condiciones reales dependen de `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF`.
- Licencia "other": es imprescindible revisar el repositorio de origen antes de cualquier uso comercial, ya que las condiciones no están claras en este espejo.
- Discrepancia de parámetros: el nombre indica 35B pero los safetensors reales suman 55,5B; conviene verificar el modelo base real.
- Variante "uncensored": mayor riesgo de generar contenido dañino, sesgado o inapropiado; no apta para producción sin filtros externos.
- Sin model card técnica original: no hay datos de entrenamiento, contexto, idiomas ni benchmarks, lo que impide una evaluación rigurosa.
- Riesgo de alucinación: no cuantificado; inherente a los modelos de lenguaje de gran escala.
- Idiomas soportados no documentados.
- Sin descargas ni likes: modelo sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-10): metadatos anómalos que conviene tratar con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pan-Wang-123456/Qwen4-35B-A3B-UNCENSORED-GGUF
- Repositorio de origen: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Commit de origen: `0f8c3565aecedec3d233f20a5bd5ffb1f7b4fa1a`
