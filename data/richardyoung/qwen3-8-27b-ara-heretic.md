# richardyoung/Qwen3.8-27B-ARA-heretic

## Resumen

Qwen3.8-27B-ARA-heretic es un ajuste fino del modelo multimodal Qwen/Qwen3.8-27B publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored": el ajuste tiene como objetivo eliminar los mecanismos de rechazo y censura del modelo base, de modo que responda a peticiones que el original declinaría. La arquitectura subyacente es la del Qwen3.5 (etiqueta `qwen3_5` en el repo), un transformer multimodal de tipo image-text-to-text con 27.356.728.560 parámetros reales según los pesos en safetensors.

El modelo se distribuye en formato transformers con pesos safetensors, ocupa 54,8 GB en el repositorio y está pensado para conversación e inferencia multimodal (texto e imagen). La licencia declarada es Apache 2.0, aunque la model card referencia también OpenRAIL++ y el acceso está restringido: es necesario aceptar condiciones en Hugging Face para descargarlo. El número de descargas es bajo (153) y no tiene likes, lo que sugiere un modelo de nicho, reciente y con poca validación comunitaria.

Por su naturaleza "heretic/abliterated", el interés principal es la investigación sobre alineamiento, robustez y comportamiento de modelos sin capas de rechazo, más que el despliegue comercial directo. No hay información publicada sobre idiomas soportados ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, etiqueta `qwen3_5`), image-text-to-text |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la model card referencia tambien OpenRAIL++) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text, con 27.356 millones de parámetros. El ajuste realizado por richardyoung se enmarca en la técnica conocida como "abliteration" o "decensoring": una modificación de pesos orientada a suprimir la dirección de rechazo aprendida durante el alineamiento del modelo base, de forma que el modelo deje de negarse a responder a ciertos tipos de peticiones.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otra fase de alineamiento posterior, ni sobre innovaciones técnicas específicas del ajuste (decodificación especulativa, atención lineal, etc.). La model card se etiqueta como "reproducible", lo que sugiere que el autor documenta el procedimiento, pero los detalles no están en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Razonamiento y matemáticas: capacidades del modelo base, sin datos cuantificados en la información disponible.
- Generación de código: presumiblemente heredada del base, sin benchmarks publicados.
- Respuesta sin rechazo a peticiones que el modelo original declinaría (efecto del ajuste "heretic").
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" o etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: comparar el comportamiento del modelo base frente a la variante abliterated para estudiar qué mecanismos de rechazo se eliminan y con qué coste en calidad.
- Evaluación de robustez de filtros: probar sistemas de moderación y clasificadores de contenido frente a un modelo sin capas de rechazo para medir su eficacia.
- Análisis de sesgos y toxicidad en modelos abliterated: generar respuestas en dominios sensibles y auditar la degradación respecto al original.
- Prototipado de asistentes multimodales en entornos controlados de investigación, aprovechando la entrada de imagen y texto del modelo base.
- Generación de datos sintéticos para entrenamiento o evaluación, donde se necesita un modelo que no filtre respuestas por defecto.
- Estudio de la relación entre capacidad y alineamiento: medir si la eliminación de rechazos afecta al rendimiento en tareas neutras (razonamiento, código, matemáticas) respecto a Qwen3.8-27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPU con tensor parallelism.
- En consumer GPU: no cabe en precisión completa en una RTX 4090 (24 GB); requeriría cuantización (4-bit/8-bit) o reparto entre varias GPU, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ARA-heretic | 27,36 B | no disponible | Apache 2.0 | Restringido (gated) | Ajuste abliterated multimodal |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | no disponible en la informacion | no disponible | Modelo original alineado |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No identificadas en la informacion |

## Limitaciones y advertencias

- Modelo "decensored/abliterated": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ofensivo o inseguro; no es apto para producción orientada al público sin moderación externa.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la falta de benchmarks publicados.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; la licencia Apache 2.0 convive con referencias a OpenRAIL++, lo que conviene revisar antes de uso comercial.
- Sin validación comunitaria significativa (153 descargas, 0 likes): no hay evidencia independiente de calidad o estabilidad.
- El ajuste puede degradar capacidades del modelo base (razonamiento, código, visión); no hay datos que lo confirmen o descarten.
- Uso responsable: adecuado para investigación y auditoría de seguridad, no para despliegues comerciales sin revisión legal y de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado en los tags (arXiv:2611.17846): https://arxiv.org/abs/2611.17846
