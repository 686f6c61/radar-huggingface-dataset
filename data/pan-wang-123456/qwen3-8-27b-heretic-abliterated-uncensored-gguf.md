# Pan-Wang-123456/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Este repositorio es un espejo de servicio del modelo Qwen3.8-27B-Heretic-Abliterated-Uncensored en formato GGUF, publicado por el usuario Pan-Wang-123456. No se trata de un modelo original: según la model card, es una copia de seguridad del repositorio de 0bserverx, creada para preservar la disponibilidad de los pesos en caso de que el repositorio original sea retirado o cambie de licencia. El autor del espejo no aporta información técnica propia sobre el modelo.

El nombre sugiere una variante del modelo Qwen3 de 27B de parámetros sometida a un proceso de "abliteración" (eliminación de direcciones de rechazo en el espacio de activaciones) y etiquetada como "uncensored" y "heretic". Sin embargo, la model card no documenta el proceso de entrenamiento, los datos utilizados ni las modificaciones aplicadas respecto al modelo base, por lo que estos detalles no están disponibles.

El repositorio contiene únicamente una cuantización GGUF en formato Q4_K_M de 16,55 GB. El recuento real de parámetros reportado en safetensors es de 26.895.998.464 (aproximadamente 26,9 mil millones), lo que resulta coherente con un modelo denso de la familia Qwen3 de 27B. La licencia declarada es Apache 2.0, aunque el espejo remite a la licencia del repositorio de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso de la familia Qwen3) |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (RVN-Q4_K_M.gguf, 16,55 GB) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna más allá de lo que sugiere el nombre del modelo. El recuento de parámetros (~26,9 B) y la nomenclatura apuntan a un transformer denso derivado de la familia Qwen3, pero la model card no confirma la arquitectura, la longitud de contexto nativa, el tokenizador ni la composición del dataset de entrenamiento.

Tampoco se documenta el proceso de modificación que da lugar al sufijo "Heretic-Abliterated-Uncensored". Por convención en la comunidad, "abliterated" hace referencia a la eliminación de la dirección de rechazo mediante edición de pesos o activaciones, pero no se especifica la técnica exacta, el número de capas afectadas ni si hubo ajuste fino posterior. No se dispone de datos sobre RLHF, DPO ni fases de alineamiento.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere uso mediante APIs de inferencia estándar.
- Capacidad de razonamiento y código: no confirmada en la información disponible, aunque plausible por herencia de la familia Qwen3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible.
- Comportamiento sin rechazos: implícito en la etiqueta "uncensored", sin documentación técnica que lo respalde.

## Casos de uso

- Experimentación en investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteración sobre las respuestas de rechazo en un modelo de ~27B, comparándolo con el base original.
- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo Q4_K_M de 16,55 GB cabe en GPUs con 24 GB de VRAM, lo que facilita pruebas offline sin infraestructura de servidor.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa donde el autor busca un modelo con menor tasa de rechazos, asumiendo la responsabilidad del contenido generado.
- Evaluación comparativa de cuantizaciones: al ser un GGUF Q4_K_M, sirve para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación.
- Prototipado de asistentes conversacionales en local: integración con llama.cpp u Ollama para iterar sobre prompts y flujos multi-turno antes de pasar a producción.
- Archivado y preservación: el propio propósito declarado del repositorio es mantener una copia descargable si el original desaparece, útil para reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17-19 GB con la cuantización Q4_K_M publicada (16,55 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); para contexto largo o mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM o más (RTX 4090, RTX 3090, RTX 4080 Super de 16 GB queda justa y probablemente requiera offloading parcial).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI solo si se dispone de los pesos en safetensors (no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de contexto efectiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-Abliterated-Uncensored (este) | ~26,9 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo sin documentación técnica |
| Qwen3-32B (base oficial) | ~32 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de referencia, con model card completa |
| Qwen3-14B (base oficial) | ~14 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa de menor tamaño para GPUs de 16 GB |
| Llama 3.3 70B (referencia cualitativa) | ~70 B | no disponible en esta ficha | Llama Community License | safetensors, GGUF | Mayor calidad pero requiere cuantización agresiva o multi-GPU |

La comparación cuantitativa de rendimiento no es posible porque no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican arquitectura, contexto, idiomas ni proceso de entrenamiento, lo que impide evaluar su idoneidad en producción.
- Procedencia indirecta: es un espejo de un repositorio de terceros, sin garantía de integridad más allá del commit citado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evals publicadas.
- Modelo "uncensored": la eliminación de rechazos puede incrementar la probabilidad de contenido dañino, sesgado o inexacto; requiere filtros y supervisión humana en cualquier despliegue público.
- Sesgos conocidos: no documentados, pero heredados presumiblemente del modelo base Qwen3, cuyos sesgos tampoco se detallan aquí.
- Licencia Apache 2.0 declarada, pero el espejo remite a la licencia del repositorio de origen; conviene verificar la cadena de licencias antes de uso comercial.
- Solo se publica una cuantización Q4_K_M: no hay opciones de mayor precisión (Q5, Q6, Q8, FP16) en este repositorio.
- Sin métricas de rendimiento, latencia ni throughput: no apto para decisiones de arquitectura sin evaluación previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/Pan-Wang-123456/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio de origen: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Commit de origen: `ab8d7bd81d03117501e4da60cccdff4c80f0eea0`
- Descarga directa: `hf download Pan-Wang-123456/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF --local-dir "Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF"`
