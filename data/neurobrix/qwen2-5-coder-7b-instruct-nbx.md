# Neurobrix/Qwen2.5-Coder-7B-Instruct-nbx

## Resumen

Qwen2.5-Coder-7B-Instruct-nbx es una redistribución del modelo Qwen/Qwen2.5-Coder-7B-Instruct publicada por Neurobrix, orientada a inferencia local sobre GPUs mediante kernels Triton propios. El modelo base pertenece a la familia Qwen2.5-Coder de Alibaba Cloud, una serie especializada en generación de código y tareas de ingeniería de software, con 7.600 millones de parámetros y una ventana de contexto de 32.768 tokens en su versión Instruct.

La variante nbx no introduce cambios arquitectónicos conocidos sobre el modelo base: añade formato y librería de ejecución propios del proyecto Neurobrix ("nbx", "triton", "local-inference") y mantiene la licencia Apache 2.0. Su relevancia actual radica en que ofrece una vía alternativa de despliegue local, pero el acceso está restringido (gated) y el repositorio ocupa 46,4 GB, un tamaño muy superior a los aproximadamente 15 GB en bf16 del modelo base, lo que sugiere la inclusión de artefactos o pesos adicionales no documentados en la ficha de Hugging Face.

La información pública disponible es limitada: no se detallan idiomas soportados, cuantizaciones distribuidas ni resultados de benchmarks propios. Las cifras de arquitectura y entrenamiento que se indican a continuación corresponden al modelo base Qwen2.5-Coder-7B-Instruct, del que esta variante deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct), con RoPE, SwiGLU y GQA; la variante nbx añade kernels Triton para inferencia local |
| Parametros totales | 7.600 millones (7,61B) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); no disponible en la variante nbx |
| Tipos de cuantizacion | No disponible en la variante nbx; el modelo base se publica en bf16 y admite cuantizaciones GGUF/AWQ/GPTQ generadas por la comunidad |
| Idiomas soportados | No disponibles explicitamente; el modelo base cubre principalmente ingles y chino, con cobertura parcial de otros idiomas, y optimizado para codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente en la ficha nbx; el repositorio ocupa 46,4 GB, compatible con safetensors y artefactos de la libreria neurobrix |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 7.600 millones de parámetros con atención de query agrupada (GQA), embeddings rotatorios (RoPE) y MLP con activación SwiGLU, la arquitectura estándar de la familia Qwen2.5. Qwen2.5-Coder-7B-Instruct se entrena en dos fases: un preentrenamiento sobre un corpus de código masivo (Qwen informa de 5,5 billones de tokens de código en la familia Qwen2.5-Coder, con equilibrio entre lenguajes de programación y datos de texto técnico) y un postentrenamiento de instrucciones orientado a tareas de código, que incluye ajuste supervisado y optimización de preferencias.

La variante nbx de Neurobrix no documenta reentrenamiento ni fine-tuning propio: se declara como finetune del modelo base en los metadatos de Hugging Face y su aportación se centra en la capa de ejecución (librería "neurobrix" con backend Triton para inferencia local). No hay información pública sobre la composición del corpus, número de tokens de la variante ni detalles de RLHF/DPO específicos de este empaquetado.

## Capacidades

- Generación de código en múltiples lenguajes de programación (Python, JavaScript, C/C++, Java, Go, Rust, SQL, entre otros cubiertos por Qwen2.5-Coder).
- Razonamiento sobre código: explicación, depuración, refactorización, generación de tests y documentación.
- Razonamiento matemático y de sentido común, heredado del modelo base Instruct.
- Soporte de tool calling / function calling y modo instruct con plantilla de chat Qwen (ChatML).
- Capacidad de seguir instrucciones multi-turno en contexto de hasta 32.768 tokens (modelo base).
- Capacidades de agente y razonamiento multi-paso limitadas: el modelo no es de razonamiento largo tipo "thinking" salvo lo que permite el prompt.
- Capacidades multilingües: principalmente inglés y chino en el modelo base, con soporte parcial de otros idiomas; no disponibles en la ficha nbx.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de programación en IDE: autocompletado y generación de funciones a partir de contexto de repositorio, aprovechando los 32.768 tokens de ventana del modelo base para incluir varios ficheros relevantes.
- Revisión de código automatizada en CI/CD: el modelo puede analizar diffs y sugerir correcciones o tests faltantes, integrándose como paso de pipeline mediante la API de chat.
- Generación de tests unitarios: dado un módulo y su firma, el modelo produce casos de prueba en el framework de destino, útil como borrador previo a revisión humana.
- Migración entre lenguajes o frameworks: traducción de fragmentos de código (por ejemplo, scripts de Python a Go) y adaptación de APIs, tarea habitual en refactors masivos.
- Documentación técnica: generación de docstrings, README y comentarios a partir del código fuente, reduciendo trabajo manual en repositorios grandes.
- Enseñanza y formación: entorno local sin conexión para que estudiantes practiquen depuración con un asistente que explica errores en contexto.
- Inferencia local con kernels Triton: escenarios con restricciones de privacidad donde el código no puede salir a servicios en la nube, usando el backend Neurobrix en GPU propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la variante nbx. Los rankings públicos de Qwen2.5-Coder-7B-Instruct (en HumanEval, MBPP, EvalPlus, LiveCodeBench, entre otros) corresponden al modelo base y no han sido revalidados en este empaquetado. Tampoco se publican métricas de latencia o throughput de los kernels Triton de Neurobrix.

## Requisitos de hardware

- VRAM estimada para inferencia sobre el modelo base de 7,6B: aproximadamente 16 GB en bf16/fp16, unos 8-10 GB en cuantización de 8 bits y unos 5-6 GB en cuantización de 4 bits (GGUF Q4_K_M). No disponible para la variante nbx, que puede requerir más espacio por el tamaño del repositorio (46,4 GB).
- GPU recomendadas: A100 40 GB u H100 para bf16 con contexto completo de 32K; RTX 4090 (24 GB) caben en bf16 con contexto moderado o en 8/4 bits; GPUs consumer de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti) viables solo con cuantización de 4-8 bits.
- Cabe en GPU consumer: si, con cuantización de 4 bits en GPUs de 8 GB o más; en bf16 requiere 16 GB o más.
- Opciones de despliegue: la variante nbx usa la libreria "neurobrix" con backend Triton; el modelo base es compatible con vLLM, TGI, llama.cpp, Ollama y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-nbx | 7,6B | 32.768 (base) | Apache 2.0 | Hugging Face, acceso restringido (gated) |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 | Apache 2.0 | Hugging Face, abierto |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128K | DeepSeek License (uso comercial permitido con condiciones) | Hugging Face, abierto |
| CodeLlama-7B-Instruct | 7B | 16K (hasta 100K en variantes) | Llama 2 Community License | Hugging Face, abierto con aceptación |

La variante nbx mantiene las capacidades y licencia del Qwen2.5-Coder-7B-Instruct original; la diferencia práctica está en el backend de inferencia y en el acceso gated. Frente a DeepSeek-Coder-V2-Lite, ofrece menor contexto y menos parámetros; frente a CodeLlama-7B-Instruct, amplía el contexto y suele obtener mejores resultados en benchmarks de código según los datos publicados por Qwen, aunque estos no se han verificado en este empaquetado.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Tamaño del repositorio de 46,4 GB: puede incluir artefactos o pesos adicionales no documentados; conviene revisar los ficheros antes de descargar.
- Documentación mínima: no se especifican idiomas, cuantizaciones, detalles de entrenamiento ni benchmarks de la variante nbx.
- Riesgo de alucinación en código y APIs: como todo LLM de código, puede inventar funciones, parámetros o dependencias inexistentes; requiere verificación con tests.
- Sesgos heredados del modelo base: el corpus de Qwen2.5-Coder está sesgado hacia inglés, chino y lenguajes de programación populares, con menor cobertura de lenguajes minoritarios o dominios muy específicos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse la atribución y los avisos de licencia del modelo base Qwen.
- Dependencia de la librería neurobrix y de kernels Triton para el empaquetado nbx: el soporte y mantenimiento de esa librería no están garantizados por el autor del modelo base, lo que supone un riesgo para producción.
- No se documenta soporte de tool calling ni plantilla de chat dentro de la ficha nbx; deben verificarse antes de integrarlo en flujos de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen2.5-Coder-7B-Instruct-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5 (organización Qwen): https://huggingface.co/Qwen
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
