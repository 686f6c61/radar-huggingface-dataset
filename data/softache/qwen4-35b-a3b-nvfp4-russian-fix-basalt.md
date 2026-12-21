# softache/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt es una reconstrucción cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario softache, orientada al ecosistema de inferencia Basalt. Se trata de un modelo base de arquitectura Mixture-of-Experts (35B parámetros totales, 3B activos según la nomenclatura del nombre) al que se ha fusionado un adaptador LoRA específico para corregir la calidad del ruso generado, eliminando inserciones espurias en inglés y chino.

El artefacto resultante pesa 34,38 GB y emplea cuantización NVFP4 (formato de punto flotante de 4 bits para GPU NVIDIA), con la capa de salida (`lm_head.weight`) fusionada con el LoRA a factor de escala 1,0 sobre los pesos BF16 originales y posteriormente cuantizada a INT8. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia radica en dos factores: por un lado, demuestra el flujo de trabajo de ajuste post-cuantización para modelos MoE de gran tamaño en el formato Basalt; por otro, resuelve un problema práctico muy concreto de los modelos multilingües de origen chino, que tienden a mezclar idiomas en la generación en ruso. El repositorio registra 1.390 descargas y 1 like desde su creación en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer; detalles internos no disponibles |
| Parámetros totales | 35B (según nomenclatura del modelo) |
| Parámetros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (cuerpo del modelo) + INT8 (capa `lm_head` fusionada con LoRA) |
| Idiomas soportados | Ruso (`ru`); el modelo base Qwen4-35B-A3B soporta multilingüe general, no detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propio del ecosistema Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Sobre esa base se ha aplicado un adaptador LoRA denominado "Russian Fix LoRA" (publicado por 0xHgageface) con factor de escala 1,0 sobre los pesos BF16 originales de la capa de salida. Tras la fusión, dicha capa se cuantizó a INT8 y se integró en el artefacto final en formato Basalt, con un tamaño de 34,38 GB.

La cuantización NVFP4 del cuerpo del modelo proviene de la build previa Qwen4-35B-A3B-Basalt (NVFP4) publicada por jesdga el 8 de diciembre. El autor indica que se han verificado las sumas de comprobación de todas las secciones del archivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni sobre el proceso de entrenamiento del LoRA (datos, épocas, hiperparámetros).

## Capacidades

- Generación de texto en ruso con calidad mejorada respecto al modelo base, según el autor.
- Reducción casi total de inserciones en inglés y chino durante la generación en ruso.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo está etiquetado únicamente como `ru`; el modelo base es multilingüe pero no se detalla el alcance.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de contenido en ruso para productos editoriales: el LoRA Russian Fix elimina las inserciones en inglés y chino que degradan la calidad del texto, lo que lo hace adecuado para artículos, documentación o respuestas de atención al cliente en ruso.
- Atención al cliente automatizada en ruso: el modelo puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está documentada y debe verificarse antes de desplegar.
- Traducción y localización hacia ruso: la corrección de mezcla de idiomas reduce la necesidad de post-procesado en pipelines de localización.
- Asistentes de código con salida en ruso: para equipos de desarrollo rusoparlantes que necesitan explicaciones y comentarios en ruso coherentes, manteniendo las capacidades de código del modelo base.
- Evaluación de cuantización NVFP4 en GPUs NVIDIA: el artefacto sirve como referencia para medir la degradación de calidad de NVFP4 frente a BF16 en un MoE de 35B.
- Investigación sobre ajuste post-cuantización: el flujo LoRA + fusión + cuantización INT8 de la capa de salida es un caso reproducible para estudiar cómo aplicar adaptadores a modelos ya cuantizados en 4 bits.
- Despliegue en el ecosistema Basalt: cualquier pipeline que ya use el runtime Basalt puede consumir este artefacto directamente sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que el modelo "muestra el mejor resultado en pruebas en ruso en comparación con otras soluciones Multilingual Fix para Basalt", pero no aporta cifras, métricas ni conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 34,38 GB en disco; en NVFP4 se espera un consumo de VRAM del orden de 20-25 GB para los pesos, más overhead de contexto y KV cache (no confirmado por el autor).
- GPU recomendadas: GPUs NVIDIA con soporte de NVFP4 (arquitecturas Blackwell y posteriores); no disponible la lista exacta de modelos validados.
- ¿Cabe en GPU de consumo? No disponible; NVFP4 requiere hardware específico, por lo que GPUs consumer anteriores a Blackwell probablemente no sean compatibles.
- Opciones de despliegue: runtime Basalt (formato nativo). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt | 35B (3B activos) | no disponible | Basalt (NVFP4) | Apache 2.0 | Este modelo; LoRA Russian Fix integrado |
| Qwen4-35B-A3B-NVFP4-Soviet.basalt | 35B (3B activos) | no disponible | Basalt (NVFP4) | Apache 2.0 | Variante del mismo autor con correcciones "más avanzadas" |
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B (3B activos) | no disponible | Basalt (NVFP4) | Apache 2.0 | Build original de jesdga sin LoRA Russian Fix |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 (safetensors) | Apache 2.0 | Modelo base oficial |

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para ruso; el rendimiento en otros idiomas no está documentado y podría degradarse respecto al modelo base.
- La cuantización NVFP4 y la cuantización INT8 de la capa de salida introducen pérdida de precisión no cuantificada en la información disponible.
- El LoRA se aplica solo a la capa de salida (`lm_head`); no se indica si se modificaron otras capas, por lo que la corrección podría no cubrir todos los patrones de mezcla de idiomas.
- No hay benchmarks publicados que respalden la afirmación de superioridad frente a otras soluciones Multilingual Fix.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA de terceros pueden tener condiciones adicionales no detalladas en esta ficha.
- Riesgo de alucinación: no evaluado; es una limitación general de los LLM que debe considerarse en producción.
- El formato Basalt limita la portabilidad: no es directamente convertible a GGUF ni safetensors sin herramientas específicas.
- El modelo se publicó en diciembre de 2026 y solo tiene 1 like y 1.390 descargas; la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softache/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt
- Variante Soviet: https://huggingface.co/softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Adaptador LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
