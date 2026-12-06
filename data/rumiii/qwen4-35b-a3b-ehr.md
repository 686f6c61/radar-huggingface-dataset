# Rumiii/Qwen4-35B-A3B-EHR

## Resumen

Qwen4-35B-A3B-EHR es un modelo publicado en Hugging Face por el usuario Rumiii bajo licencia Apache 2.0. Por la nomenclatura del identificador, se trata de una variante o ajuste fino del hipotético modelo Qwen4 con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El sufijo "EHR" apunta a un ajuste orientado a registros de salud electrónicos (electronic health records), es decir, un modelo especializado en dominios clínicos.

La información publicada es extremadamente escasa: la model card únicamente contiene la declaración de licencia Apache 2.0 y una captura de pantalla, sin texto descriptivo, sin especificaciones técnicas, sin datos de entrenamiento ni resultados de evaluación. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo día (6 de diciembre de 2026), lo que indica una publicación reciente y sin validación comunitaria.

Por tanto, esta ficha recoge lo que puede inferirse de forma razonable a partir del nombre y la licencia, y marca explícitamente como "no disponible" todo aquello que el autor no ha documentado. Cualquier uso en producción debería ir precedido de una evaluación propia, dado que no existe evidencia publicada sobre su calidad, sesgos o comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura A3B sugiere mezcla de expertos, sin confirmar) |
| Parametros totales | 35 000 millones (inferido del identificador, sin confirmar) |
| Parametros activos | 3000 millones (inferido del identificador A3B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador "35B-A3B" sigue el patrón habitual de denominación de modelos de mezcla de expertos, en el que el primer número indica los parámetros totales y el segundo los parámetros activos por token. De confirmarse, implicaría un modelo con un coste de inferencia comparable a un modelo denso de unos 3000 millones de parámetros, pero con la capacidad de representación de un modelo mucho mayor.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del corpus, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre posibles innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal. El sufijo "EHR" sugiere un ajuste fino sobre datos clínicos, pero el autor no documenta ni el origen, ni el tamaño, ni el proceso de anonimización de esos datos.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de esta familia, sin evidencia publicada específica para esta variante.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; el autor no declara idiomas soportados.
- Capacidades específicas de dominio clínico: presumiblemente el objetivo del ajuste "EHR", pero sin descripción de qué tareas cubre (extracción de entidades, resumen de historiales, codificación CIE, etc.).
- Modo de razonamiento extendido, visión o audio: no documentado.

## Casos de uso

- Extracción de entidades clínicas: el sufijo EHR sugiere un ajuste para identificar diagnósticos, fármacos y procedimientos en notas clínicas; requeriría validación propia antes de cualquier uso real.
- Resumen de historiales clínicos: un modelo con arquitectura MoE de bajo coste de activación podría procesar documentos largos de forma económica, aunque la longitud de contexto no está documentada.
- Asistencia a la codificación médica: apoyo a la asignación de códigos CIE-10 o SNOMED a partir de texto libre, siempre con revisión humana.
- Procesamiento por lotes de documentación sanitaria: el bajo número de parámetros activos (si se confirma) abarataría el despliegue en pipelines de extracción masiva.
- Investigación en NLP clínico: como base para experimentos académicos sobre ajuste fino en dominios sanitarios, dada la licencia Apache 2.0.
- Prototipado de asistentes de documentación clínica: para generar borradores de informes que un profesional revisaría después, sin uso autónomo.
- Evaluación comparativa de modelos especializados: como punto de partida para estudiar el efecto del ajuste de dominio sobre una base MoE.

En todos los casos, la ausencia de documentación y de evaluaciones obliga a tratar el modelo como no validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 35 000 millones de parámetros totales, en precisión de 16 bits harían falta del orden de 70 GB de VRAM; en cuantización de 8 bits, unos 35 GB; y en 4 bits, unos 18-20 GB. Estas cifras son estimaciones genéricas y no han sido verificadas para este modelo.
- GPU recomendadas: no documentadas. Por tamaño, un despliegue sin cuantizar requeriría A100 80 GB o H100; con cuantización podría intentarse en una RTX 4090 de 24 GB, sujeto a comprobación real.
- Compatibilidad con GPU de consumo: incierta; dependería de la disponibilidad de pesos cuantizados, que el autor no publica.
- Opciones de despliegue: no documentadas. Los formatos habituales (vLLM, llama.cpp, Ollama, TGI) podrían servir si los pesos están en safetensors o GGUF, pero se desconoce el formato real.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-EHR | 35B totales / 3B activos (inferido) | No disponible | Apache 2.0 | Hugging Face, sin descargas |
| Qwen2.5-32B | 32B densos | 131 072 tokens | Apache 2.0 | Ampliamente disponible y documentado |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32 768 tokens | Apache 2.0 | Ampliamente disponible y documentado |
| Qwen3-30B-A3B | 30,5B totales / 3,3B activos | 131 072 tokens | Apache 2.0 | Ampliamente disponible y documentado |

La comparación es aproximada: los modelos alternativos cuentan con documentación completa y evaluaciones públicas, mientras que Qwen4-35B-A3B-EHR carece de ambas. La coincidencia de nomenclatura con Qwen3-30B-A3B sugiere un posible linaje, pero el autor no lo confirma.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card solo contiene la licencia y una imagen, sin especificaciones ni instrucciones de uso.
- Sin evaluaciones publicadas: no hay benchmarks, ni pruebas de seguridad, ni análisis de sesgos.
- Riesgo de alucinación desconocido: no hay datos sobre su comportamiento en dominios de alto riesgo como el sanitario.
- Dominio clínico sensible: cualquier uso en salud exige validación clínica independiente, cumplimiento del RGPD y de la normativa de productos sanitarios de la UE.
- Idiomas no declarados: se desconoce si el ajuste conserva capacidades multilingües o si está sesgado hacia el inglés.
- Contexto no documentado: imposible planificar arquitecturas que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no exime de responsabilidades sobre los datos de entrenamiento ni sobre el cumplimiento normativo.
- Repositorio sin tracción: cero descargas y cero likes en la fecha de consulta, lo que reduce la probabilidad de que existan informes de terceros.
- Posible modelo no verificado: la denominación "Qwen4" no corresponde a una familia ampliamente documentada en el momento de la consulta, por lo que conviene tratar la identidad del modelo base como no confirmada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR
- Imagen incluida en la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/X_lWhJakce9GdtWWnNSuW.png
