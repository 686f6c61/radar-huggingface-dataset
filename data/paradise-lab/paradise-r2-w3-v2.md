# paradise-lab/paradise-r2-w3-v2

## Resumen

Paradise-r2-w3-v2 es un modelo de lenguaje publicado por paradise-lab en Hugging Face bajo licencia Apache 2.0. Los metadatos del repositorio lo etiquetan con la familia `gemma4`, lo que sugiere que se trata de un ajuste fino (fine-tuning) o una variante derivada de un modelo de la familia Gemma de Google, si bien no se dispone de documentación oficial que confirme el modelo base exacto ni el proceso de entrenamiento empleado. El repositorio tiene un tamaño de 62,6 GB y contiene pesos en formato safetensors con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande.

El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. En el momento de redactar esta ficha, el repositorio no registra descargas ni likes, y no se ha publicado información sobre arquitectura, contexto, datos de entrenamiento, benchmarks ni idiomas soportados. La búsqueda web realizada no ha devuelto resultados relacionados con este modelo, únicamente referencias a la serie de televisión homónima, por lo que la mayor parte de los datos técnicos deben considerarse no disponibles.

Por tanto, esta ficha recoge los datos verificables de los metadatos del repositorio y marca explícitamente como no disponible todo aquello que no puede confirmarse, evitando cualquier especulación sobre capacidades o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia: gemma4) |
| Parametros totales | 31.273.088.876 (~31,3 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de la etiqueta `gemma4` asociada al repositorio, que apunta a un posible linaje con la familia Gemma de Google. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal.

El recuento de parámetros (31,3 mil millones) y el tamaño del repositorio (62,6 GB) son coherentes con pesos en precisión de 16 bits (bf16/fp16) sin cuantizar, pero no es posible confirmar detalles del proceso de ajuste ni si se trata de un modelo base, instruct o una variante experimental. Cualquier afirmación adicional sobre el entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de esta familia y tamaño, aunque no documentada oficialmente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no se dispone de documentación sobre capacidades, contexto ni rendimiento, los siguientes casos son escenarios genéricos para un modelo de ~31 mil millones de parámetros y deben validarse empíricamente antes de llevarlos a producción:

- Generación de texto asistida en aplicaciones internas: el modelo puede emplearse para redactar borradores, resúmenes o respuestas a partir de prompts, siempre que se valide su calidad en el dominio concreto mediante pruebas propias.
- Fine-tuning adicional sobre datos propios: al publicarse bajo Apache 2.0 y en safetensors, es posible ajustarlo con frameworks estándar (por ejemplo, Hugging Face Transformers con PEFT/LoRA) para tareas específicas de una organización.
- Experimentación e investigación: sirve como punto de partida para estudiar el comportamiento de modelos de ~31B derivados de la familia Gemma, comparando resultados con el modelo base original.
- Despliegue en infraestructura propia: con 31,3B parámetros en bf16 requiere del orden de 62 GB de VRAM, por lo que encaja en servidores con GPUs de 80 GB (A100/H100) o en configuraciones multi-GPU; puede servirse con vLLM o TGI una vez verificada la compatibilidad de la arquitectura.
- Evaluación comparativa interna: útil como candidato en pruebas A/B frente a otros modelos de tamaño similar, midiendo latencia, calidad y coste en el caso de uso propio.
- Prototipado de asistentes conversacionales: puede integrarse en un pipeline de chat multi-turno, aunque la ausencia de datos sobre ventana de contexto obliga a medir experimentalmente el límite práctico antes de diseñar la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62 GB solo para los pesos, más overhead de activaciones y caché KV (dependiente del contexto, no disponible).
- VRAM estimada en cuantización de 8 bits: del orden de 31-35 GB, sujeta a que existan herramientas compatibles con la arquitectura.
- VRAM estimada en cuantización de 4 bits: del orden de 16-20 GB, igualmente sujeta a compatibilidad.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB) para precisión completa.
- GPU de consumo: no cabe en una única GPU de consumo en bf16; en 4 bits podría intentarse en una RTX 4090 o similar, pendiente de verificación.
- Opciones de despliegue: vLLM, TGI o Transformers para pesos safetensors; llama.cpp/Ollama solo si se generan conversiones GGUF compatibles (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre este modelo (arquitectura, contexto, benchmarks) para establecer una comparativa fiable con alternativas. Como referencia de categoría, los modelos de ~30B parámetros de código abierto suelen compararse entre sí por tamaño y licencia, pero sin datos de rendimiento publicados de paradise-r2-w3-v2 la comparación sería especulativa.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| paradise-r2-w3-v2 | ~31,3B | No disponible | Apache 2.0 | No disponibles |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con detalles de entrenamiento, datos, sesgos o evaluación, lo que dificulta la evaluación de riesgos.
- Riesgo de alucinación: no cuantificado; debe medirse empíricamente antes de usar el modelo en tareas críticas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no declarados; no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- Longitud de contexto: desconocida, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede añadir fricción en flujos automatizados de descarga.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un posible derivado de Gemma conviene revisar las condiciones del modelo base original antes de su explotación comercial.
- Madurez: repositorio sin descargas ni likes y creado recientemente; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Compatibilidad de despliegue: al no confirmarse la arquitectura exacta, herramientas como vLLM o llama.cpp pueden no soportarla sin adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/paradise-lab/paradise-r2-w3-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
