# richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF

## Resumen

El modelo `richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF` es una cuantización en formato GGUF de la variante "heretic" del modelo Gemma 4 de 31B parámetros en su versión instruction-tuned. Lo desarrolla el usuario richardyoung a partir de un modelo base propio (`richardyoung/gemma-4-31B-it-GMPOA-heretic`), que a su vez deriva del Gemma 4 de Google. El prefijo GMPOA hace referencia a una modificación del alignment original (probablemente una variante de Generalized Multi-Preference Optimization Alignment), mientras que el término "heretic" indica que se ha aplicado una técnica de abliteration para reducir los rechazos del modelo ante peticiones que el alignment original bloqueaba.

El resultado es un modelo de 30.697 millones de parámetros (unos 30,7B) orientado a generación de texto conversacional sin las restricciones típicas de seguridad de los modelos alineados de fábrica. La versión publicada aquí está cuantizada en GGUF con imatrix, lo que la hace ejecutable en llama.cpp y Ollama, y está pensada explícitamente para investigación. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Es relevante ahora porque combina tres tendencias del ecosistema open source: la proliferación de derivados "uncensored" o abliterated sobre modelos frontier abiertos, el uso de cuantización con imatrix para conservar calidad en formatos ejecutables en local, y la demanda de modelos de ~30B que caben en GPUs de consumo alto o en servidores modestos con cuantizaciones agresivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4; detalles exactos de capas y atención no disponibles) |
| Parámetros totales | 30.697.345.596 (~30,7B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con imatrix (variantes concretas Q4, Q5, Q8, etc. no detalladas en la información) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 de Google en su variante de 31B instruction-tuned, un transformer decoder-only. Sobre esa base, el autor ha aplicado un proceso de alignment modificado (GMPOA) y posteriormente una técnica de abliteration etiquetada como "heretic", cuyo objetivo es eliminar o atenuar la dirección de rechazo aprendida durante el alignment. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales más allá del alignment original del modelo base.

La innovación técnica destacable de esta publicación concreta es el uso de cuantización GGUF con imatrix (importance matrix), que calibra los pesos cuantizados a partir de estadísticas de activaciones para reducir la pérdida de calidad respecto a una cuantización naïve. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones arquitectónicas específicas de esta variante.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones (instruction-tuned).
- Generación de código y resolución de problemas técnicos, heredadas del modelo base Gemma 4.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el alignment original bloquearía, gracias a la abliteration.
- Ejecución local vía llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente multi-step: no confirmadas.
- Capacidades multimodales (visión, audio): no disponibles en esta variante.
- Idiomas distintos del inglés: no soportados según la metadata.

## Casos de uso

- Investigación sobre alignment y abliteration: permite estudiar empíricamente cómo cambia el comportamiento de un modelo al eliminar la dirección de rechazo, comparando respuestas con el Gemma 4 original.
- Evaluación de robustez de salvaguardas: útil para equipos de seguridad que quieran medir qué tipos de peticiones dejan de rechazarse tras la abliteration y diseñar filtros externos.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4 o Q5 cabe en GPUs de consumo alto (24 GB) y permite experimentar con un modelo de ~30B sin depender de la nube.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido donde el alignment original introduce rechazos o evasivas.
- Prototipado de asistentes conversacionales en inglés con llama.cpp u Ollama, aprovechando la ventana de contexto del modelo base para conversaciones multi-turno.
- Benchmarking de pipelines de cuantización con imatrix: comparar la calidad de distintos niveles GGUF frente al modelo en safetensors para validar metodologías de cuantización.
- Fine-tuning posterior sobre el modelo base no cuantizado (richardyoung/gemma-4-31B-it-GMPOA-heretic) para tareas específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB en Q4_K_M, 22-25 GB en Q5_K_M, 33-35 GB en Q8_0, y ~62 GB en FP16 (30,7B × 2 bytes).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y cuantizaciones altas; RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) para Q4.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 Super (16 GB) solo con cuantizaciones muy agresivas (Q3 o inferiores), con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (tag `endpoints_compatible`), y cualquier runtime que soporte GGUF (koboldcpp, LM Studio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF | ~30,7B | No disponible | Apache 2.0 (gated) | GGUF | Variante abliterated, solo inglés |
| Gemma 4 31B IT (Google) | ~30,7B | No disponible | Gemma Terms (no Apache) | Safetensors | Modelo original alineado, multilingüe |
| Modelos abliterated de la comunidad sobre Llama 3.x 70B | ~70B | 8K-128K según variante | Llama 3 Community License | GGUF, safetensors | Mayor tamaño, requiere más VRAM |
| Mistral Small 3.x (24B) | ~24B | 32K-128K según versión | Apache 2.0 | Safetensors, GGUF | Alternativa alineada, multilingüe |

La comparación directa con el Gemma 4 original es la más relevante: misma arquitectura y tamaño, pero distinto alignment y distinta licencia declarada. Frente a los abliterated de Llama 3.x, este modelo es más pequeño y por tanto más fácil de ejecutar en local, aunque pierde capacidades multilingües.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: puede generar contenido dañino, ofensivo o ilegal que el Gemma 4 original rechazaría. No apto para producción sin filtros externos de seguridad.
- Solo inglés: la metadata declara únicamente el idioma `en`; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo elevado de alucinación: la abliteration puede degradar la calibración del modelo y aumentar la confianza en respuestas incorrectas; conviene validar salidas en aplicaciones críticas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma 4 de Google tiene sus propios términos de uso; conviene verificar la compatibilidad antes de uso comercial.
- Longitud de contexto no documentada en la ficha: no asumir la ventana de Gemma 4 sin verificarla empíricamente.
- Sin datos de benchmarks: no hay evidencia publicada de la degradación introducida por la abliteration ni por la cuantización.
- Repositorio de 89,9 GB: requiere espacio en disco considerable y ancho de banda para descargar todas las cuantizaciones.
- Sin likes ni tracción comunitaria (0 likes, 587 descargas): menor probabilidad de que los fallos estén documentados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-GMPOA-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/gemma-4-31B-it-GMPOA-heretic
- Gemma 4 de Google: no disponible en la información proporcionada
- Paper o blog del autor sobre GMPOA o la técnica heretic: no disponible
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
