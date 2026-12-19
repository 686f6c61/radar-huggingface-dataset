# ProjectEuphoria/Euphoria-9B-GGUF

## Resumen

Euphoria-9B-GGUF es la edición cuantizada en formato GGUF de Euphoria-9B, un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial. El modelo está especializado en escritura creativa y, según su model card, pone un énfasis particular en la generación de contenido NSFW. Deriva de Qwen3.5 mediante preentrenamiento continuado y un posterior ajuste con aprendizaje por refuerzo guiado por rúbricas.

La propuesta técnica combina dos fases: un preentrenamiento continuado sobre 70 millones de artículos del corpus Euphoria-Writing-Pretrain-Corpus-70M con el optimizador Muon, y un RL con 15.000 prompts únicos repartidos en 14 tareas de escritura, cada uno con 15-20 criterios ponderados que actúan como recompensa. El resultado es un modelo orientado a narrativa, coherencia y control de requisitos formales (idioma, longitud, punto de vista), más que a tareas de razonamiento o código.

Su relevancia actual es acotada: se trata de un proyecto de investigación con 0 descargas y 1 like en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Es útil como referencia para quien estudie ajuste de modelos creativos con RL basado en rúbricas, pero no como opción de producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (preentrenamiento continuado); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo ocupa 50,6 GB, lo que sugiere múltiples niveles de cuantización; niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 y se somete a un preentrenamiento continuado con predicción del siguiente token sobre 70 millones de artículos del corpus Euphoria-Writing-Pretrain-Corpus-70M. El optimizador empleado es Muon, con warmup del learning rate seguido de decaimiento coseno. La model card incluye curvas de pérdida de preentrenamiento para las variantes 9B y 27B.

La segunda fase es un aprendizaje por refuerzo guiado por rúbricas sobre Euphoria-Writing-RL-15k, con 15.000 prompts únicos en 14 tareas de escritura. Cada prompt lleva asociados entre 15 y 20 criterios ponderados que se puntúan sobre el texto generado y se usan como recompensa. Los criterios se dividen en requisitos binarios (0 o 1) sobre idioma, longitud y punto de vista, y calidad de escritura (0-4) sobre coherencia narrativa, motivación de personajes y ritmo. La model card indica que algunos prompts de entrenamiento contienen material explícito o sensible. No se detalla la arquitectura interna (número de capas, cabezas, dimensión oculta) ni si se aplicaron técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a escritura creativa: narrativa, ficción y relato largo.
- Control de requisitos formales mediante el entrenamiento con rúbricas: idioma, longitud y punto de vista.
- Mejora explícita de coherencia narrativa, motivación de personajes y ritmo, según los criterios de RL declarados.
- Generación de contenido NSFW, con énfasis declarado por el autor.
- Conversación multi-turno (el pipeline es text-generation y las etiquetas incluyen "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Escritura creativa asistida en local: el modelo está diseñado para inferencia local en GGUF y su entrenamiento se centra en narrativa, por lo que encaja en flujos de redacción de ficción con control de longitud y punto de vista.
- Investigación sobre RL guiado por rúbricas: sirve como caso de estudio reproducible de cómo criterios ponderados (0/1 y 0-4) moldean el estilo y el cumplimiento de requisitos en un modelo de 9B.
- Generación de relatos con restricciones formales: los requisitos binarios de idioma, longitud y punto de vista permiten usarlo en tareas donde el formato es tan importante como el contenido.
- Estudio de sesgos y contenido sensible: al estar entrenado explícitamente para NSFW y con prompts sensibles, es útil para analizar comportamiento y filtros en entornos de investigación controlados.
- Prototipado de asistentes conversacionales de nicho literario: su etiqueta "conversational" y su formato GGUF permiten desplegarlo con llama.cpp u Ollama en equipos de desarrollo.
- Evaluación comparativa de cuantizaciones: el repo GGUF de 50,6 GB permite medir el impacto de distintas cuantizaciones en calidad narrativa frente al modelo base.
- Educación y discusión sobre entrenamiento de modelos: la model card documenta corpus, optimizador y esquema de recompensas, lo que lo convierte en material didáctico sobre pipelines de preentrenamiento continuado y RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye curvas de pérdida de preentrenamiento y de recompensa de RL (hasta el paso 306 en el 9B y el paso 64 en el 27B), sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de 9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-6 GB y las de 8 bits alrededor de 9-10 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 9B en cuantización baja es apto para GPU de consumo con 8-12 GB de VRAM, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones bajas, sin datos confirmados.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y servidores basados en GGUF; la etiqueta "endpoints_compatible" sugiere uso con endpoints compatibles. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-9B-GGUF | 8,95B | No disponible | Escritura creativa y NSFW, RL por rúbricas | No disponible | GGUF en Hugging Face |
| Qwen3.5 (base) | No disponible | No disponible | Modelo generalista de referencia | No disponible | No disponible en la información |
| Euphoria-27B-GGUF | No disponible (variante 27B) | No disponible | Escritura creativa y NSFW | No disponible | GGUF en Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (modelos creativos de 9B); la información proporcionada no incluye benchmarks ni especificaciones de los modelos comparables.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada no se puede asumir permiso de uso comercial; el propio autor describe el proyecto como no comercial y destinado a investigación, aprendizaje y discusión.
- Contenido NSFW y material sensible: el entrenamiento incluye contenido explícito y prompts sensibles, lo que exige filtros y políticas de uso claras en cualquier despliegue.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar comportamiento en contextos largos o en idiomas distintos del dominante en el corpus.
- Sesgos conocidos: no documentados por el autor; el sesgo derivado del corpus de 70 millones de artículos y de los criterios de rúbrica no está analizado.
- Madurez del proyecto: 0 descargas y 1 like en el momento de la consulta, sin señales de adopción ni mantenimiento a largo plazo.
- Ausencia de métricas de calidad: solo hay curvas de entrenamiento, insuficientes para validar el modelo en producción.
- El repositorio ocupa 50,6 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren probar varias cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-9B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
