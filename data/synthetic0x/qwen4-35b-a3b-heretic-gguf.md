# synthetic0x/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia Qwen4, publicada por el usuario synthetic0x en Hugging Face. El nombre indica una arquitectura Mixture of Experts (MoE) con aproximadamente 35 mil millones de parámetros totales y 3 mil millones de parámetros activos por token, aunque el dato real de parámetros reportado en los safetensors asociados asciende a 55.518.065.792, lo que sugiere que el modelo base es de mayor tamaño del que sugiere la nomenclatura o que la cifra incluye componentes adicionales. El sufijo "Heretic" indica un ajuste fino orientado a eliminar o reducir los mecanismos de rechazo y censura del modelo original.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace apto para inferencia en CPU y GPU mediante llama.cpp y derivados como Ollama o LM Studio. El repositorio ocupa 40,6 GB y fue creado el 4 de diciembre de 2026, con una actualización ese mismo día. Cuenta con 0 descargas y 3 likes en el momento de la consulta, lo que indica una publicación muy reciente y sin validación comunitaria significativa.

La relevancia de esta ficha es limitada por la escasez de información verificable: no se ha publicado pipeline, licencia, idiomas soportados ni resultados de benchmarks. Se trata, por tanto, de un artefacto de cuantización de un modelo derivado, no de un modelo oficial, y debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun nomenclatura; detalles no disponibles |
| Parametros totales | 55.518.065.792 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B segun nomenclatura (A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion por imatrix (tag "imatrix"); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 40,6 GB) |

## Arquitectura y entrenamiento

La nomenclatura del repositorio apunta a una arquitectura Mixture of Experts con 35 mil millones de parámetros totales y 3 mil millones activos, pero el recuento real de parámetros en safetensors (55.518.065.792) no concuerda con esa cifra, por lo que la arquitectura exacta no puede confirmarse con la información disponible. El tag "imatrix" indica que la cuantización se realizó utilizando matrices de importancia (importance matrix) para preservar las capas más sensibles, una técnica habitual en cuantizaciones GGUF de calidad.

El sufijo "Heretic" corresponde a una práctica de ajuste fino (fine-tuning) orientada a reducir los comportamientos de rechazo del modelo base, habitualmente mediante técnicas de abliteration o entrenamiento con datasets que evitan las respuestas de negativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del repositorio.
- Razonamiento multi-paso y matemáticas: capacidad esperada por herencia del modelo base, no verificada.
- Generación de código: capacidad esperada por herencia del modelo base, no verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ajuste orientado a reducir rechazos ("Heretic"): comportamiento esperado por la nomenclatura, no verificado.

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con CPU y GPU consumer, útil para prototipado sin infraestructura cloud.
- Despliegue en entornos con recursos limitados: si se confirma la arquitectura MoE con 3B activos, el coste computacional por token sería bajo y permitiría servir conversaciones en hardware modesto.
- Experimentación con modelos sin censura: para investigadores que estudian el comportamiento de modelos ajustados para reducir rechazos, este artefacto permite comparar respuestas frente al modelo base.
- Chat conversacional de propósito general: el tag "conversational" sugiere uso en asistentes de texto, aunque la calidad no está validada.
- Evaluación de cuantizaciones imatrix: útil para medir la pérdida de calidad frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines de inferencia compatibles con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante APIs compatibles con el formato de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 40,6 GB; la cuantización completa requiere al menos esa cantidad de memoria o de RAM si se ejecuta en CPU.
- GPU recomendadas: A100 80 GB o H100 para la cuantización completa en GPU; en consumer, una RTX 4090 (24 GB) no albergaría el modelo completo y requeriría offloading a RAM.
- Cabe en GPU consumer: solo con cuantizaciones más agresivas (no documentadas) o mediante offloading parcial con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información verificable sobre el modelo base exacto ni sobre alternativas comparables en la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Sin descargas ni validación comunitaria: el repositorio es muy reciente y no ha sido contrastado por terceros.
- Discrepancia entre el nombre (35B) y los parámetros reales (55,5B): la arquitectura y el tamaño efectivo deben verificarse antes de dimensionar hardware.
- Modelo "Heretic": el ajuste para reducir rechazos puede aumentar la probabilidad de respuestas inapropiadas o inseguras y dificulta su uso en entornos con requisitos de moderación.
- Riesgo de alucinación: no evaluado; al ser un derivado sin benchmarks, no hay evidencia de fiabilidad.
- Idiomas y contexto desconocidos: no puede garantizarse soporte multilingüe ni ventanas largas.
- Formato GGUF exclusivo: requiere herramientas específicas y no es directamente compatible con stacks de inferencia que esperan safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
