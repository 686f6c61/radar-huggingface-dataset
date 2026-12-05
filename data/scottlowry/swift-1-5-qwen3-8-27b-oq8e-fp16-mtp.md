# scottlowry/Swift-1.5-Qwen3.8-27b-oQ8e-fp16-mtp

## Resumen

Swift-1.5-Qwen3.8-27b-oQ8e-fp16-mtp es una cuantizacion mixta del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos optimizada para la libreria MLX de Apple, generada con la herramienta oQ (oMLX v0.7.4.dev1) mediante cuantizacion de precision mixta. El checkpoint resultante pesa 28,799 GiB y emplea una media efectiva de 8,905 bits por peso, con la mayor parte de las matrices (98,143 %) almacenadas en affine 8-bit con grupo de 64.

El modelo base pertenece a la familia Qwen3.8, segun indica el nombre, con 27.781 millones de parametros totales. La distribucion incluye un modulo de vision de 0,461B de parametros y una cabeza MTP (multi-token prediction) de 0,425B, lo que sugiere capacidad multimodal y decodificacion especulativa. La cuantizacion conserva en FP16 y FP32 un subconjunto reducido de pesos (0,198 % y 1,658 % respectivamente), presumiblemente capas sensibles a la precision como normalizaciones o proyecciones criticas.

La relevancia de esta ficha es practica: permite ejecutar un modelo de ~27,8B en hardware Apple Silicon con un consumo de almacenamiento contenido y sin renunciar por completo a la calidad del FP16 en las capas mas delicadas. Es una opcion orientada a inferencia local en Mac, no a despliegue en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con modulo de vision y cabeza MTP; detalles completos no disponibles |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (98,143 % de pesos), FP16 (0,198 %), FP32 (1,658 %); media efectiva 8,905 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 30,9 GB (28,799 GiB de pesos) |
| Desglose de almacenamiento | LM: 26,896B pesos / 26,617 GiB; vision: 0,461B / 1,716 GiB; MTP head: 0,425B / 0,466 GiB |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-27b |
| Herramienta de cuantizacion | oQ (oMLX v0.7.4.dev1) |
| Fecha de actualizacion | 2026-11-12 |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base. Se sabe que la arquitectura subyacente es un transformer de la familia Qwen3.8 con 27,781B de parametros, que incorpora un modulo de vision (0,461B) y una cabeza de prediccion multi-token (MTP, 0,425B). La presencia de MTP es relevante porque habilita tecnicas de decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los valida, lo que puede incrementar el throughput en generacion autoregresiva. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El proceso de cuantizacion es el elemento diferencial de este checkpoint. oQ aplica precision mixta: la mayoria de las matrices se comprimen a affine 8-bit con grupo de 64 (8,50 bits/peso efectivos), mientras que un 1,658 % de los pesos se mantiene en FP32 y un 0,198 % en FP16. Esta estrategia preserva la fidelidad numerica en capas criticas (probablemente embeddings, normalizaciones o la cabeza de salida) y reduce el error de cuantizacion respecto a una cuantizacion uniforme de 8 bits. El resultado es un checkpoint de 28,799 GiB, manejable en equipos con 32 GB o 64 GB de memoria unificada.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen3.8 esta disenado para tareas de comprension y generacion en lenguaje natural.
- Procesamiento de vision: el modulo de vision de 0,461B indica soporte para entrada de imagenes, aunque no se detallan las tareas concretas (VQA, OCR, captioning).
- Prediccion multi-token (MTP): la cabeza dedicada permite decodificacion especulativa, con potencial de acelerar la inferencia.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible, pero habitual en la familia Qwen3.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y cabe en un Mac con 32 GB de memoria unificada; adecuado para desarrollo y prototipado sin depender de la nube.
- Asistentes con entrada de imagen: el modulo de vision permite construir aplicaciones que combinen texto e imagenes, como descripcion de capturas o extraccion de informacion de documentos escaneados.
- Generacion de texto asistida en escritorio: integracion en herramientas de edicion o correo que requieran un modelo de ~28B ejecutandose en local con latencia aceptable.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta (8-bit + FP16 + FP32) frente a cuantizaciones uniformes.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput en comparacion con generacion token a token.
- Prototipado de pipelines multimodales: combinacion de vision y lenguaje en un unico modelo para tareas de inspeccion visual o analisis de imagenes con contexto textual.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente, evita el envio de datos a servicios externos, util en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~28,8 GiB solo para pesos; con overhead de contexto y KV cache, se recomienda al menos 32 GB de memoria unificada, y 64 GB para contextos largos o lotes mayores.
- GPU recomendadas: exclusivamente Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX; no es compatible directamente con CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 32 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo por la dependencia de MLX.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cabeza MTP podria mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ8e-fp16-mtp | 27,781B | no disponible | 8-bit mixta (8,905 bits/peso) | no disponible | safetensors MLX |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27,781B (presumible) | no disponible | sin cuantizar | no disponible | no disponible |
| Qwen3-32B (referencia de familia) | 32B | no disponible | multiples | Apache 2.0 (segun familia) | safetensors, GGUF |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de datos de rendimiento ni de contexto del modelo base. La alternativa mas directa es el checkpoint original ukisai/Swift-1.5-Qwen3.8-27b, que ofrece mayor precision a costa de mas almacenamiento y memoria. Frente a Qwen3-32B, este modelo es ligeramente menor en parametros y esta optimizado para MLX, mientras que Qwen3-32B tiene ecosistema mas amplio de despliegue.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base ukisai/Swift-1.5-Qwen3.8-27b antes de cualquier despliegue productivo.
- Dependencia de MLX: el checkpoint no es portable a CUDA ni a frameworks como vLLM o llama.cpp sin conversion adicional.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Idiomas: no se especifican los idiomas soportados, lo que limita la planificacion de despliegues multilingues.
- Contexto: se desconoce la longitud maxima de contexto, factor critico para aplicaciones de documentos largos.
- Cuantizacion: aunque la precision mixta reduce el error, sigue existiendo una perdida de calidad frente al modelo en FP16, especialmente en tareas de razonamiento numerico o codigo.
- Modelo derivado: al ser una cuantizacion de terceros, no hay garantias de soporte ni mantenimiento por parte del autor original.
- Fecha de actualizacion: el checkpoint fue re-cuantizado el 2026-11-11; versiones anteriores pueden presentar diferencias de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Swift-1.5-Qwen3.8-27b-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
