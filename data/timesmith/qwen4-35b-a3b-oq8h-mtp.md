# timesmith/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta ha sido publicada por el usuario timesmith mediante la herramienta oQ (oMLX v0.8.5), que aplica cuantización de precisión mixta por capas y por tipo de tensor en lugar de un único esquema uniforme. El resultado es un checkpoint de 33.168 millones de parámetros lógicos almacenado en 56,86 GiB, con un promedio efectivo de 14,725 bits por peso para el conjunto completo.

La relevancia de esta ficha radica en que el modelo incorpora tres componentes diferenciados: el modelo de lenguaje principal (11.382 millones de parámetros), una tabla de embeddings N-gram de gran tamaño (20.480 millones), un codificador visual (447 millones) y una cabeza MTP (multi-token prediction) de 859 millones. Esta estructura híbrida sugiere un modelo multimodal con decodificación especulativa integrada, orientado a ejecución local en hardware Apple Silicon mediante la librería MLX.

No obstante, la información pública disponible es muy limitada: el repositorio no incluye licencia, idiomas declarados, pipeline ni resultados de benchmarks, y no se ha publicado la model card del modelo base Qwen4-35B-A3B en la información proporcionada. Los datos técnicos que se detallan a continuación provienen exclusivamente de la model card de esta cuantización y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y cabeza MTP |
| Parametros totales | 33.167.571.603 (33.168B) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) identificado en los tags como `qwen4_moe`, con una particularidad estructural notable: más del 61% de los parámetros lógicos (20.480 millones) corresponden a una tabla de embeddings N-gram, almacenada en cuantización affine de 8 bits con grupo 32 (9 bits por peso efectivos). El modelo de lenguaje propiamente dicho ocupa 11.382 millones de parámetros y se almacena mayoritariamente en U32 (8.053 millones de parámetros, 30 GiB), lo que indica que una parte sustancial de los pesos del transformer se conserva en 32 bits. El resto del modelo de lenguaje usa affine 8-bit (grupo 128 y grupo 64) y BF16 (0.973 millones de parámetros).

El checkpoint incluye además un codificador visual de 447 millones de parámetros (0.893 GB) y una cabeza MTP de 859 millones de parámetros (0.912 GB). La presencia de la cabeza MTP (multi-token prediction) apunta a capacidades de decodificación especulativa o predicción de múltiples tokens por paso, una técnica que puede acelerar la inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización no los detalla y no se ha proporcionado la del modelo base.

La cuantización oQ de oMLX aplica precisión mixta según el rol de cada tensor: los embeddings N-gram reciben 8 bits con grupo 32, las capas lineales del transformer reciben 8 bits con grupos de 128 o 64, y una fracción pequeña se mantiene en BF16 o U32. El resultado es un promedio de 23,966 bits por peso excluyendo la tabla N-gram, o 14,725 bits por peso incluyéndola.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 11.382 millones de parámetros soporta tareas generativas generales, aunque no se han publicado evaluaciones específicas.
- Procesamiento visual: la presencia de un codificador visual de 447 millones de parámetros indica capacidad multimodal de entrada de imagen.
- Predicción multi-token (MTP): la cabeza MTP de 859 millones de parámetros sugiere decodificación especulativa o generación acelerada por predicción de múltiples tokens.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Memoria externa mediante N-gram: la tabla N-gram de 20.480 millones de parámetros podría actuar como mecanismo de recuperación o memoria asociativa, aunque su función exacta no se detalla en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior, aprovechando la tabla N-gram comprimida para reducir el ancho de banda de memoria.
- Investigación en cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de asignar precisión distinta a embeddings N-gram, capas lineales y cabezas auxiliares en la calidad final del modelo.
- Evaluación de decodificación especulativa: la cabeza MTP permite experimentar con técnicas de predicción multi-token para medir aceleraciones en throughput sin reentrenar.
- Prototipado multimodal: el codificador visual integrado facilita tareas de descripción de imágenes o respuesta a preguntas visuales en entornos de desarrollo con MLX.
- Análisis de arquitecturas MoE con memoria N-gram: útil para investigadores que estudien cómo las tablas de embeddings de gran tamaño afectan a la perplejidad y al coste de almacenamiento.
- Despliegue en estaciones de trabajo con memoria unificada: al requerir 56,86 GiB en disco, encaja en equipos con 64 GB de RAM unificada, aunque no en GPUs de consumo convencionales de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint ocupa 56,86 GiB en disco; se necesita al menos esa cantidad de memoria unificada o VRAM para cargarlo completo, más overhead de ejecución (estimación práctica: 64 GB o más).
- GPU recomendadas: no aplica directamente, ya que el formato es MLX (Apple Silicon). Para hardware NVIDIA sería necesario convertir los pesos a otro formato, no soportado de forma nativa por esta publicación.
- ¿Cabe en GPU de consumo? No en tarjetas de 24 GB (RTX 4090) ni de 48 GB; requeriría GPUs de 80 GB (A100/H100) si se convirtiera el formato, o Macs con memoria unificada de 64 GB o más.
- Opciones de despliegue: MLX (librería nativa), oMLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 33.168B (MoE) | no disponible | no disponible | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (base) | ~35B (MoE, A3B) | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- No se declaran idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- No hay benchmarks publicados: se desconoce la degradación de calidad introducida por la cuantización mixta frente al modelo original.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD sin conversión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto, lo que sugiere que no ha sido validado por la comunidad.
- La tabla N-gram de 20.480 millones de parámetros representa el 61,7% de los parámetros lógicos; su función exacta no se documenta, lo que dificulta evaluar su impacto en el comportamiento del modelo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card del modelo base, no es posible estimar la fiabilidad factual.
- No se especifica la longitud de contexto, dato crítico para aplicaciones de conversación o documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ8h-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
