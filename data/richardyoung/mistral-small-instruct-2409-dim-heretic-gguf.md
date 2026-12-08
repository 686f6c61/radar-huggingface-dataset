# richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF

## Resumen

Este repositorio contiene una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-DiM-heretic, una variante "abliterated" o "uncensored" del Mistral Small Instruct 2409 de Mistral AI, publicada por el usuario richardyoung. El modelo parte de la arquitectura Mistral Small de 22.247 millones de parametros (aproximadamente 22B) y ha sido modificado mediante tecnicas de "heretic" y abliteration para eliminar los mecanismos de rechazo del modelo original, orientandolo a investigacion sobre alineamiento y comportamiento de modelos. La cuantizacion se ha realizado con imatrix y esta pensada para su uso con llama.cpp y Ollama.

El interes de esta ficha es fundamentalmente practico: permite ejecutar un modelo de 22B en hardware de consumo mediante cuantizacion GGUF, con todas las capacidades del Mistral Small Instruct original pero sin las restricciones de seguridad habituales. Es relevante para investigadores que estudian el efecto de la abliteration en el rendimiento, para desarrolladores que necesitan un modelo local sin filtros para tareas de generacion de texto controladas, y como ejemplo de la cadena de publicacion de variantes derivadas en el ecosistema open source.

El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones. La licencia declarada es "mrl" (Mistral Research License), heredada del modelo base, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral Small), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 22.247.282.688 (≈22B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License, heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp), repo de 52,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small Instruct 2409, un transformer decoder-only de aproximadamente 22B parametros. Sobre ese modelo base, richardyoung ha aplicado tecnicas de "heretic" y abliteration, que consisten en identificar y neutralizar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder a determinadas peticiones. El modelo intermedio es richardyoung/Mistral-Small-Instruct-2409-DiM-heretic, del que este repositorio es una cuantizacion.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en la variante derivada. La cuantizacion se ha realizado con imatrix (importance matrix), una tecnica que calcula matrices de importancia para mejorar la calidad de la cuantizacion a bajos bits. Se desconoce el detalle de los niveles de cuantizacion publicados y el proceso exacto de abliteration aplicado.

## Capacidades

- Generacion de texto conversacional en ingles, con formato instruct.
- Razonamiento general y respuesta a preguntas, heredado del Mistral Small Instruct original.
- Generacion de codigo y matematicas a nivel de modelo generalista de 22B, aunque no se han publicado evaluaciones especificas de esta variante.
- Comportamiento sin rechazo (uncensored): responde a peticiones que el modelo original declinaria, lo que es el objetivo declarado de la variante heretic.
- Compatible con llama.cpp y Ollama, lo que permite ejecucion local y despliegue en endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: permite comparar el comportamiento del modelo original frente a la variante heretic en las mismas tareas, midiendo el efecto de la eliminacion de rechazos sobre calidad, coherencia y sesgos.
- Generacion de texto creativo sin filtros: para proyectos de escritura de ficcion, guiones o narrativa donde el modelo original bloquearia contenido sensible, en un entorno controlado y con revision humana.
- Ejecucion local en hardware de consumo: gracias a la cuantizacion GGUF e imatrix, el modelo puede desplegarse con llama.cpp u Ollama en estaciones de trabajo con GPU de gama alta, sin depender de APIs externas.
- Procesamiento por lotes de documentos en ingles: generacion de resumenes, reescritura y extraccion de informacion sobre corpus en ingles, aprovechando el contexto del modelo base (longitud concreta no disponible).
- Desarrollo y pruebas de pipelines de inferencia: util como modelo de referencia para validar integraciones con llama.cpp, Ollama o endpoints compatibles antes de pasar a modelos mas grandes.
- Analisis de robustez y seguridad: empleo como caso de estudio de los riesgos de publicar variantes sin filtros, para evaluar clasificadores de contenido y politicas de moderacion.
- Asistencia en tareas de codigo en local: generacion y explicacion de fragmentos de codigo en ingles, con la ventaja de no enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible el detalle por cuantizacion en la informacion proporcionada; para un modelo de 22B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 13-15 GB y las de 8 bits en torno a 24 GB, aunque estas cifras son estimaciones generales y no datos publicados para este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar RTX 4090 (24 GB) para cuantizaciones de 4-5 bits y A100/H100 para cuantizaciones mayores o mayor contexto.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones de 4 bits en GPUs con 16-24 GB, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y endpoints compatibles (tags del repositorio); vLLM y TGI no se mencionan para formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-DiM-heretic-GGUF (este) | ≈22B | no disponible | mrl | Gated en HF, GGUF | Variante abliterated cuantizada |
| Mistral Small Instruct 2409 (original) | ≈22B | no disponible | mrl | Disponible en HF | Modelo base con filtros de seguridad |
| Mistral-Small-Instruct-2409-DiM-heretic (sin cuantizar) | ≈22B | no disponible | mrl | Disponible en HF | Version intermedia del mismo autor |
| Otras variantes abliterated de Mistral Small | ≈22B | no disponible | variable | variable | No disponible comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante con alternativas.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ofensivo o ilegal; requiere supervision humana y politicas de uso estrictas.
- Riesgo de alucinacion: como todo modelo generativo de este tamano, puede inventar hechos, citas y codigo incorrecto; no se han publicado evaluaciones de fidelidad para esta variante.
- Sesgos: hereda los sesgos del corpus de entrenamiento del Mistral Small original, y la abliteration puede alterar el comportamiento en temas sensibles de forma impredecible.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia mrl (Mistral Research License): restringe el uso comercial; es necesario revisar los terminos exactos antes de cualquier despliegue en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatizada.
- Falta de documentacion: no se detallan los niveles de cuantizacion, el proceso de abliteration ni evaluaciones; la reproducibilidad es limitada.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, por lo que no debe asumirse la del modelo base sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic
- Modelo original de Mistral AI: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
