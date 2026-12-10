# Pan-Wang-123456/Qwen4-35B-A3B-Uncensored-GGUF-by-AtomicChat

## Resumen

Este repositorio es un espejo de respaldo del modelo Qwen4-35B-A3B-Uncensored en formato GGUF, publicado originalmente por AtomicChat y replicado por el usuario Pan-Wang-123456. El nombre del modelo sugiere una variante del supuesto Qwen4 con arquitectura MoE (35B de parámetros totales y 3B activos), si bien el dato real de safetensors del repositorio indica 56.376.690.560 parámetros totales, lo que no coincide con la nomenclatura del nombre. Se trata de una versión "uncensored", es decir, con los mecanismos de rechazo y alineación de seguridad presumiblemente atenuados o eliminados.

El repositorio contiene únicamente cuantizaciones GGUF, concretamente un archivo Q4_K_M dividido en dos partes y un proyector multimodal en BF16 (mmproj), lo que apunta a capacidades de visión. El tamaño total del repositorio es de 39,5 GB. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio tiene cero descargas y cero likes, fue creado el 10 de diciembre de 2026 y la propia model card indica que es una copia de servicio de otro repositorio, sin documentación técnica propia sobre entrenamiento, arquitectura o evaluación. No se dispone de información verificable sobre el modelo base, su proceso de entrenamiento ni sus resultados en benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE; sin confirmar) |
| Parámetros totales | 56.376.690.560 (según safetensors del repo); el nombre indica 35B |
| Parámetros activos | No disponible (el nombre sugiere 3B activos; sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF, dividido en 2 partes); proyector multimodal BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj BF16 para visión) |

## Arquitectura y entrenamiento

No se dispone de información verificable sobre la arquitectura interna del modelo. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, patrón habitual en la familia Qwen. Sin embargo, el recuento real de parámetros en safetensors del repositorio (56.376.690.560) contradice esa cifra, por lo que la nomenclatura no es fiable.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card del espejo no incluye documentación técnica: solo describe el proceso de copia, la versión de origen (commit `95e7771c7eddf10c46201b6f425bf03d353b175c`) y la tabla de archivos. El sufijo "Uncensored" indica que se ha aplicado algún proceso de fine-tuning para reducir el rechazo de solicitudes, pero no se documenta el método.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Procesamiento multimodal: la presencia de un archivo `mmproj` en BF16 indica soporte de entrada de imágenes, presumiblemente con un codificador visual acoplado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Uso de imatrix en la cuantización (etiqueta `imatrix`), técnica que mejora la calidad de las cuantizaciones GGUF.
- Comportamiento "uncensored": menor probabilidad de rechazar solicitudes por motivos de seguridad, aunque no se especifica el alcance.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni idiomas concretos.

## Casos de uso

- Despliegue local en formato GGUF: el archivo Q4_K_M de 38,6 GB (suma de las dos partes) permite ejecutar el modelo en estaciones de trabajo con suficiente memoria, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Investigación sobre alineación y seguridad: al ser una variante "uncensored", puede emplearse para estudiar cómo se comporta un modelo sin mecanismos de rechazo, comparándolo con su versión alineada.
- Procesamiento de imágenes con texto: el proyector multimodal BF16 permite tareas de descripción de imágenes o preguntas visuales, siempre que el runtime GGUF soporte el pipeline multimodal correspondiente.
- Evaluación de cuantizaciones: el uso de imatrix en Q4_K_M permite comparar la degradación de calidad frente a pesos de mayor precisión en tareas conversacionales.
- Archivado y preservación: al ser un espejo de respaldo, garantiza la disponibilidad del modelo si el repositorio original se retira o cambia de licencia.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` permite validar su despliegue en infraestructuras de inferencia gestionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el Q4_K_M ocupa 38,6 GB en disco, por lo que requiere al menos ~40 GB de memoria unificada o combinada para cargar los pesos, más overhead de contexto.
- El proyector multimodal BF16 añade 0,9 GB adicionales.
- GPU recomendadas: no hay datos oficiales; por tamaño, cabría en una A100 80 GB, H100 80 GB o en configuraciones multi-GPU. En consumer, no cabe en una RTX 4090 (24 GB) sin offloading parcial a RAM del sistema.
- Cabe en consumer GPU solo con offloading parcial (por ejemplo, RTX 4090 con 64 GB de RAM del sistema), con latencia degradada.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el soporte multimodal depende del runtime concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información verificable sobre el modelo base ni sobre alternativas comparables con datos contrastados en la información proporcionada.

## Limitaciones y advertencias

- El recuento real de parámetros (56.376.690.560) no coincide con la nomenclatura "35B-A3B", lo que genera incertidumbre sobre la arquitectura real y los requisitos de memoria.
- La variante "uncensored" implica un mayor riesgo de generar contenido dañino, ofensivo o inexacto; no es adecuada para aplicaciones de cara al público sin filtros adicionales.
- No hay documentación sobre sesgos, datos de entrenamiento ni evaluación de calidad.
- Riesgo elevado de alucinación no cuantificado.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en español o en contextos largos.
- El repositorio es un espejo con cero descargas y sin mantenimiento aparente; la licencia Apache 2.0 se hereda del origen, pero la responsabilidad legal del uso recae en el usuario.
- La fecha de creación (diciembre de 2026) y la ausencia de verificación externa impiden confirmar la autenticidad del modelo respecto a una hipotética familia Qwen4 oficial.
- Para producción, se recomienda validar el modelo contra su fuente original y realizar evaluaciones propias de seguridad y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/Qwen4-35B-A3B-Uncensored-GGUF-by-AtomicChat
- Repositorio de origen citado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Commit de origen citado: `95e7771c7eddf10c46201b6f425bf03d353b175c`
