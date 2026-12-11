# richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic, a su vez derivado del Olmo 3.1 de 32B parámetros de Ai2 (Allen Institute for AI) en su variante Instruct. El autor, richardyoung, aplica sobre el modelo base una modificación de tipo "heretic" (abliterated), una técnica de edición de pesos que busca eliminar los mecanismos de rechazo aprendidos durante el alineamiento sin recurrir a un reentrenamiento completo. El resultado es un modelo de 32.233.522.176 parámetros orientado a generación de texto conversacional y a usos de investigación sobre alineamiento y comportamiento de modelos.

La relevancia de esta ficha es doble: por un lado, permite ejecutar localmente un modelo de 32B de la familia Olmo con llama.cpp u Ollama gracias al formato GGUF; por otro lado, documenta una práctica controvertida (la "abliteración") que interesa a investigadores en seguridad y evaluación de modelos. El repositorio tiene acceso restringido en Hugging Face y requiere aceptar condiciones, lo que limita su disponibilidad pública.

El modelo declara únicamente el idioma inglés y una licencia Apache 2.0 heredada del modelo base, aunque la modificación de pesos introduce consideraciones adicionales que se detallan en la sección de limitaciones. No se han publicado en la información disponible especificaciones de contexto, cuantizaciones concretas incluidas en el repo ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Olmo 3.1 de Ai2; detalles de capas no disponibles) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; niveles concretos incluidos en el repo no disponibles (etiqueta imatrix sugiere cuantización con importance matrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un derivado del Olmo 3.1 de 32B parámetros de Ai2. La arquitectura subyacente es un transformer decoder-only, si bien la información proporcionada no detalla número de capas, dimensiones ocultas, mecanismo de atención ni composición del dataset de entrenamiento original. El proceso de cuantización a GGUF se realizó presumiblemente con llama.cpp y, según la etiqueta imatrix, con una matriz de importancia para preservar las capas más sensibles a la cuantización.

La innovación técnica distintiva no está en el entrenamiento sino en la edición posterior: la variante "heretic" aplica una técnica de abliteración que identifica la dirección en el espacio de activaciones asociada a los rechazos y la proyecta fuera de los pesos, reduciendo la tendencia del modelo a negarse a responder. Esta modificación se realizó sobre el modelo richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic, que a su vez parte del Olmo 3.1 Instruct. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones heredados del Olmo 3.1 Instruct.
- Generación de código y matemáticas (capacidades del modelo base; sin datos de benchmarks en esta ficha).
- Comportamiento con rechazos reducidos: la abliteración busca disminuir las negativas del modelo ante peticiones que el modelo alineado rechazaría.
- Ejecución local mediante llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar empíricamente cómo la abliteración altera las respuestas ante prompts sensibles, comparando con el Olmo 3.1 Instruct original en entornos controlados de evaluación.
- Evaluación de robustez de filtros: sirve para probar clasificadores de contenido y sistemas de moderación frente a un modelo con rechazos reducidos, midiendo tasas de falsos negativos.
- Despliegue local en estación de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de gama alta de consumo, útil para prototipado sin depender de APIs.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción o guiones donde el autor necesita un modelo que no bloquee tramas oscuras o controvertidas, asumiendo la responsabilidad editorial.
- Experimentos de cuantización: el repo sirve como referencia para estudiar el impacto de la cuantización GGUF con imatrix en un modelo de 32B, comparando calidad frente al safetensors original.
- Fine-tuning y destilación: como modelo base para experimentos de ajuste fino en tareas concretas donde se prefiera partir de un modelo sin rechazos aprendidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 32B en GGUF, orientativamente 20-22 GB en Q4_K_M, 26-28 GB en Q5_K_M y 34-38 GB en Q8_0 (estimaciones generales para modelos de este tamaño; los niveles exactos del repo no están disponibles).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4; en GPUs de 16 GB requeriría cuantizaciones más agresivas o offloading a CPU.
- Despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF | 32,2B | no disponible | apache-2.0 | GGUF | gated |
| Olmo 3.1 32B Instruct (Ai2) | ~32B | no disponible | apache-2.0 | safetensors | público |
| Modelos abliterated de la familia Llama/Qwen de 32B | ~32B | variable | según base | GGUF/safetensors | variable |

La comparativa con alternativas de la misma categoría (modelos abliterated de 32B) queda limitada por la falta de datos de benchmarks y de contexto en la información disponible.

## Limitaciones y advertencias

- La abliteración puede degradar capacidades generales y coherencia, además de aumentar la probabilidad de respuestas dañinas o inexactas.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, especialmente en temas sensibles.
- Solo declara inglés; el rendimiento en castellano no está garantizado.
- El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso en pipelines automatizados.
- Aunque la licencia declarada es Apache 2.0, la modificación de pesos y el uso de un modelo abliterated conllevan responsabilidad legal y ética sobre el contenido generado; conviene revisar las condiciones de acceso del repo.
- No apto para producción orientada a usuarios finales sin moderación externa.
- No se dispone de información sobre contexto máximo, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-MPOA-heretic
- Olmo 3.1 de Ai2: no disponible en la información proporcionada
- Paper o blog de la técnica "heretic": no disponible en la información proporcionada
- Repositorio llama.cpp: no disponible en la información proporcionada
