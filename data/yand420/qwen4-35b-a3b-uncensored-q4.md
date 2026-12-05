# Yand420/Qwen4-35B-A3B-Uncensored-Q4

## Resumen

Qwen4-35B-A3B-Uncensored-Q4 es una cuantización GGUF de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es un fine-tune sin censura del Qwen/Qwen4-35B-A3B. El modelo original es un transformer de arquitectura MoE (mixture of experts) con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B. Esta versión, publicada por el usuario Yand420, aplica la receta de cuantización dinámica UD-IQ4_XS de Unsloth para reducir el peso a 32 GB y permitir su ejecución completa en una única GPU de 24 GB.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de gran tamaño con capacidades multimodales (pipeline image-text-to-text), una ventana de contexto muy amplia (131.072 tokens verificados en una RTX 4090) y una receta de cuantización de alta calidad basada en importance matrix. El resultado es un modelo que puede desplegarse en hardware de consumo con velocidades de decodificación superiores a 200 tok/s gracias a la decodificación especulativa MTP.

El modelo está pensado para desarrolladores que necesitan un modelo local con capacidad de razonamiento, generación de código y visión, sin restricciones de contenido, y que disponen de una GPU de 24 GB. La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza "uncensored" traslada al usuario toda la responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión y cabeza MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | 131.072 tokens verificados en 24 GB; 196.608 y 262.144 fallaron por asignación de buffers |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (receta dinámica por tensor: expertos IQ4_XS/Q4_K, output Q6_K, token_embd Q5_K, per_layer_token_embd IQ4_NL); proyector visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Incorpora una torre de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. El fine-tune OpenUncensored elimina los comportamientos de rechazo del modelo original; según la model card, la torre de visión permanece byte-idéntica al modelo stock de Qwen.

El proceso de cuantización documentado consta de dos pasos: primero se convierte de safetensors BF16 a GGUF Q8_0 con el conversor de llama.cpp mainline (soporte Qwen4, PR #33626); después se recuantiza a UD-IQ4_XS con `llama-quantize --allow-requantize`, aplicando los tipos por tensor de la receta Dynamic v3.1 de Unsloth para Qwen4-35B-A3B y su importance matrix calculada sobre el modelo stock. La recuantización desde Q8_0 en lugar de BF16 (por restricción de espacio en disco) introduce un pequeño error adicional sobre la receta. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking configurable por petición mediante `reasoning_effort` o `enable_thinking`.
- Generación de código: la model card incluye una prueba privada de 6 módulos Python escritos one-shot y evaluados con 101 tests pytest.
- Capacidades multimodales de imagen a texto (image-text-to-text) mediante el proyector visual `mmproj-BF16.gguf`.
- Decodificación especulativa MTP (`--spec-type draft-mtp`) para acelerar la generación.
- Soporte de tool calling y function calling a través del servidor llama.cpp con `--jinja`.
- Compatibilidad con el endpoint Anthropic de llama.cpp (mencionado el uso desde Claude Code).
- Modelo sin censura: elimina los rechazos del modelo original.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar módulos Python completos a partir de una especificación, como demuestra la prueba interna con 101 tests pytest superados en 95-101 de 101 en tres ejecuciones. Adecuado para desarrolladores con una RTX 4090 que quieran un asistente de código sin dependencia de la nube.
- Agente de codificación integrado en IDE: la compatibilidad con el endpoint Anthropic de llama.cpp permite conectarlo a clientes tipo Claude Code, usando tool calling y razonamiento multi-paso con contexto de 131.072 tokens.
- Procesamiento de documentos largos con visión: la ventana de 131.072 tokens y la torre de visión permiten analizar documentos escaneados, capturas o diagramas junto con texto extenso en una sola pasada.
- Análisis de imágenes en pipelines de datos: el proyector visual BF16 permite extraer descripciones o metadatos de imágenes dentro de flujos automatizados, con el modelo corriendo íntegramente en una GPU de 24 GB.
- Generación de contenido sin restricciones para investigación: útil en estudios sobre alineación, seguridad o comportamiento de modelos sin censura, donde se necesita comparar respuestas con y sin rechazos.
- Despliegue multi-usuario en una sola GPU: la configuración documentada con 4 slots paralelos y KV cache cuantizada a q8_0 permite servir varias conversaciones concurrentes en 23,5 GB de VRAM.
- Prototipado rápido de aplicaciones conversacionales: con ~210 tok/s de decodificación en single-stream, la latencia es adecuada para interfaces interactivas de chat.

## Benchmarks y rendimiento

La model card incluye únicamente una prueba interna de codificación (no un benchmark estándar): 6 módulos Python escritos one-shot desde una especificación, evaluados con 101 tests pytest, 3 muestras, thinking off, temperatura 0.2.

| Modelo | Tests superados (3 ejecuciones) | Media | Velocidad de decodificación (single) |
|---|---|---|---|
| Esta cuantización | 101 / 95 / 97 | 97,7 | ~214 tok/s |
| Qwen3.8-27B (misma GPU) | 98 / 101 / 100 | 99,7 | ~22 tok/s |

El autor advierte explícitamente que se trata de una comprobación de sanidad para detectar daño por cuantización, no de un benchmark. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~23,5 GB en la configuración probada (RTX 4090, 24 GB) con contexto de 131.072 tokens, 4 slots paralelos y KV cache q8_0.
- GPU recomendadas: RTX 4090 (24 GB) verificada; cualquier GPU con 24 GB o más (RTX 3090, A100 40/80 GB, H100) debería funcionar con margen adicional.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB, usando `-ot per_layer_token_embd=CPU` para mantener la tabla de embeddings por capa en RAM del sistema.
- Contexto máximo en 24 GB: 131.072 tokens; 196.608 y 262.144 fallaron al asignar buffers de cómputo incluso con `-ub 256`.
- Opciones de despliegue: llama.cpp mainline (diciembre 2026 o posterior) con `llama-server`; el formato GGUF es compatible con llama.cpp y, presumiblemente, con Ollama, aunque no se documenta explícitamente.
- Throughput: ~210-214 tok/s de decodificación single-stream con decodificación especulativa MTP en RTX 4090.
- Sampling recomendado: thinking con temp 1.0, top_p 0.95, top_k 20; non-thinking con temp 0.7, top_p 0.8, presence_penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4 (este) | 56,4 B totales / ~3 B activos | 131.072 | Apache-2.0 | GGUF en HF | Cuantización 4-bit, visión, sin censura |
| Qwen3.8-27B | 27 B (no confirmado) | No disponible | No disponible | No disponible | Comparado en la prueba interna del autor; ~22 tok/s en la misma GPU |
| Qwen4-35B-A3B (stock) | 56,4 B totales / ~3 B activos | No disponible | No disponible | No disponible | Modelo base original con censura y torre de visión idéntica |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría (MoE multimodal de ~35 B activos 3 B). La única comparación numérica disponible es la prueba interna frente a Qwen3.8-27B.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune elimina los rechazos del modelo original; el usuario es responsable del uso y del contenido generado.
- El comportamiento de rechazo de esta cuantización concreta no fue evaluado por separado.
- La recuantización desde Q8_0 en lugar de BF16 (por falta de espacio en disco) añade un pequeño error adicional sobre la receta UD-IQ4_XS.
- La prueba de codificación es una comprobación de sanidad privada, no un benchmark; no debe usarse para comparaciones de rendimiento.
- Contexto limitado a 131.072 tokens en GPUs de 24 GB; contextos superiores requieren más VRAM o configuraciones no documentadas.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de censura puede generar contenido inapropiado en producción sin filtros adicionales.
- Requiere llama.cpp mainline de diciembre de 2026 o posterior (soporte Qwen4, PR #33626); versiones anteriores no cargarán el modelo.
- La plantilla de chat stock puede lanzar "Conflicting thinking settings" con clientes que envían `reasoning_effort`; se incluye una plantilla tolerante opcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yand420/Qwen4-35B-A3B-Uncensored-Q4
- Modelo base del fine-tune: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unsloth (receta e importance matrix): https://huggingface.co/unsloth
- Pull request de soporte Qwen4 en llama.cpp: PR #33626 (referenciado en la model card, sin URL directa disponible)
