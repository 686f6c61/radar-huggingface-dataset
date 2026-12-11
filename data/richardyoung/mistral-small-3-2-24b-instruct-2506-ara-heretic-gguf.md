# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF

## Resumen

Este repositorio es una cuantización en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic, una variante "abliterated" (sin censura) del Mistral Small 3.2 24B Instruct de Mistral AI, publicada por el usuario richardyoung. El modelo parte de la arquitectura Mistral Small 3.2, un transformer denso de 23.572.403.200 parámetros (aproximadamente 23,6 mil millones) orientado a generación de texto conversacional y tareas de instrucción. La modificación "heretic" elimina los mecanismos de rechazo del modelo original mediante técnicas de abliteración, de modo que el modelo responde a peticiones que el modelo base rechazaría.

El interés de esta ficha radica en que combina tres elementos: el rendimiento del Mistral Small 3.2 Instruct, la cuantización GGUF para despliegue en llama.cpp y Ollama, y la modificación heretic que elimina las restricciones de contenido. El repositorio tiene 83 descargas, 0 likes y un tamaño de 75,5 GB, lo que refleja que se trata de una publicación de nicho orientada a investigación sobre alineación y evaluación de modelos sin censura, no a un uso comercial generalizado.

Es relevante advertir desde el inicio que el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face, y que la licencia declarada es Apache 2.0, aunque la modificación heretic puede introducir consideraciones adicionales sobre el uso responsable que no están cubiertas por la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral Small 3.2), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 23.572.403.200 (23,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion, no se detallan los niveles exactos en la informacion proporcionada); se menciona imatrix |
| Idiomas soportados | Ingles (segun la etiqueta de idioma del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.2 24B Instruct, un transformer denso de aproximadamente 23,6 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni longitud de contexto nativa. El modelo original de Mistral AI se entrenó con datos de instrucción y técnicas de alineación (presumiblemente RLHF o DPO, aunque no se confirma en la información disponible) para comportarse como un asistente conversacional.

La modificación "heretic" consiste en una técnica de abliteración que identifica y suprime las direcciones de activación asociadas con el rechazo de peticiones, de modo que el modelo deja de negarse a responder a determinados tipos de contenido. Esta modificación se aplicó sobre el modelo base richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic, y el repositorio actual es la cuantización GGUF de ese modelo modificado. Se menciona el uso de imatrix (importance matrix) en la cuantización, una técnica que mejora la calidad de los pesos cuantizados preservando las activaciones más relevantes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de abliteración.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Respuesta a instrucciones sin los mecanismos de rechazo del modelo original (comportamiento "uncensored" o "abliterated").
- Razonamiento y tareas de conocimiento general heredadas del Mistral Small 3.2 Instruct.
- Generación de código y matemáticas, presumiblemente heredadas del modelo base (no confirmado en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta del repositorio.
- Capacidad especial: modo "heretic" que elimina las restricciones de contenido del modelo alineado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué contenidos genera un modelo sin los mecanismos de rechazo, comparándolo con el modelo base alineado para analizar diferencias de comportamiento y riesgos.
- Evaluación de técnicas de abliteración: investigadores pueden medir el impacto de la modificación heretic en benchmarks de utilidad, coherencia y seguridad, usando la cuantización GGUF para ejecución en hardware limitado.
- Despliegue local en llama.cpp u Ollama: al estar en formato GGUF, se puede ejecutar en estaciones de trabajo con GPU consumer o incluso CPU, lo que facilita experimentos reproducibles sin infraestructura de datacenter.
- Generación de contenido creativo sin restricciones: escritores e investigadores pueden explorar narrativas que el modelo base rechazaría, con la advertencia de que el contenido generado requiere revisión humana.
- Pruebas de robustez y red teaming: el modelo sirve como sujeto de prueba para evaluar filtros de seguridad de aplicaciones downstream, ya que produce respuestas que un modelo alineado bloquearía.
- Análisis de sesgos y toxicidad: al eliminar los rechazos, el modelo expone de forma más directa los sesgos latentes del entrenamiento, lo que facilita su medición en estudios académicos.
- Fine-tuning posterior sobre dominio específico: la cuantización GGUF no es ideal para entrenamiento, pero el modelo base heretic en safetensors (referenciado como modelo base) puede servir para ajuste fino en tareas donde se requiera ausencia de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23,6 mil millones de parámetros, en cuantización Q4_K_M se estiman aproximadamente 14-16 GB de VRAM; en Q5_K_M, unos 17-19 GB; en Q8_0, unos 25-27 GB; en FP16, unos 47 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos confirmados en la información proporcionada.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB o H100; para FP16, A100 80 GB o H100 80 GB.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo cuantizaciones muy agresivas como Q3 o Q2) y GPUs con 24 GB o más para Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama (etiquetado en el repositorio), y servidores compatibles con endpoints (endpoints_compatible según las etiquetas). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se confirman como opciones directas.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF (este) | 23,6 B | No disponible | Apache 2.0 | GGUF | Variante abliterated, acceso gated, solo inglés |
| Mistral Small 3.2 24B Instruct (original de Mistral AI) | 24 B aprox. | No disponible en esta ficha | Apache 2.0 (presumible) | Safetensors, GGUF oficiales | Modelo alineado con rechazos, multilingüe |
| Modelos heretic/abliterated de la comunidad (p. ej. variantes de Llama 3.x) | 8 B-70 B | Variable | Variable | GGUF, safetensors | Depende del autor; calidad variable |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está modificado para eliminar los rechazos, lo que implica que puede generar contenido dañino, ofensivo o ilegal; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en temas sensibles donde el modelo base rechazaría y esta variante responde sin verificación.
- Idiomas soportados limitados al inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 declarada, pero la modificación heretic puede no estar cubierta por la licencia del modelo base en todas las jurisdicciones; se recomienda revisar los términos del modelo base de Mistral AI antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribución automatizada.
- Contexto nativo no confirmado en la información disponible; no se debe asumir una ventana larga sin verificación.
- La cuantización GGUF introduce pérdida de calidad respecto al modelo en safetensors; las cuantizaciones agresivas (Q2, Q3) pueden degradar notablemente la coherencia.
- El repositorio tiene muy pocas descargas (83) y ningún like, lo que sugiere poca validación por parte de la comunidad; no hay garantías de mantenimiento o soporte.
- No se han publicado benchmarks que confirmen el rendimiento de esta variante concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Modelo original de Mistral AI: no disponible en la información proporcionada
- Paper o blog de la técnica heretic: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
