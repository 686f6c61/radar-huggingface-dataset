# tobiawspac/kael-v5

## Resumen

Kael v5 es un proyecto de modelo de lenguaje desarrollado desde cero por el usuario tobiawspac, sin destilación a partir de un modelo mayor. El repositorio publicado en Hugging Face no contiene todavía los pesos del modelo: únicamente incluye el tokenizer preparado para una versión futura, junto con un fichero de metadatos. La model card describe la arquitectura prevista, pero no hay artefactos de inferencia disponibles en el momento de redactar esta ficha.

El tokenizer es un ByteLevel BPE con un vocabulario de 32 000 entradas y tokens especiales pad, eos, unk y mask. La arquitectura planificada es un transformer decoder-only de aproximadamente 52 millones de parámetros, 12 capas, dimensión de modelo 512, grouped-query attention con 8 cabezas de consulta y 4 de clave-valor, contexto de 1024 tokens, RoPE, SwiGLU y embeddings compartidos entre entrada y salida.

Su relevancia actual es limitada: se trata de un componente de tokenización para experimentación con modelos pequeños en checo, inglés y código fuente, no de un modelo listo para producción. Cualquier evaluación de capacidades, rendimiento o despliegue queda pendiente de la publicación de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (planificada; no hay pesos publicados) |
| Parametros totales | ~52 millones (planificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (planificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | checo (cs), ingles (en) y codigo fuente (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el repositorio contiene `tokenizer.json` y `tokenizer_meta.json` |

## Arquitectura y entrenamiento

La arquitectura prevista es un transformer decoder-only de unas 12 capas con d_model 512, grouped-query attention con 8 cabezas de consulta y 4 de clave-valor, RoPE para el codificado posicional, activación SwiGLU y embeddings compartidos entre la capa de entrada y la de salida. La ventana de contexto planificada es de 1024 tokens. El tokenizer asociado es un ByteLevel BPE con vocabulario de 32 000 entradas y tokens especiales pad, eos, unk y mask, definidos en `tokenizer_meta.json`.

No se han publicado datos sobre el corpus de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si habrá fases de RLHF, DPO o ajuste supervisado. La model card menciona checo, inglés y código fuente como lenguajes de entrenamiento previstos, pero no aporta cifras de mezcla ni detalles de procedencia de los datos. Tampoco se documenta ninguna innovación técnica más allá de la elección de grouped-query attention y embeddings compartidos, habituales en modelos de este tamaño.

## Capacidades

- No hay pesos publicados, por lo que no es posible verificar ninguna capacidad de generación de texto, razonamiento, código o matemáticas.
- El tokenizer soporta texto en checo e inglés, además de código fuente según la model card, con codificación ByteLevel BPE.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento, visión, audio ni otras capacidades especiales.
- El autor indica explícitamente que el tokenizer está pensado para experimentos con un modelo pequeño y que no es un chatbot listo para usar ni un sustituto de un modelo de lenguaje grande.

## Casos de uso

- Experimentación con tokenización en checo e inglés: cargar `tokenizer.json` mediante la librería `tokenizers` o `transformers` para analizar la segmentación de texto checo, inglés y código, y comparar el vocabulario de 32 000 entradas con otros tokenizers multilingües.
- Investigación sobre modelos pequeños desde cero: usar la configuración planificada (12 capas, d_model 512, contexto 1024) como referencia para reproducir o contrastar arquitecturas de ~52 millones de parámetros en entornos con recursos muy limitados.
- Preparación de corpus para entrenamiento futuro: emplear el tokenizer para preprocesar y medir la longitud en tokens de datasets checo-ingleses antes de entrenar el modelo.
- Docencia y prototipado de pipelines de NLP: el tokenizer permite construir demos de preprocesado, conteo de tokens y análisis de vocabulario sin necesidad de GPU.
- Evaluación de cobertura de vocabulario: comprobar qué proporción de un corpus checo o de código queda cubierta por las 32 000 entradas del BPE y detectar fragmentación excesiva en dominios concretos.
- Integración en herramientas de análisis estático de texto: usar el tokenizer como componente determinista en tareas de conteo, truncado y segmentación dentro de pipelines de datos, dado que no requiere inferencia de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos del modelo, no hay evaluación posible de MMLU, HumanEval, GSM8K ni de ninguna otra métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados. A título orientativo, un modelo de ~52 millones de parámetros en fp32 ocuparía del orden de 200 MB de pesos, pero esta cifra es una estimación aritmética y no un dato del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño, un modelo de ~52 millones de parámetros cabría en cualquier GPU de consumo actual, pero no hay artefactos para verificarlo.
- Opciones de despliegue: no disponible. El repositorio solo permite cargar el tokenizer con `tokenizers` o `transformers`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de ~52 millones de parámetros entrenados desde cero para checo e inglés con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia. Además, la ausencia de pesos impide cualquier comparación funcional.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; solo el tokenizer y sus metadatos. No es posible ejecutar inferencia con él.
- La arquitectura descrita es un plan, no una implementación verificada: los datos de capas, dimensión, cabezas y contexto provienen de la model card y no de artefactos publicados.
- El contexto planificado de 1024 tokens es muy reducido para tareas de conversación multi-turno o documentos largos.
- Los idiomas cubiertos se limitan a checo, inglés y código fuente; no hay soporte documentado de castellano.
- No hay información sobre sesgos, calidad del corpus, filtrado de datos ni riesgo de alucinación, al no existir modelo entrenado.
- La licencia Apache-2.0 cubre el código y el tokenizer, pero la model card advierte de que, al usar datos de entrenamiento, deben respetarse las licencias de las fuentes originales.
- Al no haber benchmarks ni evaluación independiente, no debe considerarse apto para producción en ningún escenario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiawspac/kael-v5
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
