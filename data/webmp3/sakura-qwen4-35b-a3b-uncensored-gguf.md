# webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Sakura-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario webmp3 bajo licencia Apache 2.0. Se trata de un derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), según se deduce del sufijo "A3B" del nombre (aproximadamente 3.000 millones de parámetros activos) y del recuento real de parámetros en safetensors del modelo base, que asciende a 56.376.690.560 parámetros totales. El modelo está etiquetado como "uncensored", lo que indica que ha sido ajustado para reducir los filtros de rechazo típicos de los modelos alineados comercialmente.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio tiene cero descargas y cero "likes" en el momento de la consulta, fue creado el 4 de diciembre de 2026 y la model card del autor está incompleta ("Upload in progress; the full card follows when all files are up"). No se dispone de información sobre el proceso de entrenamiento, los datos utilizados, los idiomas soportados ni resultados de benchmarks. El tamaño del repositorio es de 37,0 GB, coherente con múltiples archivos GGUF de distintas cuantizaciones de un modelo de ~56.000 millones de parámetros.

El modelo resuelve el problema de desplegar un modelo de gran tamaño con activación dispersa en hardware de consumo mediante cuantización GGUF, pero su naturaleza "uncensored" y la ausencia de documentación técnica lo hacen inadecuado para producción sin una evaluación previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según el sufijo "A3B" del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (inferido del sufijo "A3B"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles; repositorio de 37,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

La información disponible no permite detallar la arquitectura interna del modelo. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, aunque el recuento real en safetensors del modelo base (56.376.690.560) supera esa cifra, lo que podría deberse a componentes adicionales como embeddings, cabezas de salida o expertos compartidos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación.

El calificativo "Uncensored" indica que el modelo base ha sido sometido a algún proceso de desalineación o ajuste fino para eliminar rechazos, pero no se documenta la metodología. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos. La cuantización GGUF la realiza el autor del repositorio (webmp3) a partir del modelo base, sin que se especifiquen los parámetros exactos de cuantización empleados.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de endpoints estándar.
- Modo "uncensored": el ajuste elimina o reduce los rechazos ante solicitudes que los modelos alineados bloquearían, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Razonamiento y código: no confirmado; no hay documentación que lo verifique.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Investigación sobre desalineación y seguridad: el modelo permite estudiar cómo se comporta un modelo "uncensored" frente a solicitudes sensibles, comparándolo con su contraparte alineada. Es adecuado por su naturaleza explícitamente desalineada, pero requiere supervisión ética.
- Despliegue local en hardware de consumo: gracias a la cuantización GGUF y a los ~3.000 millones de parámetros activos, puede ejecutarse en GPUs de gama alta para consumo (por ejemplo, RTX 4090 con 24 GB) usando llama.cpp u Ollama, lo que facilita pruebas sin infraestructura de datacenter.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que requiera explorar temas que los modelos alineados rechazan; el ajuste "uncensored" evita bloqueos, aunque exige revisión humana posterior.
- Prototipado de asistentes conversacionales: su tag "conversational" y la compatibilidad con endpoints permiten integrarlo en un backend de chat para pruebas de concepto, siempre que se acepte la falta de garantías de calidad.
- Evaluación comparativa de cuantizaciones: al existir múltiples archivos GGUF en el repositorio (37,0 GB), sirve para medir el impacto de distintas cuantizaciones en la calidad de salida de un MoE de ~56.000 millones de parámetros.
- Experimentación con mezcla de expertos en local: permite estudiar el comportamiento de un MoE con activación dispersa en entornos sin clúster, aunque la documentación ausente limita la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Como referencia, un modelo de ~56.000 millones de parámetros en GGUF de 4 bits requiere aproximadamente 28-32 GB de VRAM; en 8 bits, unos 56 GB; en 16 bits, unos 112 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podría ser insuficiente para el modelo completo y requerir offloading a RAM; una A100 de 40 GB o 80 GB, o una H100, serían adecuadas para cuantizaciones mayores.
- ¿Cabe en GPU de consumo? Parcialmente: con cuantizaciones agresivas (Q4 o inferiores) y offloading parcial a RAM del sistema, podría ejecutarse en una RTX 4090 o RTX 3090, con latencia elevada.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B-Uncensored-GGUF | 56.376.690.560 | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 56.376.690.560 | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría (MoE de ~56.000 millones de parámetros, cuantizados en GGUF, con ajuste "uncensored"). No se conocen modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Documentación incompleta: la model card del autor indica "Upload in progress", por lo que no hay información sobre el proceso de cuantización, los archivos incluidos ni las variantes disponibles.
- Cero validación comunitaria: el repositorio tiene 0 descargas y 0 "likes", lo que impide confirmar la calidad o integridad de los archivos.
- Naturaleza "uncensored": el ajuste elimina filtros de rechazo, lo que puede producir contenido ofensivo, ilegal o peligroso; no es apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni documentación, no se puede estimar la fiabilidad factual.
- Idiomas y contexto desconocidos: no se especifican los idiomas soportados ni la longitud de contexto, lo que impide planificar su uso en aplicaciones multilingües o de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podría tener restricciones adicionales no documentadas; se recomienda verificar la licencia del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored.
- Sin garantías de producción: la ausencia de benchmarks, de información sobre el entrenamiento y de validación externa desaconseja su uso en entornos productivos sin una evaluación propia.
- Fecha de creación futura (2026-12-04): el repositorio parece tener una fecha anómala, lo que puede indicar metadatos inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
