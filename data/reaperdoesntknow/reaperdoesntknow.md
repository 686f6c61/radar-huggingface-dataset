# reaperdoesntknow/reaperdoesntknow

## Resumen

`reaperdoesntknow/reaperdoesntknow` es un repositorio de Hugging Face publicado por el usuario `reaperdoesntknow`, que la model card asocia a una actividad de investigación independiente bajo la denominación "Convergent Intelligence — Research Division" y a la firma "Convergent Intelligence LLC". El repositorio registra 0 descargas y 2 "likes", fue creado el 3 de agosto de 2026 y actualizado el 23 de diciembre de 2026, y no declara pipeline, licencia ni idiomas soportados.

La model card no describe el modelo concreto de este repositorio: se limita a una presentación del autor y a un índice de otros proyectos (checkpoints cuantizados en GGUF para despliegue en el borde, variantes de destilación sobre bases Qwen3, Gemma y LFM2.5, y trabajo de red-teaming adversario), junto con enlaces a dos documentos con DOI. No se especifica arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento del checkpoint publicado en esta página.

Por tanto, la ficha se redacta con la información disponible y marca explícitamente como "no disponible" todos los campos técnicos que el autor no documenta. La relevancia actual del repositorio es limitada desde el punto de vista de evaluación técnica: sin especificaciones ni pesos descritos, no es posible determinar su idoneidad para producción, y su interés se restringe al contexto del ecosistema de modelos pequeños que el autor declara mantener (más de 50 checkpoints públicos según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona escaleras de cuantización GGUF en la descripción general del autor, no para este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |
| Pipeline de Hugging Face | no disponible |
| Descargas / likes | 0 descargas / 2 likes |
| Fecha de creacion | 2026-08-03 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La información proporcionada no incluye descripción de la arquitectura del modelo alojado en este repositorio. La model card del autor menciona, como líneas de trabajo generales, pipelines de destilación sobre bases Qwen3, Gemma y LFM2.5, una metodología propia denominada "structure over scale" orientada a modelos de menos de 2B parámetros, y arquitecturas de autocrítica con el esquema "explore → examine → respond". Ninguno de estos elementos se atribuye explícitamente al checkpoint de esta página.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor cita dos publicaciones con DOI ("Structure Over Scale" y "Three Teachers to Dual Cognition") y un marco matemático en fase de investigación denominado "Discrepancy Calculus", pero no se indica que describan este modelo concreto.

## Capacidades

- No se documentan capacidades específicas del modelo de este repositorio.
- La model card menciona, para el conjunto de la obra del autor, modelos cuantizados para despliegue en el borde y variantes de investigación sin filtros ("uncensored"), sin asociarlas de forma explícita a este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Evaluación de repositorios de investigación: el caso de uso más directo es auditar la publicación como ejemplo de repositorio de investigación independiente, revisando metadatos, actividad del autor y trazabilidad de los artefactos enlazados.
- Estudio de ecosistemas de modelos pequeños destilados: si los checkpoints del autor estuvieran disponibles en otros repositorios enlazados, podrían servir como base para experimentos de destilación sobre Qwen3, Gemma o LFM2.5, siempre que se verifique la licencia de cada uno.
- Investigación en red-teaming y evaluación de modos de fallo: la model card declara trabajo en variantes sin mecanismos de seguridad; este tipo de artefactos se emplea en laboratorios de seguridad para estudiar el comportamiento de modelos sometidos a eliminación de guardarraíles, con las precauciones éticas y legales correspondientes.
- Despliegue en el borde: la línea de trabajo del autor incluye cuantización GGUF para dispositivos con recursos limitados; sería aplicable a otros repositorios del autor, no a este, del que no consta formato de pesos.
- Docencia y análisis de documentación de modelos: el repositorio sirve como caso práctico de model card sin especificaciones técnicas, útil para enseñar qué información mínima debe exigirse antes de adoptar un modelo.
- Integración en pipelines de CI/CD: no es viable con la información disponible, ya que no se declara pipeline, formato de pesos ni licencia, lo que impide automatizar su carga y verificar su uso permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el número de parámetros y el formato de pesos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin datos de tamaño.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este repositorio. La model card del autor menciona GGUF y cuantización para el borde en otros proyectos, pero no en este.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable: el repositorio no declara parámetros, contexto, licencia ni rendimiento, y la categoría del modelo no está definida. Se incluye la tabla con los campos que sí constan, dejando el resto como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reaperdoesntknow/reaperdoesntknow | no disponible | no disponible | no disponible | Repositorio de Hugging Face, 0 descargas, 2 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de especificaciones técnicas: no se declara arquitectura, tamaño, contexto ni formato de pesos, lo que impide cualquier evaluación de idoneidad.
- Licencia no disponible: sin licencia explícita, no se puede asumir permiso de uso comercial, redistribución ni modificación; en producción debe tratarse como no autorizado hasta aclaración del autor.
- Sin declaración de idiomas: no es posible garantizar un rendimiento aceptable en castellano ni en otros idiomas.
- Sin benchmarks ni evaluación publicada: no hay evidencia empírica de calidad, sesgos o tasa de alucinación.
- Contexto de la obra del autor: la model card menciona explícitamente variantes "uncensored" y trabajo de eliminación de guardarraíles; si este repositorio pertenece a esa línea, debe asumirse un riesgo elevado de respuestas inapropiadas o no alineadas y aplicar filtros externos.
- Actividad mínima del repositorio: 0 descargas y 2 likes, lo que apunta a un artefacto sin validación por parte de la comunidad.
- Riesgo de suplantación o ambigüedad de identidad: el texto de la model card enlaza a un dominio comercial y a DOI que no se han verificado en la información proporcionada; en entornos de producción conviene comprobar la procedencia antes de descargar o ejecutar artefactos.
- Advertencia de seguridad: no cargar pesos de un repositorio sin formato declarado y sin licencia en infraestructura productiva sin revisión previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/reaperdoesntknow
- Qwen3.5-0.8-Cyber-GGUF (mencionado en la model card): https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- TopologicalQwen (mencionado en la model card): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Colección DistilQwen (mencionada en la model card): https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Perfil de cuantizador independiente citado en la model card: https://huggingface.co/mradermacher
- Sitio del autor citado en la model card: https://convergentintel.com
