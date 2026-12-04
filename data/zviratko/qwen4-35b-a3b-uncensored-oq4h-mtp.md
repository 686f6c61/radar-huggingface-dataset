# zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de precision mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario zviratko. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.5), que combina distintos niveles de cuantizacion affine (4, 6 y 8 bits) con tensores en BF16 y U32 para preservar la calidad en las capas mas sensibles. El resultado ocupa 35,2 GB en disco y declara 29.384.309.395 parametros reales en safetensors.

El modelo base es un Qwen4 con arquitectura MoE (tag `qwen4_moe`) de 35B de parametros totales y 3B activos, en una variante "uncensored" que elimina las restricciones de alineamiento del modelo original. La ficha del checkpoint incluye una cabeza MTP (multi-token prediction) de 0,859B de parametros y un modulo de vision de 0,447B, lo que sugiere capacidades multimodales. La cuantizacion efectiva media es de 9,578 bits por peso para el checkpoint completo, o 20,110 bits por peso excluyendo la tabla de embeddings N-gram.

La relevancia de esta publicacion es doble: por un lado, demuestra el uso de cuantizacion mixta de precision para comprimir un MoE grande manteniendo capas criticas en mayor precision; por otro, esta orientada exclusivamente a inferencia en Apple Silicon mediante MLX. No hay informacion publicada sobre benchmarks, licencia ni idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con cabeza MTP y modulo de vision |
| Parametros totales | 29.384.309.395 (checkpoint cuantizado); modelo base nominal 35B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit group 64, affine 6-bit group 64, affine 8-bit group 128, affine 8-bit group 64, BF16, U32, N-gram affine 4-bit group 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 35B de parametros totales y 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 3B. El checkpoint incorpora tres componentes diferenciados segun el desglose de almacenamiento: el language model (7,599B de pesos logicos, 20,978 GB), la tabla de embeddings N-gram (20,480B, 11,921 GB), el modulo de vision (0,447B, 0,832 GB) y la cabeza MTP (0,859B, 0,475 GB). La presencia de la cabeza MTP indica soporte de decodificacion especulativa multi-token, y el modulo de vision confirma capacidades multimodales.

La cuantizacion se realizo con oQ (oMLX v0.8.5) en modo mixto: las capas mas sensibles se mantienen en BF16 (0,973B de pesos) o U32 (4,270B), mientras que la mayor parte de los pesos del language model se distribuyen entre affine 4-bit, 6-bit y 8-bit. La tabla N-gram, que representa el 69,7% de los pesos logicos, se cuantiza a affine 4-bit con grupo 32, lo que explica la diferencia entre los 9,578 bits/peso globales y los 20,110 bits/peso del resto del checkpoint. No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el language model de 7,599B de pesos logicos.
- Capacidades multimodales a traves del modulo de vision de 0,447B de parametros.
- Decodificacion especulativa multi-token mediante la cabeza MTP de 0,859B, orientada a reducir la latencia de generacion.
- Variante "uncensored": el modelo base elimina las restricciones de alineamiento, por lo que no rechaza peticiones por politicas de contenido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un MoE de 35B en Macs con memoria unificada de 64 GB o superior, usando la libreria MLX directamente.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de mantener capas en BF16/U32 mientras se comprime el resto a 4-8 bits, comparando la perplejidad frente al modelo base.
- Evaluacion de decodificacion especulativa: la cabeza MTP integrada permite medir la ganancia de throughput de la generacion multi-token en hardware Apple frente a la decodificacion autoregresiva clasica.
- Prototipado de asistentes multimodales sin filtros: el modulo de vision y la naturaleza uncensored lo hacen util para experimentos de descripcion de imagenes o analisis de documentos en entornos de investigacion controlados.
- Analisis de contenido sensible en entornos de investigacion: al no aplicar rechazos por politicas de contenido, puede emplearse en estudios de seguridad, sesgo o toxicidad que requieren respuestas sin filtrado previo.
- Benchmarking de MLX frente a otros runtimes: permite comparar latencia y uso de memoria de MLX con llama.cpp, vLLM o TGI sobre el mismo modelo base en distintas plataformas.
- Despliegue en estaciones de trabajo Mac para tareas de generacion de texto de larga duracion, aprovechando la memoria unificada para mantener el checkpoint de 35 GB residente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB de checkpoint en disco; en inferencia se necesita al menos esa cantidad mas el espacio para KV cache y activaciones, por lo que se recomienda un minimo de 48 GB de memoria unificada y 64 GB para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon con MLX (series M1/M2/M3/M4 Pro, Max y Ultra). No hay soporte declarado para CUDA.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo con 24 GB o menos; si en Macs con 64 GB o mas de memoria unificada.
- Opciones de despliegue: libreria MLX (`mlx`), oMLX para carga del checkpoint cuantizado. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 29,38B (checkpoint), 35B nominales, 3B activos | no disponible | no disponible | MLX safetensors | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales, 3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos Qwen4 MoE en BF16 | 35B, 3B activos | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita al modelo base y a la variante sin cuantizar, ya que no se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored antes de cualquier despliegue en produccion.
- La variante "uncensored" elimina los rechazos por politicas de contenido, lo que implica riesgo de generar material danino, ilegal o sesgado sin filtros; requiere moderacion externa en cualquier aplicacion expuesta a usuarios.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual para este checkpoint ni para el modelo base.
- La cuantizacion mixta a 4 bits en la tabla N-gram y en parte del language model puede degradar la calidad respecto al modelo en BF16; no se han publicado metricas de perplejidad comparativas.
- El checkpoint esta disenado exclusivamente para MLX: no es compatible con CUDA, vLLM, llama.cpp ni Ollama, lo que limita su despliegue a hardware Apple.
- No hay informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- El repositorio registra 0 descargas y 1 like, por lo que no cuenta con validacion de la comunidad ni con informes de uso en produccion.
- El tag `oQ` y la herramienta oMLX v0.8.5 son relativamente recientes; conviene verificar la compatibilidad de la version de MLX con la que se cargue el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
