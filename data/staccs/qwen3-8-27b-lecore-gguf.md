# staccs/Qwen3.8-27B-lecore-GGUF

## Resumen

Qwen3.8-27B-lecore-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el usuario staccs (Jarett Dunn) bajo el paraguas de un proyecto denominado "QwenCoin" y con el motor de cuantización TensorFold/leCore. No se trata de un modelo nuevo entrenado desde cero, sino de una exportación de pesos cuantizados pensada para su uso con llama.cpp, Ollama y LM Studio. El modelo base pertenece a la familia Qwen y, según los datos reales de safetensors, contiene 26.895.998.464 parámetros (aproximadamente 27B), lo que lo sitúa en la gama de modelos densos de gran tamaño.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar un modelo de ~27B en hardware de consumo mediante cuantización Q4_K_M y una variante propietaria llamada "lecore-mix". Por otro, el repositorio presenta varias inconsistencias y advertencias que conviene conocer antes de usarlo en producción: la model card reconoce que la asignación de bits por tensor acabó siendo uniforme de 4 bits, que la variante lecore-mix no ha sido verificada con su cargador específico, y que el export es solo texto (sin torre de visión). El idioma declarado es únicamente inglés y la licencia es Apache 2.0, heredada del modelo base.

El contexto del modelo base no se detalla en la información proporcionada, aunque la model card menciona cálculos de KV en fp16 a 8.192 tokens y capas de atención híbrida Gated-DeltaNet, lo que sugiere una arquitectura híbrida con atención lineal. No se han publicado cifras de rendimiento para estos pesos GGUF concretos; los benchmarks disponibles corresponden a la exportación MLX hermana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated-DeltaNet (atención lineal) según la model card; arquitectura de llama.cpp identificada como qwen35 |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; la model card calcula KV en fp16 a 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M (stock) y lecore-mix (en la práctica Q4_K uniforme con capa de salida Q6_K) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 27.000 millones de parámetros. La model card de esta exportación menciona capas híbridas Gated-DeltaNet, lo que apunta a una arquitectura que combina atención estándar con mecanismos de atención lineal/estado recurrente. El export GGUF incluye esas capas cuantizadas por tensor como cualquier otra capa lineal. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Esta publicación concreta no entrena nada: solo cuantiza los pesos bf16 originales con K-quants de llama.cpp. La innovación que se atribuye el autor es la asignación de bits por tensor guiada por una medida de daño KL (denominada leCore), aunque la propia model card admite que todos los tensores lineales recibieron 4 bits, por lo que el resultado es en la práctica un Q4_K uniforme. Se menciona también un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado y un modo "circuits" pendiente de publicación. No hay datos sobre decodificación especulativa ni sobre una cabeza MTP (multi-token prediction), que el autor indica explícitamente que no se incluye en este export.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B.
- Capacidad de matemáticas y código presumiblemente heredada del base, aunque no se documenta de forma específica en esta exportación.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante los ficheros GGUF incluidos.
- Endpoints compatibles (tag endpoints_compatible), lo que sugiere integración con APIs tipo OpenAI en despliegues compatibles.
- Sin soporte de visión: la torre de visión no está incluida en este export.
- Sin cabeza MTP: no se incluye la cabeza de predicción multi-token.
- Soporte de tool calling y function calling: no documentado en esta model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Multilingüe: limitado a inglés según el campo language.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse con Ollama o LM Studio en equipos con 24 GB de VRAM o 36 GB de memoria unificada, gestionando conversaciones multi-turno con contexto de hasta 8.192 tokens según los cálculos de KV de la model card.
- Prototipado en estaciones de trabajo Apple Silicon: la variante lecore-mix (15,48 GB) está pensada para caber en un Mac de 36 GB, lo que permite iterar en local sin depender de la nube.
- Generación de texto y redacción asistida en pipelines de CI: al ser un GGUF estándar, puede integrarse con llama.cpp en scripts de automatización para tareas de resumen o generación de documentación en inglés.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de un modelo de ~27B al pasar de bf16 a Q4_K, usando los ficheros stock y lecore-mix como referencia.
- Despliegue en GPU de consumo (RTX 4090, 24 GB): el fichero Q4_K_M (15,41 GiB de pesos) cabe en 24 GB junto con KV en fp16 a 8.192 tokens, lo que permite servir el modelo en una sola GPU.
- Backend de chat para aplicaciones internas en inglés: con endpoints compatibles y licencia Apache 2.0, puede integrarse en servicios propios sin restricciones de uso comercial derivadas de la licencia.
- Investigación sobre cuantización guiada por daño KL: el repositorio documenta la metodología leCore y sirve como caso de estudio, aunque el autor reconoce que la asignación acabó siendo uniforme.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la exportación MLX hermana, no a estos ficheros GGUF. La model card advierte que son subconjuntos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) con un margen de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no estos GGUF) | 84,9% | 91,0% | 89,0% |
| stock 3-bit affine, grupo 64 (simulado) | 81,4% | 60,0% | 62,0% |

No se han publicado resultados de benchmarks para los ficheros GGUF de este repositorio. Tampoco hay cifras de throughput ni latencia ("No throughput numbers are published for this checkpoint").

## Requisitos de hardware

- VRAM estimada para inferencia: 14,41 GiB de pesos para lecore-mix y 15,41 GiB para Q4_K_M; con KV en fp16 a 8.192 tokens se añaden aproximadamente 0,50 GiB (sin contar el estado de atención lineal).
- GPU recomendadas: el autor confirma encaje en tarjetas de 24 GB (RTX 4090, A10G, L4 de 24 GB), en 36 GB (por ejemplo Mac con memoria unificada) y en 128 GB Strix Halo con pool HIP medido de 107,87 GiB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en equipos con 24 GB o más de VRAM. En 16 GB no se garantiza según las tablas del autor.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold para ROCm, MLX y MPS está en PRs abiertos y, según el autor, "no token has been generated from any checkpoint yet".
- Latencia y throughput: no publicados para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-lecore-GGUF (este) | ~27B | no disponible (KV a 8.192 tokens documentado) | Apache 2.0 | GGUF | Cuantización Q4_K de un base Qwen; solo inglés; sin visión |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Apache 2.0 | safetensors | Pesos originales bf16; incluye torre de visión y cabeza MTP |
| staccs/Qwen3.8-27B-lecore-mlx | ~27B | no disponible | Apache 2.0 | MLX | Export para Apple Silicon; es el que tiene los benchmarks medidos |

No se dispone de datos de benchmarks de los GGUF frente a otras cuantizaciones estándar (Q4_0, Q5_K_M) en la información proporcionada, por lo que la comparación de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Solo inglés: el campo language declara únicamente en; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Solo texto: la torre de visión y la cabeza MTP no están incluidas, por lo que no se pueden usar capacidades multimodales.
- La variante lecore-mix no es realmente una asignación por tensor: el autor reconoce que todos los tensores lineales recibieron 4 bits, por lo que equivale a un Q4_K uniforme con salida Q6_K.
- El cargador leCore para llama.cpp está "unverified"; el índice de la flota apunta a llama.cpp stock con arquitectura qwen35.
- Algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede caer a un tipo compatible, alterando el comportamiento esperado.
- Los benchmarks publicados son de la exportación MLX, no de estos GGUF, y se ejecutaron sobre subconjuntos con ruido de muestreo de ±2-4 puntos.
- No hay cifras de throughput ni latencia publicadas para este checkpoint.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta exportación.
- Sesgos: no documentados en la model card; se heredan del modelo base Qwen, sobre el que no se aporta información de alineación.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por si hubiera términos adicionales no reflejados aquí.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que genera ambigüedad sobre su propósito y validez.
- El ecosistema "QwenCoin"/TensorFold es de un autor individual y presenta funcionalidades (circuits, pay-per-inference) aún no verificadas; tratar con cautela en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Export MLX hermano: https://huggingface.co/staccs/Qwen3.8-27B-lecore-mlx
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- QwenCoin (GitHub): https://github.com/staccDOTsol/qwencoin
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Página de trabajos del autor: https://huggingface.co/spaces/staccs/work
- Servicio de inferencia del autor: https://aichat.fyi
