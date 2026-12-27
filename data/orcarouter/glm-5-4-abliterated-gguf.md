# orcarouter/GLM-5.4-abliterated-GGUF

## Resumen

GLM-5.4-abliterated-GGUF es una redistribución cuantizada en formato GGUF del modelo base zai-org/GLM-5.4, publicada por el usuario orcarouter. El modelo original es un transformer de tipo Mixture of Experts (MoE) desarrollado por Z.ai (zai-org), con aproximadamente 743.377 millones de parámetros totales según los metadatos del Hub. La variante "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo en los pesos para reducir las negativas del modelo a ciertas peticiones, lo que produce una versión sin censura ("uncensored") del modelo original.

Esta ficha es relevante ahora porque permite ejecutar localmente un modelo frontera de más de 700.000 millones de parámetros mediante llama.cpp, con cuantizaciones de precisión mixta generadas a partir de una matriz de importancia (imatrix). El repositorio ocupa 669,6 GB y acumula 3.262 descargas en los primeros tres días desde su publicación (24 de diciembre de 2026), lo que indica un interés notable en la comunidad de inferencia local.

El modelo está orientado a generación de texto conversacional y razonamiento, con soporte documentado de inglés y chino, y acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones de la licencia glm-5.4 y del modelo base para descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según las etiquetas del repositorio |
| Parámetros totales | 743.377.032.194 (~743,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con precisión mixta (mixed-precision) e imatrix; los niveles concretos no se detallan en la información disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | glm-5.4 (licencia "other", acceso gated) |
| Formato de pesos | GGUF (librería llama.cpp) |
| Modelo base | zai-org/GLM-5.4 |
| Tamaño del repositorio | 669,6 GB |
| Pipeline | text-generation (conversacional) |
| Compatibilidad | endpoints_compatible, llama.cpp, local |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.4 es un transformer de tipo Mixture of Experts con 743.377 millones de parámetros totales, según los metadatos del Hub. La etiqueta "glm_loop" sugiere la presencia de mecanismos de tipos de bucle o iteración internos característicos de la familia GLM, aunque la información disponible no describe en detalle en qué consisten. Tampoco se detallan el número de expertos, el número de parámetros activos por token ni la configuración de las capas de atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación en el modelo base. La variante abliterated modificó los pesos del modelo base mediante ablación direccional para eliminar la tendencia a rechazar peticiones, y después fue cuantizada a GGUF con precisión mixta e imatrix para reducir el tamaño manteniendo la calidad en los pesos más sensibles. Esta redistribución no ha sido entrenada desde cero: hereda íntegramente los datos de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y modo de pensamiento ("reasoning" en las etiquetas; el repositorio menciona etiquetas think del modelo base).
- Capacidad de tool calling / function calling: no confirmada explícitamente en la información disponible.
- Capacidad de agentes y razonamiento multi-paso: el modelo base está etiquetado con "reasoning", pero no se detalla soporte de agentes.
- Capacidades multilingües: limitadas a inglés y chino según los metadatos.
- Comportamiento sin censura ("abliterated", "uncensored"): mayor disposición a responder peticiones que el modelo base rechazaría.
- Ejecución local mediante llama.cpp gracias al formato GGUF y a la cuantización de precisión mixta.
- Capacidades de visión, audio o generación de imágenes: no disponibles.

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar cómo la ablación direccional afecta al comportamiento de rechazo en un modelo frontera, comparando sus respuestas con las de zai-org/GLM-5.4 en un conjunto de peticiones sensible.
- Evaluación de cuantización mixta: al estar disponible en GGUF con imatrix, sirve para medir la degradación de calidad de un modelo de ~743 B al cuantizarlo, ejecutando benchmarks sobre distintas variantes y comparándolas con el modelo base en precisión completa.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido narrativo con temáticas que el modelo base rechazaría, siempre que el usuario asuma la responsabilidad legal del contenido generado.
- Despliegue local en entornos aislados: al soportar llama.cpp y acceso local, es adecuado para laboratorios con hardware de alta gama que necesitan un modelo de razonamiento de gran escala sin depender de API externas.
- Procesamiento bilingüe inglés-chino: tareas de redacción, resumen o traducción entre ambos idiomas en entornos de desarrollo donde se trabaja con documentación o contenido técnico en chino.
- Conversación de contexto largo en prototipos: aunque la longitud de contexto no está publicada, el modelo está etiquetado como conversacional y puede usarse en prototipos de chat multi-turno con una ventana amplia, pendiente de verificación empírica.
- Base para destilación de conocimiento: un modelo de este tamaño puede generar datos sintéticos de razonamiento para entrenar modelos más pequeños, aprovechando su etiqueta "reasoning" en el modo de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 669,6 GB en GGUF de precisión mixta, por lo que una variante concreta de cuantización de menor precisión podría rondar los 200-400 GB, pero los niveles publicados no están detallados en la información disponible.
- GPU recomendadas: por el tamaño total de ~743 B de parámetros, el despliegue requiere configuraciones multi-GPU o servidores con memoria unificada de gran capacidad (por ejemplo, nodos con múltiples H100 80 GB o plataformas Apple con memoria unificada amplia); no se especifican configuraciones concretas en la información disponible.
- Consumer GPU: no cabe en GPU de consumo estándar (RTX 4090 de 24 GB) en cuantizaciones completas; sería necesario offloading masivo a memoria del sistema o a disco, con una penalización severa de latencia.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF), servidores compatibles con el formato GGUF y endpoints compatible según las etiquetas. No se confirma soporte de vLLM, TGI, Ollama ni otros motores en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-abliterated-GGUF (este modelo) | ~743,4 B | no disponible | glm-5.4 (gated) | Hugging Face, acceso restringido |
| zai-org/GLM-5.4 (base) | ~743,4 B (heredado) | no disponible | glm-5.4 | Hugging Face (modelo base) |
| Otras variantes GGUF de la familia GLM | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación facilitada; la única alternativa documentada es el modelo base zai-org/GLM-5.4, con los mismos parámetros totales pero con comportamientos de rechazo intactos y sin la modificación abliterated.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated, la eliminación de mecanismos de rechazo puede aumentar la producción de contenido dañino, ofensivo o ilegal; no se han publicado evaluaciones de seguridad de esta variante.
- Riesgo de alucinación: un modelo de 743 B sigue siendo susceptible de alucinar, y la cuantización GGUF puede acentuar los errores en tareas de razonamiento preciso; no hay benchmarks que cuantifiquen esta degradación.
- Limitaciones de idioma: el soporte multilingüe declarado se limita a inglés y chino; el español no está listado entre los idiomas soportados.
- Restricciones de licencia: la licencia glm-5.4 ("other") y el acceso gated obligan a aceptar condiciones en Hugging Face; las cláusulas concretas sobre uso comercial no se detallan en la información disponible, por lo que debe revisarse la licencia oficial antes de producción.
- Origen comunitario: el repositorio lo mantiene un usuario (orcarouter) no oficial, sin verificación de Z.ai; no hay garantía de integridad de los pesos modificados.
- Tamaño desproporcionado para despliegues convencionales: 669,6 GB de repositorio hacen inviable el uso en infraestructura estándar y con latencias de producción sin clúster dedicado.
- La técnica de ablación puede degradar capacidades generales más allá de los rechazos, un efecto colateral conocido en modelos abliterated que no está cuantificado aquí.
- No hay información sobre la longitud de contexto efectiva, el número de parámetros activos ni el soporte de tool calling, lo que limita la planificación de arquitecturas de agentes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/orcarouter/GLM-5.4-abliterated-GGUF)
- [Modelo base zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
- Paper, blog, repositorio de llama.cpp y demos: no disponibles en la información proporcionada.
